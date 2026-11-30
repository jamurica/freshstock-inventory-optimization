"""Wspólny runner i zapis artefaktów zgodnych z kontraktem v1."""

import csv
import hashlib
import json
import platform
from contextlib import ExitStack
from datetime import UTC, datetime
from importlib.metadata import version
from math import isnan
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

from src.data_generator import generate_inputs, load_config
from src.metrics import aggregate
from src.simulation import simulate

SCHEMAS = {
    "demand.csv": "condition_id seed day date phase sku demand",
    "potential_supply.csv": "condition_id seed order_day sku shelf_life_days",
    "purchase_orders.csv": (
        "condition_id scenario_id seed order_id sku order_day due_day ordered_units received_day"
    ),
    "inventory_batches.csv": (
        "condition_id scenario_id seed batch_id sku arrival_day expiry_day initial_units order_id"
    ),
    "daily_inventory.csv": (
        "condition_id scenario_id seed day date phase sku unit_cost opening_inventory demand forecast_1d sales "
        "lost_sales expired_units received_units ordered_units closing_inventory in_transit_units at_risk_batches "
        "at_risk_units at_risk_value holding_cost waste_cost ordering_cost shortage_cost total_cost"
    ),
    "simulation_results.csv": (
        "condition_id scenario_id seed scope sku fill_rate_pct stockout_rate_pct waste_rate_pct lost_sales "
        "expired_units average_inventory inventory_turnover order_count opening_inventory received_units "
        "ending_inventory ending_inventory_value ending_in_transit_units ending_in_transit_value mae wape_pct "
        "bias_pct holding_cost waste_cost ordering_cost shortage_cost total_cost"
    ),
}
PACKAGES = ("numpy", "pandas", "matplotlib", "seaborn", "scipy", "PyYAML", "pytest")
CONFIG_FILES = ("products.csv", "scenarios.yaml", "simulation.yaml", "suppliers.csv")


def config_hash(config_dir):
    digest = hashlib.sha256()
    for name in CONFIG_FILES:
        digest.update(name.encode("utf-8"))
        digest.update(b"\0")
        digest.update(hashlib.sha256((config_dir / name).read_bytes()).digest())
    return digest.hexdigest()


def input_rows(products, inputs):
    for idx, current_date in enumerate(inputs.dates):
        day = inputs.first_day + idx
        for sku_idx, product in enumerate(products):
            yield dict(day=day, date=current_date, phase=inputs.day_phase(day), sku=product.sku,
                       demand=int(inputs.demand[idx, sku_idx]))


def supply_rows(products, inputs):
    for idx, units in enumerate(inputs.shelf_lives):
        for product, shelf_life in zip(products, units):
            yield dict(order_day=inputs.warmup_start + idx, sku=product.sku,
                       shelf_life_days=int(shelf_life))


def run_experiments(config_dir, output_dir, conditions, scenario_ids, seeds, measurement_days):
    """Zapisz wybrane przebiegi i zwróć manifest. Użyj nowego katalogu docelowego."""
    conditions, scenario_ids, seeds = list(conditions), list(scenario_ids), list(seeds)
    mode = "sensitivity"
    if conditions == ["BASE"]:
        settings, scenarios, _ = load_config(Path(config_dir))
        complete_baseline = (
            set(scenario_ids) == set(scenarios)
            and set(seeds) == set(settings["seeds"])
            and measurement_days == settings["measurement_days"]
        )
        mode = "full" if complete_baseline else "quick"
    return _run(Path(config_dir), Path(output_dir), mode, conditions, scenario_ids, seeds, measurement_days)


def run_mode(config_dir, output_dir, mode):
    settings, scenarios, _ = load_config(Path(config_dir))
    conditions, scenario_ids = ["BASE"], list(scenarios)
    seeds, days = settings["seeds"], settings["measurement_days"]
    if mode == "quick":
        seeds, days = settings["quick_seeds"], settings["quick_measurement_days"]
    elif mode == "sensitivity":
        conditions, scenario_ids = list(settings["sensitivity"]), ["S0", "S4"]
    elif mode == "generate":
        scenario_ids = []
    elif mode != "full":
        raise ValueError(f"Nieznany tryb eksperymentu: {mode}")
    return _run(Path(config_dir), Path(output_dir), mode, conditions, scenario_ids, seeds, days)


def _run(config_dir, output_dir, mode, conditions, scenario_ids, seeds, measurement_days):
    started = perf_counter()
    started_at = datetime.now(UTC)
    initial_hash = config_hash(config_dir)
    settings, scenarios, products = load_config(config_dir)
    variants = {"BASE": {}, **settings["sensitivity"]}
    selections = (
        (conditions, variants, "warunki"),
        (scenario_ids, scenarios, "scenariusze"),
        (seeds, settings["seeds"], "seedy"),
    )
    for values, valid, label in selections:
        if len(values) != len(set(values)) or any(value not in valid for value in values):
            raise ValueError(f"Niepoprawny wybór: {label}")
    if not conditions or not seeds or (not scenario_ids and mode != "generate"):
        raise ValueError("Wybierz co najmniej jeden warunek, seed i scenariusz.")
    if type(measurement_days) is not int or not 1 <= measurement_days <= settings["measurement_days"]:
        raise ValueError("Długość pomiaru musi być dodatnia i mieścić się w horyzoncie konfiguracji.")
    if output_dir.exists():
        raise FileExistsError(f"Katalog docelowy już istnieje: {output_dir}. Wskaż nowy katalog.")
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    names = list(SCHEMAS) if scenario_ids else ["demand.csv", "potential_supply.csv"]
    counts = dict.fromkeys(names, 0)
    with TemporaryDirectory(dir=output_dir.parent, prefix=f".{output_dir.name}-") as temp:
        staging = Path(temp) / "artifacts"
        staging.mkdir()
        with ExitStack() as stack:
            writers = {}
            for name in names:
                stream = stack.enter_context((staging / name).open("w", encoding="utf-8", newline=""))
                writers[name] = csv.DictWriter(stream, fieldnames=SCHEMAS[name].split())
                writers[name].writeheader()

            def write(name, rows, context):
                for row in rows:
                    values = {key: None if isinstance(value, float) and isnan(value) else value
                              for key, value in row.items()}
                    writers[name].writerow(context | values)
                    counts[name] += 1

            for condition_id in conditions:
                condition = variants[condition_id]
                for seed in seeds:
                    inputs = generate_inputs(settings, products, condition, seed, measurement_days)
                    context = dict(condition_id=condition_id, seed=seed)
                    write("demand.csv", input_rows(products, inputs), context)
                    write("potential_supply.csv", supply_rows(products, inputs), context)
                    for scenario_id in scenario_ids:
                        daily, orders, batches = simulate(settings, products, condition, scenarios[scenario_id], inputs)
                        run_context = context | {"scenario_id": scenario_id}
                        write("daily_inventory.csv", daily, run_context)
                        write("purchase_orders.csv", orders, run_context)
                        write("inventory_batches.csv", batches, run_context)
                        write("simulation_results.csv", aggregate(daily), run_context)
        if config_hash(config_dir) != initial_hash:
            raise ValueError("Konfiguracja zmieniła się podczas przebiegu.")
        manifest = dict(
            schema_version=1, mode=mode, condition_ids=conditions, scenario_ids=scenario_ids, seeds=seeds,
            history_days=settings["history_days"], warmup_days=settings["warmup_days"],
            measurement_days=measurement_days, config_sha256=initial_hash,
            runtime_seconds=perf_counter() - started, started_at_utc=started_at.isoformat(timespec="seconds"),
            python_version=platform.python_version(),
            package_versions={name: version(name) for name in PACKAGES}, row_counts=counts, completed=True,
        )
        (staging / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        staging.rename(output_dir)
    return manifest
