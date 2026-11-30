"""KPI pomiaru per SKU i dla całego portfela."""

from collections import defaultdict
from math import nan

COSTS = ("holding_cost", "waste_cost", "ordering_cost", "shortage_cost", "total_cost")


def ratio(numerator, denominator):
    return numerator / denominator if denominator else nan


def aggregate(daily_rows):
    by_sku = defaultdict(list)
    for row in daily_rows:
        if row["phase"] == "measurement":
            by_sku[row["sku"]].append(row)
    return [
        summarize([row for rows in by_sku.values() for row in rows], "portfolio", "ALL"),
        *(summarize(rows, "sku", sku) for sku, rows in by_sku.items()),
    ]


def summarize(rows, scope, sku):
    first_day = min(row["day"] for row in rows)
    last_day = max(row["day"] for row in rows)
    days = len({row["day"] for row in rows})
    opening = sum(row["opening_inventory"] for row in rows if row["day"] == first_day)
    ending = [row for row in rows if row["day"] == last_day]
    demand = sum(row["demand"] for row in rows)
    sales = sum(row["sales"] for row in rows)
    expired = sum(row["expired_units"] for row in rows)
    received = sum(row["received_units"] for row in rows)
    average_inventory = sum(row["closing_inventory"] for row in rows) / days
    if scope == "portfolio":
        sales_value = sum(row["sales"] * row["unit_cost"] for row in rows)
        stock_value = sum(row["closing_inventory"] * row["unit_cost"] for row in rows) / days
        turnover = ratio(sales_value, stock_value)
    else:
        turnover = ratio(sales, average_inventory)
    errors = [row["forecast_1d"] - row["demand"] for row in rows]
    absolute_error = sum(map(abs, errors))
    return dict(
        scope=scope, sku=sku, fill_rate_pct=ratio(100 * sales, demand),
        stockout_rate_pct=ratio(100 * sum(row["lost_sales"] > 0 for row in rows),
                                sum(row["demand"] > 0 for row in rows)),
        waste_rate_pct=ratio(100 * expired, opening + received),
        lost_sales=sum(row["lost_sales"] for row in rows), expired_units=expired,
        average_inventory=average_inventory, inventory_turnover=turnover,
        order_count=sum(row["ordered_units"] > 0 for row in rows),
        opening_inventory=opening, received_units=received,
        ending_inventory=sum(row["closing_inventory"] for row in ending),
        ending_inventory_value=sum(row["closing_inventory"] * row["unit_cost"] for row in ending),
        ending_in_transit_units=sum(row["in_transit_units"] for row in ending),
        ending_in_transit_value=sum(row["in_transit_units"] * row["unit_cost"] for row in ending),
        mae=absolute_error / len(rows), wape_pct=ratio(100 * absolute_error, demand),
        bias_pct=ratio(100 * sum(errors), demand),
        **{field: sum(row[field] for row in rows) for field in COSTS},
    )
