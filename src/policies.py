"""Reguły zamawiania i projekcja zapasu znanego planistom."""

from collections import defaultdict
from math import ceil, floor, sqrt

from src.inventory import Batch, expire, issue


def project(batches, orders, day, through_day, shelf_life_min, predict):
    """Zwróć stan przed popytem w through_day oraz partie wycofane w projekcji."""
    known_deliveries = defaultdict(list)
    for order in orders:
        known_deliveries[order.due_day].append(
            Batch(order.order_id, order.due_day, order.due_day + shelf_life_min, order.units)
        )
    projected = list(batches)
    expired = []
    for future_day in range(day + 1, through_day + 1):
        projected, newly_expired = expire(projected, future_day)
        expired.extend(newly_expired)
        projected.extend(known_deliveries[future_day])
        if future_day < through_day:
            projected, _ = issue(projected, predict(future_day), "FEFO")
    return projected, expired


def at_risk(batches, orders, day, product, predict):
    if not batches:
        return 0, 0, 0.0
    batch_ids = {batch.batch_id for batch in batches}
    through_day = max(batch.expiry_day for batch in batches)
    _, expired = project(batches, orders, day, through_day, product.shelf_life_min, predict)
    current_losses = [batch for batch in expired if batch.batch_id in batch_ids]
    units = sum(batch.units for batch in current_losses)
    return len(current_losses), units, units * product.unit_cost


def recommend(policy, batches, orders, day, product, forecast, settings):
    lead_time = product.lead_time_days
    z_root_l = settings["z"] * sqrt(lead_time)
    if policy in ("A", "B"):
        position = sum(batch.units for batch in batches) + sum(order.units for order in orders)
    if policy == "A":
        threshold = ceil(forecast.history_mean * lead_time + z_root_l * forecast.history_sd)
        return ceil(settings["static_order_days"] * forecast.history_mean) if position < threshold else 0

    safety_stock = z_root_l * forecast.error_sd
    due = day + lead_time
    if policy == "B":
        target = sum(forecast.predict(t) for t in range(day + 1, due + 1)) + safety_stock
        return ceil(max(0, target - position))
    if policy == "C":
        minimum = product.shelf_life_min
        projected, _ = project(batches, orders, day, due, minimum, forecast.predict)
        projected_units = sum(batch.units for batch in projected)
        suggested = ceil(max(0, forecast.predict(due) + safety_stock - projected_units))
        cap = floor(sum(forecast.predict(t) for t in range(due, due + minimum)))
        return min(suggested, cap)
    raise ValueError(f"Nieznana polityka: {policy}")
