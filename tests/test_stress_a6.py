from dataclasses import replace
from shutil import copytree
from types import SimpleNamespace

import numpy as np
import pytest
import yaml

from src.data_generator import effective_product, generate_inputs, load_config
from src.experiments import CONFIG_FILES, config_hash, run_mode
from src.inventory import Batch
from src.policies import recommend
from src.simulation import simulate
from src.stress_a6 import run_stress
from test_experiments import CONFIG, read_artifacts, verify_simulation


def test_a6_snapshot_and_shared_inputs(tmp_path):
    config = tmp_path / "config"
    copytree(CONFIG, config)
    settings_path = config / "simulation.yaml"
    settings = yaml.safe_load(settings_path.read_text(encoding="utf-8"))
    settings.update(seeds=[0], measurement_days=4)
    settings_path.write_text(yaml.safe_dump(settings), encoding="utf-8")
    base_hash = config_hash(config)

    output = tmp_path / "a6"
    manifest = run_stress(config, output)
    snapshot = output / "config_snapshot"
    assert set(path.name for path in snapshot.iterdir()) == set(CONFIG_FILES)
    assert config_hash(config) == base_hash
    assert manifest["config_sha256"] == config_hash(snapshot) != base_hash
    assert manifest["condition_ids"] == ["A6"]
    assert manifest["scenario_ids"] == ["S0", "S3", "S4"]
    assert manifest["seeds"] == [0]
    snapshot_settings, _, products = load_config(snapshot)
    condition = snapshot_settings["sensitivity"].pop("A6")
    assert condition == {"shelf_life_multiplier": 0.4, "from": "warmup"}
    assert snapshot_settings == settings
    for product in products:
        adjusted = effective_product(product, condition)
        assert adjusted.shelf_life_min == max(1, product.shelf_life_min * 2 // 5)
        assert adjusted.shelf_life_max == max(1, product.shelf_life_max * 2 // 5)
        assert adjusted.lead_time_days == product.lead_time_days
    assert verify_simulation(output, snapshot) == manifest

    baseline = tmp_path / "base-inputs"
    run_mode(config, baseline, "generate")
    _, base = read_artifacts(baseline, config)
    _, stress = read_artifacts(output, snapshot)
    assert stress["demand.csv"] == [row | {"condition_id": "A6"} for row in base["demand.csv"]]
    assert stress["potential_supply.csv"] == [
        row | {"condition_id": "A6", "shelf_life_days": str(max(1, int(row["shelf_life_days"]) * 2 // 5))}
        for row in base["potential_supply.csv"]
    ]

    with pytest.raises(FileExistsError):
        run_stress(config, output)
    assert read_artifacts(output, snapshot)[0] == manifest


@pytest.mark.parametrize("change", [{"shelf_life_multiplier": 0.5}, {"from": "measurement"}])
def test_a6_rejects_unapproved_settings(tmp_path, change):
    config = tmp_path / "config"
    copytree(CONFIG, config)
    path = config / "stress_a6.yaml"
    condition = yaml.safe_load(path.read_text(encoding="utf-8"))
    path.write_text(yaml.safe_dump(condition | change), encoding="utf-8")
    output = tmp_path / "a6"
    with pytest.raises(ValueError, match="mnożnika 0.4"):
        run_stress(config, output)
    assert not output.exists()


def test_policy_c_accounts_for_expiry_then_limits_quantity():
    product = SimpleNamespace(lead_time_days=2, shelf_life_min=1)
    forecast = SimpleNamespace(error_sd=8, predict={1: 4, 2: 8, 3: 15}.__getitem__)
    settings = {"z": 1}
    ending_before_arrival = Batch("x", 0, 2, 24)
    lasting_through_arrival = replace(ending_before_arrival, expiry_day=3)

    assert recommend("C", [lasting_through_arrival], [], 0, product, forecast, settings) == 0
    assert recommend("C", [ending_before_arrival], [], 0, product, forecast, settings) == 8
    longer_life = SimpleNamespace(lead_time_days=2, shelf_life_min=2)
    assert recommend("C", [ending_before_arrival], [], 0, longer_life, forecast, settings) == 20


def test_expired_initial_batch_cannot_be_sold_and_alert_is_informational():
    settings, scenarios, products = load_config(CONFIG)
    condition = {"shelf_life_multiplier": 0.4, "from": "warmup"}
    products = products[:1]
    inputs = generate_inputs(settings, products, condition, 0, 1)
    demand = np.zeros_like(inputs.demand)
    history_end = settings["history_days"]
    demand[:history_end] = 10
    demand[history_end + 1] = 30
    inputs = replace(inputs, demand=demand)
    scenario = scenarios["S4"]

    daily, orders, batches = simulate(settings, products, condition, scenario, inputs)
    assert batches[0]["expiry_day"] == -27
    assert daily[0]["at_risk_units"] == 20
    assert orders[0]["order_day"] == -28
    assert orders[0]["received_day"] == -27
    assert daily[1]["expired_units"] == 20
    assert daily[1]["received_units"] == daily[1]["sales"] == 10
    assert daily[1]["lost_sales"] == 20

    no_alert = scenario | {"proactive_alerts": False}
    _, orders_without_alerts, batches_without_alerts = simulate(settings, products, condition, no_alert, inputs)
    assert orders_without_alerts == orders
    assert batches_without_alerts == batches
