"""Dzienna symulacja zapasu i zdarzeń dla pojedynczego przebiegu."""

from math import ceil

from src.data_generator import effective_product
from src.forecasting import Forecast
from src.inventory import Batch, Order, expire, issue
from src.policies import at_risk, recommend


def simulate(settings, products, condition, scenario, inputs):
    daily_rows, order_rows, batch_rows = [], [], []
    warmup_start = inputs.warmup_start
    for sku_idx, baseline_product in enumerate(products):
        product = effective_product(baseline_product, condition)
        sku = product.sku
        history_end = warmup_start - inputs.first_day
        history = inputs.demand[:history_end, sku_idx].tolist()
        forecast = Forecast(inputs.first_day, history, settings["forecast_weeks"], settings["error_window"])
        units = ceil(settings["initial_stock_days"] * forecast.history_mean)
        initial = Batch(f"{sku}-initial", warmup_start, warmup_start + product.shelf_life_min, units)
        batches = [initial] if units else []
        pending = []
        batch_rows.append(batch_row(sku, initial, None))

        for idx, current_date in enumerate(inputs.dates[history_end:], start=history_end):
            day = inputs.first_day + idx
            opening = sum(batch.units for batch in batches)
            batches, expired = expire(batches, day)
            expired_units = sum(batch.units for batch in expired)

            received_units = 0
            while pending and pending[0][0].due_day == day:
                order, record = pending.pop(0)
                shelf_life = int(inputs.shelf_lives[order.order_day - warmup_start, sku_idx])
                batch = Batch(order.order_id, day, day + shelf_life, order.units)
                batches.append(batch)
                batch_rows.append(batch_row(sku, batch, order.order_id))
                record["received_day"] = day
                received_units += order.units

            demand = int(inputs.demand[idx, sku_idx])
            one_day_forecast = forecast.history_mean if scenario["policy"] == "A" else forecast.predict(day)
            batches, sales = issue(batches, demand, scenario["issue_rule"])
            lost_sales = demand - sales
            forecast.observe(day, demand)

            known_orders = [order for order, _ in pending]
            risk = (None, None, None)
            if scenario["proactive_alerts"]:
                risk = at_risk(batches, known_orders, day, product, forecast.predict)
            quantity = recommend(scenario["policy"], batches, known_orders, day, product, forecast, settings)
            if quantity > 0:
                order = Order(f"{sku}-{day}", day, day + product.lead_time_days, quantity)
                record = dict(
                    sku=sku, order_id=order.order_id, order_day=day, due_day=order.due_day,
                    ordered_units=quantity, received_day=None,
                )
                pending.append((order, record))
                order_rows.append(record)

            closing = sum(batch.units for batch in batches)
            holding = settings["holding_cost_per_unit_day"] * closing
            waste = expired_units * product.unit_cost
            ordering = settings["ordering_cost_per_sku_order"] * (quantity > 0)
            shortage = settings["shortage_cost_fraction"] * product.unit_cost * lost_sales
            daily_rows.append(dict(
                day=day, date=current_date, phase=inputs.day_phase(day), sku=sku, unit_cost=product.unit_cost,
                opening_inventory=opening, demand=demand, forecast_1d=one_day_forecast,
                sales=sales, lost_sales=lost_sales, expired_units=expired_units, received_units=received_units,
                ordered_units=quantity, closing_inventory=closing,
                in_transit_units=sum(order.units for order, _ in pending),
                at_risk_batches=risk[0], at_risk_units=risk[1], at_risk_value=risk[2],
                holding_cost=holding, waste_cost=waste, ordering_cost=ordering, shortage_cost=shortage,
                total_cost=holding + waste + ordering + shortage,
            ))
    return daily_rows, order_rows, batch_rows


def batch_row(sku, batch, order_id):
    return dict(
        sku=sku, batch_id=batch.batch_id, arrival_day=batch.arrival_day, expiry_day=batch.expiry_day,
        initial_units=batch.units, order_id=order_id,
    )
