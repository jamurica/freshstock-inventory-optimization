"""Walidacja artefaktów i statystyki na poziomie niezależnych seedów."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from src.experiments import SCHEMAS, config_hash

ROOT = Path(__file__).resolve().parents[1]
RUN = ["condition_id", "scenario_id", "seed"]
SCOPE = ["scope", "sku"]
KEYS = {
    "demand.csv": "condition_id seed day sku",
    "potential_supply.csv": "condition_id seed order_day sku",
    "purchase_orders.csv": "condition_id scenario_id seed order_id",
    "inventory_batches.csv": "condition_id scenario_id seed batch_id",
    "daily_inventory.csv": "condition_id scenario_id seed day sku",
    "simulation_results.csv": "condition_id scenario_id seed scope sku",
}
METRICS = SCHEMAS["simulation_results.csv"].split()[5:]
COMPARISONS = [("S0", "S1"), ("S0", "S2"), ("S1", "S3"),
               ("S2", "S3"), ("S3", "S4"), ("S0", "S4")]
CONDITIONS = ["A1", "A2", "A3", "A4", "A5"]


def load_run(directory, mode, *, config_dir=None, conditions=None, scenarios=None):
    """Sprawdź kompletność i spójność plików kontraktu v1."""
    directory = Path(directory)
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    config_dir = ROOT / "config" if config_dir is None else Path(config_dir)
    if conditions is None:
        conditions = ["BASE"] if mode == "full" else CONDITIONS
    if scenarios is None:
        scenarios = ["S0", "S1", "S2", "S3", "S4"] if mode == "full" else ["S0", "S4"]
    seeds = list(range(30))
    expected = dict(mode=mode, schema_version=1, completed=True, seeds=seeds,
                    condition_ids=conditions, scenario_ids=scenarios, history_days=84,
                    warmup_days=28, measurement_days=365, config_sha256=config_hash(config_dir))
    for key, value in expected.items():
        if manifest.get(key) != value:
            raise ValueError(f"{directory}: niezgodne pole manifestu {key}")
    products = pd.read_csv(config_dir / "products.csv").set_index("sku")
    skus = products.index
    counts = manifest["row_counts"]
    if set(counts) != set(KEYS):
        raise ValueError(f"{directory}: niepełna lista plików w manifeście")
    tables = {}
    for name, key in KEYS.items():
        frame = pd.read_csv(directory / name)
        key = key.split()
        if (list(frame.columns) != SCHEMAS[name].split() or len(frame) != counts[name]
                or frame.duplicated(key).any() or frame[key].isna().any().any()):
            raise ValueError(f"{directory}: niezgodny schemat, klucze lub liczba wierszy {name}")
        for col, values in zip(RUN, (conditions, scenarios, seeds)):
            if col in frame and not frame[col].isin(values).all():
                raise ValueError(f"{directory}: niedozwolona wartość {col} w {name}")
        if name != "simulation_results.csv" and not frame.sku.isin(skus).all():
            raise ValueError(f"{directory}: niedozwolony SKU w {name}")
        tables[name] = frame

    demand, supply, orders, batches, daily, kpi = tables.values()
    inputs = len(conditions) * len(seeds) * len(skus)
    runs = len(conditions) * len(scenarios) * len(seeds)
    expected_scope = ((kpi.scope == "sku") & kpi.sku.isin(skus)) | (
        (kpi.scope == "portfolio") & (kpi.sku == "ALL"))
    if (len(demand) != inputs * 477 or not demand.day.isin(range(-112, 365)).all()
            or len(supply) != inputs * 393 or not supply.order_day.isin(range(-28, 365)).all()
            or len(daily) != runs * len(skus) * 393 or not daily.day.isin(range(-28, 365)).all()
            or len(kpi) != runs * (len(skus) + 1) or not expected_scope.all()):
        raise ValueError(f"{directory}: niekompletna siatka danych")
    dates = pd.Timestamp("2025-01-01")
    for frame in (demand, daily):
        phase = np.select([frame.day < -28, frame.day < 0], ["history", "warmup"], "measurement")
        if not ((frame.phase == phase) &
                (pd.to_datetime(frame.date) == dates + pd.to_timedelta(frame.day, unit="D"))).all():
            raise ValueError(f"{directory}: niezgodny kalendarz")
    matched = daily.merge(demand, on=["condition_id", "seed", "day", "sku"],
                          suffixes=("", "_input"), validate="many_to_one")
    quantity = daily[["opening_inventory", "received_units", "sales", "expired_units",
                      "closing_inventory", "demand", "lost_sales", "ordered_units", "in_transit_units"]]
    if (len(matched) != len(daily) or not matched.demand.eq(matched.demand_input).all()
            or not ((quantity >= 0) & (quantity % 1 == 0)).all().all()
            or not daily.demand.eq(daily.sales + daily.lost_sales).all()
            or not daily.closing_inventory.eq(
                daily.opening_inventory + daily.received_units - daily.sales - daily.expired_units).all()):
        raise ValueError(f"{directory}: niezgodny CRN popytu lub bilans")
    daily_order = daily.sort_values(RUN + ["sku", "day"])
    previous = daily_order.groupby(RUN + ["sku"])[["closing_inventory", "in_transit_units"]].shift()
    continuing = daily_order.day.gt(-28)
    if (not daily_order.opening_inventory[continuing].eq(previous.closing_inventory[continuing]).all()
            or not daily_order.in_transit_units.eq(
                previous.in_transit_units.fillna(0) + daily_order.ordered_units - daily_order.received_units).all()):
        raise ValueError(f"{directory}: przerwany bilans stanu lub zamówień w drodze")
    lead = products.lead_time_days
    arrivals = orders.due_day < 365
    if (not orders.order_day.between(-28, 364).all()
            or orders.duplicated(RUN + ["sku", "order_day"]).any()
            or not orders.ordered_units.gt(0).all()
            or not orders.due_day.eq(orders.order_day + orders.sku.map(lead)
                                     + orders.condition_id.eq("A4")).all()
            or not orders.loc[arrivals, "received_day"].eq(orders.loc[arrivals, "due_day"]).all()
            or orders.loc[~arrivals, "received_day"].notna().any()):
        raise ValueError(f"{directory}: niezgodne zamówienia")
    received = orders.loc[arrivals].merge(supply, on=["condition_id", "seed", "sku", "order_day"],
                                          validate="many_to_one")
    delivered = batches.dropna(subset=["order_id"]).merge(
        received, on=RUN + ["sku", "order_id"], validate="one_to_one")
    initial = batches[batches.order_id.isna()]
    if (len(delivered) != arrivals.sum() or len(delivered) + len(initial) != len(batches)
            or len(initial) != runs * len(skus) or initial.duplicated(RUN + ["sku"]).any()
            or not initial.arrival_day.eq(-28).all()
            or not delivered.arrival_day.eq(delivered.due_day).all()
            or not delivered.initial_units.eq(delivered.ordered_units).all()
            or not delivered.expiry_day.eq(delivered.arrival_day + delivered.shelf_life_days).all()):
        raise ValueError(f"{directory}: niezgodne partie lub CRN ważności")
    daily = daily.loc[daily.phase == "measurement"].copy()
    cost = ["holding_cost", "waste_cost", "ordering_cost", "shortage_cost", "total_cost"]
    for scope, group in [("sku", RUN + ["sku"]), ("portfolio", RUN)]:
        actual = daily.groupby(group)[cost].sum().sort_index()
        recorded = kpi[kpi.scope == scope].set_index(group)[cost].sort_index()
        if not actual.index.equals(recorded.index) or not np.allclose(actual, recorded, rtol=1e-10, atol=1e-10):
            raise ValueError(f"{directory}: niespójne koszty KPI")
    return kpi, daily, manifest


def summarize(frame, groups, metrics):
    """Długi format agregatów z przedziałem t dla średniej."""
    long = frame.melt(id_vars=groups + ["seed"], value_vars=metrics,
                      var_name="metric", value_name="value")
    result = long.groupby(groups + ["metric"], sort=True, observed=True).value.agg(
        n="count", mean="mean", sd="std", median="median", min="min", max="max").reset_index()
    n = result.n.where(result.n >= 2)
    margin = stats.t.ppf(0.975, n - 1) * result.sd / np.sqrt(n)
    return result.assign(ci_low=result["mean"] - margin, ci_high=result["mean"] + margin)


def paired_summary(kpi, comparisons=COMPARISONS):
    """Łącz po warunku, seedzie i zakresie. Dodatni koszt/WR oznacza redukcję."""
    groups = ["condition_id", "seed"] + SCOPE
    metrics = ["total_cost", "fill_rate_pct", "waste_rate_pct"]
    changes = []
    for before, after in comparisons:
        left = kpi[kpi.scenario_id == before].set_index(groups)[metrics].sort_index()
        right = kpi[kpi.scenario_id == after].set_index(groups)[metrics].sort_index()
        if not left.index.equals(right.index):
            raise ValueError(f"Niekompletne pary {before}/{after}")
        delta = left - right
        delta["fill_rate_pct"] *= -1
        changes.append(delta.reset_index().assign(before=before, after=after))
    return summarize(pd.concat(changes), ["condition_id", "before", "after"] + SCOPE, metrics)

