import csv
import json
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path
from shutil import copytree

import pytest
import yaml

from src.experiments import SCHEMAS, config_hash, run_experiments, run_mode

CONFIG = Path(__file__).resolve().parents[1] / "config"
KEYS = {
    "demand.csv": "condition_id seed day sku",
    "potential_supply.csv": "condition_id seed order_day sku",
    "purchase_orders.csv": "condition_id scenario_id seed order_id",
    "inventory_batches.csv": "condition_id scenario_id seed batch_id",
    "daily_inventory.csv": "condition_id scenario_id seed day sku",
    "simulation_results.csv": "condition_id scenario_id seed scope sku",
}


def read_artifacts(path, config_dir=CONFIG):
    manifest = json.loads((path / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["completed"] is True
    assert manifest["schema_version"] == 1
    assert manifest["config_sha256"] == config_hash(config_dir)
    tables = {}
    for name, expected_count in manifest["row_counts"].items():
        with (path / name).open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            assert reader.fieldnames == SCHEMAS[name].split()
            rows = list(reader)
        assert len(rows) == expected_count
        columns = KEYS[name].split()
        assert len({tuple(row[col] for col in columns) for row in rows}) == expected_count
        tables[name] = rows
    return manifest, tables


def verify_simulation(path, config_dir=CONFIG):
    manifest, tables = read_artifacts(path, config_dir)
    warmup = manifest["warmup_days"]
    history = manifest["history_days"]
    days = manifest["measurement_days"]
    demand_rows = tables["demand.csv"]
    assert len(demand_rows) == len(manifest["condition_ids"]) * len(manifest["seeds"]) * 12 * (history + warmup + days)
    demand = {}
    for row in demand_rows:
        day = int(row["day"])
        assert -warmup - history <= day < days
        expected_phase = "history" if day < -warmup else ("warmup" if day < 0 else "measurement")
        assert row["phase"] == expected_phase
        demand[row["condition_id"], row["seed"], row["day"], row["sku"]] = row
    supply = {(r["condition_id"], r["seed"], r["order_day"], r["sku"]): int(r["shelf_life_days"])
              for r in tables["potential_supply.csv"]}
    assert len(supply) == len(manifest["condition_ids"]) * len(manifest["seeds"]) * 12 * (warmup + days)

    def group(row):
        return row["condition_id"], row["scenario_id"], row["seed"], row["sku"]

    with (config_dir / "products.csv").open(encoding="utf-8", newline="") as stream:
        lead_times = {row["sku"]: int(row["lead_time_days"]) for row in csv.DictReader(stream)}
    shipped = {}
    ordered, received = Counter(), Counter()
    for row in tables["purchase_orders.csv"]:
        key = group(row)
        day, due, quantity = (int(row[name]) for name in ("order_day", "due_day", "ordered_units"))
        assert -warmup <= day < days and quantity > 0
        assert due == day + lead_times[row["sku"]] + (row["condition_id"] == "A4")
        assert key + (day,) not in ordered
        ordered[key + (day,)] = quantity
        if due < days:
            assert int(row["received_day"]) == due
            received[key + (due,)] += quantity
            shipped[key + (row["order_id"],)] = row
        else:
            assert not row["received_day"]

    initial = {}
    for row in tables["inventory_batches.csv"]:
        key = group(row)
        arrival, expiry = int(row["arrival_day"]), int(row["expiry_day"])
        quantity = int(row["initial_units"])
        assert quantity >= 0 and expiry > arrival
        if row["order_id"]:
            order = shipped.pop(key + (row["order_id"],))
            assert arrival == int(order["received_day"]) and quantity == int(order["ordered_units"])
            assert expiry == arrival + supply[row["condition_id"], row["seed"], order["order_day"], row["sku"]]
        else:
            assert key not in initial and arrival == -warmup
            initial[key] = quantity
    assert not shipped

    balances = {}
    daily = tables["daily_inventory.csv"]
    run_count = len(manifest["condition_ids"]) * len(manifest["seeds"]) * len(manifest["scenario_ids"])
    assert len(daily) == run_count * 12 * (warmup + days)
    fields = ("opening_inventory", "demand", "sales", "lost_sales", "expired_units",
              "received_units", "ordered_units", "closing_inventory", "in_transit_units")
    for row in daily:
        key = group(row)
        day = int(row["day"])
        previous_day, previous_close, previous_transit = balances.get(key, (-warmup - 1, initial[key], 0))
        opening, d, sales, lost, expired, intake, order, closing, transit = [int(row[name]) for name in fields]
        assert min(opening, d, sales, lost, expired, intake, order, closing, transit) >= 0
        assert day == previous_day + 1 and opening == previous_close
        assert closing == opening + intake - sales - expired and d == sales + lost
        assert intake == received[key + (day,)] and order == ordered[key + (day,)]
        assert transit == previous_transit - intake + order
        common_input = demand[row["condition_id"], row["seed"], row["day"], row["sku"]]
        assert (row["demand"], row["date"], row["phase"]) == (
            common_input["demand"], common_input["date"], common_input["phase"]
        )
        assert all(bool(row[name]) == (row["scenario_id"] == "S4") for name in
                   ("at_risk_batches", "at_risk_units", "at_risk_value"))
        balances[key] = day, closing, transit
    assert all(day == days - 1 for day, _, _ in balances.values())
    assert len(tables["simulation_results.csv"]) == run_count * 13
    return manifest


def test_sensitivity_export_and_destination_protection(tmp_path):
    output = tmp_path / "sensitivity"
    manifest = run_experiments(CONFIG, output, ["A4", "A5"], ["S0", "S4"], [0], 2)
    assert manifest["mode"] == "sensitivity"
    assert verify_simulation(output) == manifest
    with pytest.raises(FileExistsError):
        run_experiments(CONFIG, output, ["A4"], ["S0"], [0], 1)
    assert verify_simulation(output) == manifest


def test_generate_exports_only_inputs(tmp_path):
    config = tmp_path / "config"
    copytree(CONFIG, config)
    config_path = config / "simulation.yaml"
    settings = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    settings.update(seeds=[0], measurement_days=2)
    config_path.write_text(yaml.safe_dump(settings), encoding="utf-8")

    output = tmp_path / "generate"
    earliest = datetime.now(UTC).replace(microsecond=0)
    run_mode(config, output, "generate")
    manifest, tables = read_artifacts(output, config)
    started_at = datetime.fromisoformat(manifest["started_at_utc"])
    assert started_at.utcoffset() == timedelta(0)
    assert earliest <= started_at <= datetime.now(UTC)
    assert manifest["mode"] == "generate"
    assert manifest["scenario_ids"] == []
    demand_count = 12 * (84 + 28 + 2)
    supply_count = 12 * (28 + 2)
    assert set(tables) == {"demand.csv", "potential_supply.csv"}
    assert manifest["row_counts"] == {"demand.csv": demand_count, "potential_supply.csv": supply_count}
    assert {path.name for path in output.iterdir()} == {*tables, "manifest.json"}
