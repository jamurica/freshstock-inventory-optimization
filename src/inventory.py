"""Partie, potwierdzone zamówienia i operacje magazynowe."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Batch:
    batch_id: str
    arrival_day: int
    expiry_day: int
    units: int | float


@dataclass(frozen=True)
class Order:
    order_id: str
    order_day: int
    due_day: int
    units: int


def expire(batches, day):
    """Zwróć partie dostępne i partie wycofywane przed wydaniem."""
    active, expired = [], []
    for batch in batches:
        (expired if batch.expiry_day <= day else active).append(batch)
    return active, expired


def issue(batches, demand, rule):
    """Zwróć nowy stan i wydaną ilość. Dopuszcza ułamki w projekcji."""
    if rule == "FIFO":
        key = lambda b: (b.arrival_day, b.batch_id)
    elif rule == "FEFO":
        key = lambda b: (b.expiry_day, b.arrival_day, b.batch_id)
    else:
        raise ValueError(f"Nieznana reguła wydania: {rule}")
    remaining = demand
    active = []
    for batch in sorted(batches, key=key):
        sold = min(batch.units, remaining)
        remaining -= sold
        if sold == 0:
            active.append(batch)
        elif sold < batch.units:
            active.append(Batch(batch.batch_id, batch.arrival_day, batch.expiry_day, batch.units - sold))
    return active, demand - remaining
