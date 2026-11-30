from dataclasses import replace
from math import isnan
from pathlib import Path
from statistics import mean, stdev
from types import SimpleNamespace

import numpy as np
import pytest
import yaml

from src.data_generator import effective_product, generate_inputs, load_config
from src.forecasting import Forecast
from src.inventory import Batch, Order
from src.metrics import aggregate
from src.policies import at_risk, project, recommend
from src.simulation import simulate

CONFIG = Path(__file__).resolve().parents[1] / "config"


@pytest.fixture
def config():
    return load_config(CONFIG)


def test_generator_prefix_repeatability_and_sensitivity(config):
    settings, _, products = config
    baseline = generate_inputs(settings, products, {}, 0, 4)
    repeat = generate_inputs(settings, products, {}, 0, 4)
    longer = generate_inputs(settings, products, {}, 0, 6)
    assert np.array_equal(baseline.demand, repeat.demand)
    assert np.array_equal(baseline.shelf_lives, repeat.shelf_lives)
    assert np.array_equal(baseline.demand, longer.demand[:-2])
    assert np.array_equal(baseline.shelf_lives, longer.shelf_lives[:-2])
    assert not np.array_equal(baseline.demand, generate_inputs(settings, products, {}, 1, 4).demand)
    for condition_id, changes in settings["sensitivity"].items():
        variant = generate_inputs(settings, products, changes, 0, 4)
        assert np.array_equal(variant.demand[:-4], baseline.demand[:-4])
        if condition_id == "A5":
            assert np.array_equal(variant.shelf_lives, np.maximum(1, np.floor(0.8 * baseline.shelf_lives)))
        else:
            assert np.array_equal(variant.shelf_lives, baseline.shelf_lives)
        if condition_id in ("A4", "A5"):
            assert np.array_equal(variant.demand, baseline.demand)
        else:
            assert not np.array_equal(variant.demand[-4:], baseline.demand[-4:])
    assert effective_product(products[0], settings["sensitivity"]["A4"]).lead_time_days == 2
    assert effective_product(products[0], settings["sensitivity"]["A5"]).shelf_life_min == 3


def test_forecast_same_weekday_window_and_error_order():
    forecast = Forecast(-112, list(range(84)), 8, 28)
    assert forecast.history_mean == 41.5
    assert forecast.predict(-28) == 52.5
    assert forecast.error_sd == 0
    forecast.observe(-28, 100)
    assert forecast.predict(-21) == 61.5
    assert forecast.error_sd > 0
    assert forecast.predict(-27) == 53.5


def test_forecast_keeps_last_28_sample_errors():
    observed = [30 + idx ** 2 % 43 for idx in range(84)]
    forecast = Forecast(-112, observed, weeks=8, error_window=28)
    errors = [
        observed[idx] - mean(observed[idx - 7 * week] for week in range(1, 9))
        for idx in range(56, 84)
    ]
    assert forecast.error_sd == pytest.approx(stdev(errors))
    for offset in range(29):
        actual = 16 + (3 * offset ** 2) % 73
        errors.append(actual - mean(observed[-7 * week] for week in range(1, 9)))
        forecast.observe(-28 + offset, actual)
        observed.append(actual)
        assert forecast.error_sd == pytest.approx(stdev(errors[-28:]))


def test_projection_expiry_demand_confirmed_delivery_and_no_mutation():
    batches = [Batch("old", 0, 2, 5), Batch("new", 0, 5, 2)]
    orders = [Order("known", 0, 2, 4)]
    projected, expired = project(batches, orders, 0, 2, 3, lambda day: 2.5)
    assert projected == [batches[1], Batch("known", 2, 5, 4)]
    assert expired == [Batch("old", 0, 2, 2.5)]
    assert batches[0].units == 5
    product = SimpleNamespace(shelf_life_min=3, unit_cost=2.0)
    assert at_risk(batches, orders, 0, product, lambda day: 2.5) == (1, 2.5, 5.0)


def test_recommendations_static_dynamic_and_c_cap():
    settings = {"z": 1.645, "static_order_days": 2}
    product = SimpleNamespace(lead_time_days=1, shelf_life_min=2)
    forecast = SimpleNamespace(history_mean=10, history_sd=0, error_sd=100, predict=lambda day: 2.75)
    assert recommend("A", [], [Order("x", 0, 1, 9)], 0, product, forecast, settings) == 20
    assert recommend("A", [], [Order("x", 0, 1, 10)], 0, product, forecast, settings) == 0
    forecast.error_sd = 0
    product.lead_time_days = 2
    assert recommend("B", [], [Order("x", 0, 1, 1)], 0, product, forecast, settings) == 5
    product.lead_time_days = 1
    forecast.error_sd = 100
    assert recommend("C", [Batch("old", 0, 1, 999)], [], 0, product, forecast, settings) == 5
    forecast.error_sd = 0
    assert recommend("C", [Batch("old", 0, 1, 999)], [], 0, product, forecast, settings) == 3
    assert recommend("C", [], [Order("x", 0, 1, 3)], 0, product, forecast, settings) == 0


@pytest.mark.parametrize("stress", [False, True], ids=["base", "a6"])
def test_future_demand_and_unreceived_life_do_not_change_past(config, stress):
    settings, scenarios, products = config
    products = (products[0],)
    condition = yaml.safe_load((CONFIG / "stress_a6.yaml").read_text(encoding="utf-8")) if stress else {}
    inputs = generate_inputs(settings, products, condition, 0, 5)
    demand = inputs.demand.copy()
    demand[-3:] += 10000
    lives = inputs.shelf_lives.copy()
    lives[-4:] += 100
    original, _, _ = simulate(settings, products, condition, scenarios["S4"], inputs)
    changed, _, _ = simulate(settings, products, condition, scenarios["S4"],
                             replace(inputs, demand=demand, shelf_lives=lives))
    assert original[:-3] == changed[:-3]
    assert original[-3]["forecast_1d"] == changed[-3]["forecast_1d"]


def test_measurement_kpi_hand_calculation_and_zero_denominators():
    row = dict(day=0, phase="measurement", sku="A", unit_cost=2, opening_inventory=10,
               received_units=5, closing_inventory=2, in_transit_units=3, demand=12,
               sales=10, lost_sales=2, expired_units=3, forecast_1d=9, ordered_units=3,
               holding_cost=.02, waste_cost=6, ordering_cost=10, shortage_cost=1.4, total_cost=17.42)
    empty = row | dict(sku="B", unit_cost=7, opening_inventory=0, received_units=0,
                       closing_inventory=0, in_transit_units=0, demand=0, sales=0, lost_sales=0,
                       expired_units=0, forecast_1d=0, ordered_units=0, holding_cost=0, waste_cost=0,
                       ordering_cost=0, shortage_cost=0, total_cost=0)
    second_day = row | dict(day=1, sku="B", unit_cost=7, opening_inventory=0, received_units=7,
                            closing_inventory=4, in_transit_units=0, demand=3, sales=3, lost_sales=0,
                            expired_units=0, forecast_1d=4, ordered_units=0, holding_cost=.04,
                            waste_cost=0, ordering_cost=0, shortage_cost=0, total_cost=.04)
    portfolio, sku_a, _ = aggregate([row | {"phase": "warmup", "day": -1}, row, empty, second_day])
    assert portfolio["fill_rate_pct"] == pytest.approx(100 * 13 / 15)
    assert portfolio["stockout_rate_pct"] == 50
    assert portfolio["waste_rate_pct"] == pytest.approx(100 * 3 / 22)
    assert portfolio["average_inventory"] == 3
    assert portfolio["inventory_turnover"] == pytest.approx(41 / 16)
    assert portfolio["mae"] == pytest.approx(4 / 3)
    assert portfolio["wape_pct"] == pytest.approx(100 * 4 / 15)
    assert portfolio["bias_pct"] == pytest.approx(-100 * 2 / 15)
    assert portfolio["total_cost"] == pytest.approx(17.46)
    assert sku_a["ending_in_transit_value"] == 6
    assert aggregate([empty])[0]["mae"] == 0
    for field in ("fill_rate_pct", "stockout_rate_pct", "waste_rate_pct", "inventory_turnover",
                  "wape_pct", "bias_pct"):
        assert isnan(aggregate([empty])[0][field])
