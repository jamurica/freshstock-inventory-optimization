"""Regresja wyceny zdarzeń, parowania i izolacji konfiguracji A6."""

import json

import pandas as pd
import pytest
from scipy.stats import t

from analysis.academic import OUTCOMES, paired_changes
from analysis.economics import compare_costs, cost_drivers, reprice, value_p1
from analysis.statistics import ROOT, load_run
from src.experiments import config_hash

SETTINGS = {"ordering_cost_per_sku_order": 10, "holding_cost_per_unit_day": 0.01,
            "shortage_cost_fraction": 0.35}


def test_cost_events_exclude_warmup_and_group_orders_by_supplier_and_order_day():
    daily = pd.DataFrame([
        ("BASE", "S0", 0, "P01", -1, 2, 1000, 9, 9, 9),
        ("BASE", "S0", 0, "P01", 0, 2, 10, 1, 2, 5),
        ("BASE", "S0", 0, "P02", 0, 3, 20, 2, 3, 6),
    ], columns=["condition_id", "scenario_id", "seed", "sku", "day", "unit_cost",
                "closing_inventory", "expired_units", "lost_sales", "ordered_units"])
    orders = pd.DataFrame([
        ("BASE", "S0", 0, "P01", -1, 0, 9),
        ("BASE", "S0", 0, "P01", 0, 1, 5),
        ("BASE", "S0", 0, "P02", 0, 2, 6),
    ], columns=["condition_id", "scenario_id", "seed", "sku", "order_day", "received_day", "ordered_units"])
    products = pd.DataFrame({"sku": ["P01", "P02"], "unit_cost": [2, 3], "supplier_id": ["D1", "D1"]})
    drivers = cost_drivers(daily, orders, products)
    assert list(drivers.iloc[0]) == [30, 8, 13, 2, 1]
    assert reprice(drivers, 10, .01, .35).total_cost.item() == pytest.approx(32.85)
    assert reprice(drivers, 10, .01, .35, by_supplier=True).total_cost.item() == pytest.approx(22.85)


def test_break_even_and_value_p1():
    index = pd.MultiIndex.from_product([["BASE"], ["S0", "S4"], [0, 1]],
                                       names=["condition_id", "scenario_id", "seed"])
    drivers = pd.DataFrame({"unit_days": [100, 100, 0, 0], "waste_value": 0,
                            "shortage_value": 0, "sku_orders": [0, 0, 2, 2],
                            "supplier_days": [0, 0, 1, 1]}, index=index)
    _, thresholds = compare_costs(drivers, SETTINGS)
    assert thresholds.set_index("parameter").loc["ordering_sku", "threshold"] == pytest.approx(.5)
    assert thresholds.set_index("parameter").loc["ordering_supplier_day", "threshold"] == pytest.approx(1)
    work = value_p1(20000).iloc[0]
    assert work.released_hours == pytest.approx(250 * 55 / 60)
    assert work.year_one == pytest.approx(work.released_hours * 60 - 6000)
    assert work.payback_years == pytest.approx(5000 / work.annual_net)
    assert work.combined_year_one_rate == pytest.approx(26000 / work.released_hours)


def test_pairing_uses_seed_and_after_minus_before():
    rows = [{"condition_id": "BASE", "scenario_id": scenario, "seed": seed, "scope": "portfolio",
             "sku": "ALL", **dict.fromkeys(OUTCOMES, value)} for scenario, seed, value in
            [("S4", 1, 25), ("S0", 0, 8), ("S0", 1, 20), ("S4", 0, 11)]]
    change = paired_changes(pd.DataFrame(rows), [("S0", "S4")]).iloc[0]
    assert change["mean"] == pytest.approx(4)
    assert change.ci_low == pytest.approx(4 - t.ppf(.975, 1))
    assert change.ci_high == pytest.approx(4 + t.ppf(.975, 1))


def test_legacy_mode_rejects_a6_and_explicit_mode_uses_snapshot(tmp_path):
    cfg = ROOT / "config"
    manifest = dict(mode="sensitivity", schema_version=1, completed=True, seeds=list(range(30)),
                    condition_ids=["A6"], scenario_ids=["S0", "S3", "S4"], history_days=84,
                    warmup_days=28, measurement_days=365, config_sha256=config_hash(cfg), row_counts={})
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="condition_ids"):
        load_run(tmp_path, "sensitivity")
    manifest["config_sha256"] = "wrong"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    kwargs = dict(config_dir=cfg, conditions=["A6"], scenarios=["S0", "S3", "S4"])
    with pytest.raises(ValueError, match="config_sha256"):
        load_run(tmp_path, "sensitivity", **kwargs)
    manifest["config_sha256"] = config_hash(cfg)
    path.write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(ValueError, match="manife"):
        load_run(tmp_path, "sensitivity", **kwargs)
