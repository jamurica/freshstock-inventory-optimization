"""Odtwórz analizy akademickie z BASE, A1–A5 i osobnego eksperymentu A6."""

import argparse
from collections import defaultdict
from math import ceil, floor, sqrt
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from analysis.economics import COST_FIELDS, compare_costs, cost_drivers, reprice, value_p1
from analysis.statistics import METRICS, ROOT, RUN, SCOPE, load_run, summarize
from src.data_generator import effective_product, load_config
from src.experiments import CONFIG_FILES
from src.forecasting import Forecast
from src.inventory import Batch, Order, expire, issue
from src.policies import project

OUTCOMES = ["total_cost", "fill_rate_pct", "waste_rate_pct", "expired_units"]
PAIRS = [("S0", "S1"), ("S0", "S2"), ("S1", "S3"), ("S2", "S3"), ("S3", "S4"), ("S0", "S4")]


def load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def validate_stress(full_dir, stress_dir, config):
    snapshot = stress_dir / "config_snapshot"
    for name in CONFIG_FILES:
        if name != "simulation.yaml" and (config / name).read_bytes() != (snapshot / name).read_bytes():
            raise ValueError(f"A6: zmodyfikowano {name}")
    settings = load_yaml(snapshot / "simulation.yaml")
    condition = settings["sensitivity"].pop("A6", None)
    if (condition != {"shelf_life_multiplier": 0.4, "from": "warmup"}
            or settings != load_yaml(config / "simulation.yaml")):
        raise ValueError("A6: snapshot zmienia więcej niż dozwolony warunek")
    results, daily, manifest = load_run(stress_dir, "sensitivity", config_dir=snapshot,
                                       conditions=["A6"], scenarios=["S0", "S3", "S4"])
    for name, columns, field in [
        ("demand.csv", ["seed", "day", "sku"], "demand"),
        ("potential_supply.csv", ["seed", "order_day", "sku"], "shelf_life_days"),
    ]:
        base = pd.read_csv(full_dir / name).set_index(columns)[field].sort_index()
        actual = pd.read_csv(stress_dir / name).set_index(columns)[field].sort_index()
        expected = base if field == "demand" else (base * 4 // 10).clip(lower=1)
        if not actual.equals(expected):
            raise ValueError(f"A6: niespójne wejście {name}")
    return results, daily, manifest


def paired_changes(frame, pairs):
    """Konwencja po minus przed dla wszystkich miar, łączenie wewnątrz seeda."""
    groups = ["condition_id", "seed"] + SCOPE
    changes = []
    for before, after in pairs:
        left = frame[frame.scenario_id.eq(before)].set_index(groups)[OUTCOMES].sort_index()
        right = frame[frame.scenario_id.eq(after)].set_index(groups)[OUTCOMES].sort_index()
        if not left.index.equals(right.index):
            raise ValueError(f"Niekompletna para {before}/{after}")
        changes.append((right - left).reset_index().assign(before=before, after=after))
    return summarize(pd.concat(changes), ["condition_id", "before", "after"] + SCOPE, OUTCOMES)


def verify_a5(base, sensitivity):
    """Porównaj wszystkie metryki S4 BASE i A5 dla tego samego seeda i zakresu."""
    keys = ["seed"] + SCOPE
    left = base[base.scenario_id.eq("S4")].set_index(keys)[METRICS].sort_index()
    right = sensitivity[sensitivity.condition_id.eq("A5") & sensitivity.scenario_id.eq("S4")]
    right = right.set_index(keys)[METRICS].sort_index()
    if not left.index.equals(right.index):
        raise ValueError("A5: brak par KPI")
    equality = left.eq(right) | (left.isna() & right.isna())
    return equality.sum().rename("equal_rows").to_frame().assign(compared_rows=len(left)).rename_axis("metric")


def trace_policy_c(directory, condition_id, config):
    """Odtwórz decyzje C i policz aktywność limitu oraz projekcji w pomiarze."""
    settings, _, products = load_config(config)
    condition = settings["sensitivity"].get(condition_id, {})
    catalog = {p.sku: effective_product(p, condition) for p in products}
    raw = pd.read_csv(directory / "daily_inventory.csv")
    rows = raw[raw.condition_id.eq(condition_id) & raw.scenario_id.eq("S4")]
    demand = pd.read_csv(directory / "demand.csv")
    histories = demand[demand.condition_id.eq(condition_id) & demand.phase.eq("history")]
    histories = histories.sort_values("day").groupby(["seed", "sku"]).demand.agg(list)
    batches = pd.read_csv(directory / "inventory_batches.csv")
    batches = batches[batches.condition_id.eq(condition_id) & batches.scenario_id.eq("S4")]
    arrivals = defaultdict(list)
    for row in batches.itertuples():
        arrivals[row.seed, row.sku, row.arrival_day].append(
            Batch(row.batch_id, row.arrival_day, row.expiry_day, row.initial_units))
    counts = []
    for (seed, sku), block in rows.groupby(["seed", "sku"]):
        product = catalog[sku]
        lead, minimum = product.lead_time_days, product.shelf_life_min
        forecast = Forecast(-112, histories.loc[seed, sku], settings["forecast_weeks"], settings["error_window"])
        stock, pending = [], []
        counters = dict(decisions=0, cap_binding=0, projection_expiry=0, alert_snapshots=0,
                        alert_batch_snapshots=0, alert_unit_snapshots=0.0, alert_value_snapshots=0.0)
        for row in block.sort_values("day").itertuples():
            day = row.day
            stock, expired = expire(stock, day)
            stock.extend(arrivals.get((seed, sku, day), []))
            stock, sales = issue(stock, row.demand, "FEFO")
            if sales != row.sales or sum(b.units for b in expired) != row.expired_units:
                raise ValueError(f"{condition_id}: niespójny ślad FEFO")
            forecast.observe(day, row.demand)
            pending = [order for order in pending if order.due_day > day]
            due = day + lead
            projected, discarded = project(stock, pending, day, due, minimum, forecast.predict)
            ss = settings["z"] * sqrt(lead) * forecast.error_sd
            suggestion = ceil(max(0, forecast.predict(due) + ss - sum(b.units for b in projected)))
            cap = floor(sum(forecast.predict(t) for t in range(due, due + minimum)))
            if min(suggestion, cap) != row.ordered_units:
                raise ValueError(f"{condition_id}: odtworzona ilość C różni się od zapisanej")
            if row.ordered_units > 0:
                pending.append(Order(f"{sku}-{day}", day, due, row.ordered_units))
            if day >= 0:
                counters["decisions"] += 1
                counters["cap_binding"] += cap < suggestion
                counters["projection_expiry"] += any(b.units > 0 for b in discarded)
                counters["alert_snapshots"] += row.at_risk_batches > 0
                counters["alert_batch_snapshots"] += row.at_risk_batches
                counters["alert_unit_snapshots"] += row.at_risk_units
                counters["alert_value_snapshots"] += row.at_risk_value
        counts.append(dict(condition_id=condition_id, seed=seed, sku=sku, **counters))
    return pd.DataFrame(counts)


def generate(full_dir, sensitivity_dir, stress_dir, output_dir):
    from analysis.academic_figures import make_figures
    from analysis.academic_tex import make_tables

    config = ROOT / "config"
    base, daily, full = load_run(full_dir, "full")
    sensitivity, _, variants = load_run(sensitivity_dir, "sensitivity")
    stress, _, a6 = validate_stress(full_dir, stress_dir, config)
    settings = load_yaml(config / "simulation.yaml")
    orders = pd.read_csv(full_dir / "purchase_orders.csv")
    products = pd.read_csv(config / "products.csv")
    drivers = cost_drivers(daily, orders, products)
    reconstructed = reprice(drivers, settings["ordering_cost_per_sku_order"],
                            settings["holding_cost_per_unit_day"], settings["shortage_cost_fraction"])
    recorded = base[base.scope.eq("portfolio")].set_index(RUN)[COST_FIELDS].sort_index()
    if not np.allclose(recorded, reconstructed, atol=1e-10, rtol=1e-10):
        raise ValueError("Koszty odtworzone ze zdarzeń nie zgadzają się z KPI")
    valuation, thresholds = compare_costs(drivers, settings)
    summary = summarize(pd.concat([base, sensitivity, stress]), ["condition_id", "scenario_id"] + SCOPE, METRICS)
    changes = pd.concat([paired_changes(base, PAIRS), paired_changes(sensitivity, [("S0", "S4")]),
                         paired_changes(stress, [("S0", "S4"), ("S3", "S4")])], ignore_index=True)
    delta = changes.query("condition_id == 'BASE' and before == 'S0' and after == 'S4' "
                          "and scope == 'portfolio' and metric == 'total_cost'")["mean"].item()
    p1 = value_p1(delta)
    trace = pd.concat([trace_policy_c(full_dir, "BASE", config),
                       trace_policy_c(sensitivity_dir, "A5", config),
                       trace_policy_c(stress_dir, "A6", stress_dir / "config_snapshot")])
    outputs = {
        "summary": summary, "paired": changes, "cost_drivers": drivers.reset_index(),
        "cost_grid": valuation, "cost_thresholds": thresholds, "p1_value": p1,
        "a5_equal": verify_a5(base, sensitivity).reset_index(), "policy_c_trace": trace,
    }
    for folder in ("tables", "figures"):
        (output_dir / folder).mkdir(parents=True, exist_ok=True)
    for name, frame in outputs.items():
        frame.to_csv(output_dir / "tables" / f"academic_{name}.csv", index=False)
    make_figures(output_dir / "figures", summary, changes, valuation, daily)
    make_tables(output_dir / "tables" / "academic_report.tex", outputs)
    for manifest in (full, variants, a6):
        print(manifest["condition_ids"], manifest["config_sha256"], manifest["row_counts"]["daily_inventory.csv"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name, path in (("full", "results/runs/full"), ("sensitivity", "results/runs/sensitivity"),
                       ("stress", "results/runs/a6"), ("output", "results")):
        parser.add_argument(f"--{name}-dir", type=Path, default=ROOT / path)
    args = parser.parse_args()
    generate(args.full_dir, args.sensitivity_dir, args.stress_dir, args.output_dir)


if __name__ == "__main__":
    main()
