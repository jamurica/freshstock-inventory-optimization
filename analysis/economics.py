"""Wycena zarejestrowanych zdarzeń oraz rachunek wartości czasu P1."""

import numpy as np
import pandas as pd

from analysis.statistics import RUN, summarize

COST_FIELDS = ["holding_cost", "waste_cost", "ordering_cost", "shortage_cost", "total_cost"]
GRIDS = {
    "ordering_sku": (0, 0.5, 1, 2, 5, 10, 15),
    "ordering_supplier_day": (0, 0.5, 1, 2, 5, 10, 15),
    "holding": (0.005, 0.01, 0.02, 0.04, 0.06, 0.10),
    "shortage": (0.10, 0.35, 0.50, 0.75, 1.00),
}


def cost_drivers(daily, orders, products):
    """Zlicz zdarzenia w dniach 0–364, w tym dokumenty w ujęciu dostawca–dzień."""
    measured = daily[daily.day.between(0, 364)]
    costs = products.set_index("sku").unit_cost
    unit_cost = measured.sku.map(costs)
    if not unit_cost.eq(measured.unit_cost).all():
        raise ValueError("Niezgodny koszt jednostkowy w zdarzeniach")
    drivers = measured.assign(
        waste_value=measured.expired_units * unit_cost,
        shortage_value=measured.lost_sales * unit_cost,
        positive=measured.ordered_units.gt(0),
    ).groupby(RUN).agg(
        unit_days=("closing_inventory", "sum"), waste_value=("waste_value", "sum"),
        shortage_value=("shortage_value", "sum"), sku_orders=("positive", "sum"),
    )
    purchased = orders[orders.order_day.between(0, 364) & orders.ordered_units.gt(0)].merge(
        products[["sku", "supplier_id"]], on="sku", how="left", validate="many_to_one")
    if purchased.supplier_id.isna().any():
        raise ValueError("Brak przypisanego dostawcy")
    order_keys = RUN + ["sku", "order_day"]
    expected = measured.loc[measured.ordered_units.gt(0), RUN + ["sku", "day", "ordered_units"]]
    expected = expected.rename(columns={"day": "order_day"}).set_index(order_keys).ordered_units.sort_index()
    actual = purchased.set_index(order_keys).ordered_units.sort_index()
    if not actual.equals(expected):
        raise ValueError("Rozbieżne pozycje zakupowe w rejestrach")
    documents = purchased.drop_duplicates(RUN + ["supplier_id", "order_day"]).groupby(RUN).size()
    return drivers.assign(supplier_days=documents.reindex(drivers.index, fill_value=0))


def reprice(drivers, ordering, holding, shortage, *, by_supplier=False):
    """Dokumenty zastępują pozycje SKU przy wycenie zamawiania."""
    columns = {
        "holding_cost": drivers.unit_days * holding,
        "waste_cost": drivers.waste_value,
        "ordering_cost": drivers["supplier_days" if by_supplier else "sku_orders"] * ordering,
        "shortage_cost": drivers.shortage_value * shortage,
    }
    costs = pd.DataFrame(columns, index=drivers.index)
    return costs.assign(total_cost=costs.sum(axis=1))


def compare_costs(drivers, settings):
    """Policz średnie i sparowane różnice S4−S0 w każdej wycenie i progi liniowe."""
    baseline = {
        "ordering": settings["ordering_cost_per_sku_order"],
        "holding": settings["holding_cost_per_unit_day"],
        "shortage": settings["shortage_cost_fraction"],
    }

    def means_and_delta(parameter, rate):
        key = "ordering" if parameter.startswith("ordering") else parameter
        costs = reprice(drivers, **(baseline | {key: rate}), by_supplier=parameter.endswith("supplier_day"))
        costs = costs.total_cost.unstack("scenario_id").reset_index()
        return costs.assign(delta=costs.S4 - costs.S0)

    valuations, thresholds = [], []
    for parameter, grid in GRIDS.items():
        for rate in grid:
            valuations.append(means_and_delta(parameter, rate).assign(parameter=parameter, rate=rate))
        intercept = means_and_delta(parameter, 0).delta.mean()
        slope = means_and_delta(parameter, 1).delta.mean() - intercept
        threshold = -intercept / slope if not np.isclose(slope, 0) else np.nan
        thresholds.append(dict(parameter=parameter, intercept=intercept, slope=slope,
                               threshold=threshold, in_grid=min(grid) <= threshold <= max(grid)))
    table = summarize(pd.concat(valuations), ["parameter", "rate"], ["S0", "S4", "delta"])
    return table, pd.DataFrame(thresholds)


def value_p1(cost_delta):
    """Wartość pracy w wariantach 250 i 365 cykli, w PLN i latach."""
    rows = []
    for cycles in (250, 365):
        released = cycles * 55 / 60
        for hourly in (60, 80, 100):
            gross = released * hourly
            net = gross - 1000
            rows.append(dict(
                cycles=cycles, hourly_rate=hourly, as_is_hours=cycles * 65 / 60,
                to_be_hours=cycles * 10 / 60, released_hours=released, gross=gross,
                maintenance=1000, implementation=5000, annual_net=net, year_one=net - 5000,
                payback_years=5000 / net if net > 0 else np.nan,
                year_one_rate=6000 / released, combined_year_one_rate=(6000 + cost_delta) / released,
            ))
    return pd.DataFrame(rows)
