"""Konfiguracja i wspólne dane egzogeniczne dla scenariuszy."""

import csv
from dataclasses import dataclass, replace
from datetime import date, timedelta
from math import cos, floor, tau

import numpy as np
import yaml


@dataclass(frozen=True)
class Product:
    sku: str
    base_demand: float
    shelf_life_min: int
    shelf_life_max: int
    lead_time_days: int
    unit_cost: float
    season_amplitude: float
    season_peak_day: int


@dataclass(frozen=True)
class Inputs:
    dates: tuple
    demand: np.ndarray
    shelf_lives: np.ndarray
    first_day: int
    warmup_start: int

    def day_phase(self, day):
        if day < self.warmup_start:
            return "history"
        return "warmup" if day < 0 else "measurement"


def load_config(config_dir):
    with (config_dir / "simulation.yaml").open(encoding="utf-8") as stream:
        settings = yaml.safe_load(stream)
    with (config_dir / "scenarios.yaml").open(encoding="utf-8") as stream:
        scenarios = yaml.safe_load(stream)["scenarios"]
    with (config_dir / "products.csv").open(encoding="utf-8") as stream:
        products = tuple(
            Product(
                row["sku"], float(row["base_demand"]), int(row["shelf_life_min"]),
                int(row["shelf_life_max"]), int(row["lead_time_days"]),
                float(row["unit_cost"]), float(row["season_amplitude"]),
                int(row["season_peak_day"]),
            )
            for row in sorted(csv.DictReader(stream), key=lambda row: row["sku"])
        )
    return settings, scenarios, products


def condition_start(settings, condition):
    if condition.get("from", "measurement") == "warmup":
        return -settings["warmup_days"]
    return 0


def shelf_life_for_condition(shelf_life, condition):
    return max(1, floor(shelf_life * condition.get("shelf_life_multiplier", 1)))


def effective_product(product, condition):
    return replace(
        product,
        lead_time_days=product.lead_time_days + condition.get("lead_time_add_days", 0),
        shelf_life_min=shelf_life_for_condition(product.shelf_life_min, condition),
        shelf_life_max=shelf_life_for_condition(product.shelf_life_max, condition),
    )


def generate_inputs(settings, products, condition, seed, measurement_days):
    warmup_start = -settings["warmup_days"]
    first_day = warmup_start - settings["history_days"]
    start_date = date.fromisoformat(settings["measurement_start"])
    dates = tuple(start_date + timedelta(days=day) for day in range(first_day, measurement_days))
    demand = np.empty((len(dates), len(products)), dtype=int)
    shelf_lives = np.empty((measurement_days - warmup_start, len(products)), dtype=int)
    starts = condition_start(settings, condition)
    for idx, current_date in enumerate(dates):
        day = first_day + idx
        changes = condition if day >= starts else {}
        # Osobne strumienie na dzień i rodzaj losowania zachowują wspólny prefiks quick/full.
        shock_rng = np.random.default_rng(np.random.SeedSequence([seed, idx, 0]))
        shock = shock_rng.gamma(
            changes.get("gamma_shape", settings["gamma_shape"]),
            changes.get("gamma_scale", settings["gamma_scale"]),
        )
        weekday_factor = settings["weekday_factors"][current_date.weekday()]
        day_of_year = current_date.timetuple().tm_yday
        for sku_idx, product in enumerate(products):
            sku_id = int(product.sku[1:])
            demand_rng = np.random.default_rng(np.random.SeedSequence([seed, idx, 1, sku_id]))
            season = 1 + product.season_amplitude * cos(tau * (day_of_year - product.season_peak_day) / 365)
            rate = product.base_demand * weekday_factor * season * shock * changes.get("demand_multiplier", 1)
            demand[idx, sku_idx] = demand_rng.poisson(rate)
            if day >= warmup_start:
                supply_rng = np.random.default_rng(np.random.SeedSequence([seed, idx, 2, sku_id]))
                baseline = int(supply_rng.integers(product.shelf_life_min, product.shelf_life_max + 1))
                shelf_lives[day - warmup_start, sku_idx] = shelf_life_for_condition(baseline, changes)
    return Inputs(dates, demand, shelf_lives, first_day, warmup_start)
