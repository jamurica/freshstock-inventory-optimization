import pytest

from src.inventory import Batch, expire, issue


@pytest.mark.parametrize(("rule", "remaining_ids"), [
    ("FIFO", ["B", "D"]),
    ("FEFO", ["C", "D"]),
])
def test_issue_order_and_ties(rule, remaining_ids):
    batches = [
        Batch("C", 0, 9, 2),
        Batch("D", 2, 9, 2),
        Batch("B", 1, 4, 2),
        Batch("A", 0, 4, 2),
    ]
    active, sold = issue(batches, 4, rule)
    assert sold == 4
    assert sorted(batch.batch_id for batch in active) == remaining_ids
    assert sum(batch.units for batch in batches) == 8


def test_expiry_is_first_invalid_day():
    batch = Batch("A", 0, 3, 2)
    assert expire([batch], 2) == ([batch], [])
    assert expire([batch], 3) == ([], [batch])
    assert issue([], 5, "FIFO") == ([], 0)
