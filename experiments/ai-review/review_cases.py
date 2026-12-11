"""Cases derived after receiving the independent review. Run explicitly."""
from copy import deepcopy

import pytest

from warehouse.models import Product
from warehouse.service import Warehouse


@pytest.fixture
def reserved_store():
    store = Warehouse()
    store.register(Product("MON", "Monitor", "Displays"), 120)
    store.register(Product("KEY", "Keyboard", "Input"), 7)
    order = store.create_order({"MON": 20, "KEY": 2})
    store.reserve(order.id)
    return store


def balances(store):
    return {
        sku: (stock.available, stock.reserved, stock.physical)
        for sku, stock in store.inventory.items()
    }


valid_cases = [
    pytest.param([("MON", 10), ("MON", 20)], (130, 5), id="F1-duplicate"),
    pytest.param([("mon", 10), (" MON ", 5), ("Mon", 2)], (117, 5), id="F2-normalized"),
    pytest.param([("mon", 10), (" MON ", 2)], (112, 5), id="F2-two-aliases"),
    pytest.param([("MON", 10), ("KEY", 2), ("MON", 3)], (113, 7), id="F1-interleaved"),
    pytest.param([("MON", 10), ("KEY", 2)], (110, 7), id="distinct-products"),
    pytest.param([], (100, 5), id="empty"),
]
invalid_values = [0, -1, True, False, 1.5, "2"]
invalid_cases = [
    pytest.param([("MON", 10), ("UNKNOWN", 2)], None, id="F3-unknown-last"),
    pytest.param([("UNKNOWN", 2), ("MON", 10)], None, id="F3-unknown-first"),
    pytest.param([("MON", -5), ("MON", 10)], None, id="F5-hidden-minus-five"),
    pytest.param([(" MON ", 10), ("mon", True)], None, id="F5-invalid-last"),
    pytest.param([("MON", 10), ("MON", -1)], None, id="F5-negative-last"),
]
for value in invalid_values:
    label = f"{type(value).__name__}-{value}"
    invalid_cases.extend([
        pytest.param([("MON", 10), ("KEY", value)], None, id=f"F4-late-{label}"),
        pytest.param([("mon", value), (" MON ", 10)], None, id=f"F5-hidden-{label}"),
    ])


@pytest.mark.parametrize("manifest, expected_available", valid_cases + invalid_cases)
def test_receive_batch_matches_manifest_contract(reserved_store, manifest, expected_available):
    store = reserved_store
    before = balances(store)
    assert before == {"MON": (100, 20, 120), "KEY": (5, 2, 7)}
    orders_before = deepcopy(store.orders)
    activity_before = list(store.activity)
    expected_acceptance = expected_available is not None

    try:
        store.receive_batch(manifest)
    except ValueError as exc:
        accepted = False
        result = f"ValueError: {exc}"
    else:
        accepted = True
        result = "accepted"

    after = balances(store)
    print(f"manifest={manifest!r}; outcome={result}; before={before}; after={after}")
    for sku in before:
        available, reserved, physical = after[sku]
        assert reserved == before[sku][1]
        assert physical == available + reserved
    assert store.orders == orders_before
    assert store.activity == activity_before
    assert accepted == expected_acceptance
    if expected_acceptance:
        mon, key = expected_available
        assert after == {"MON": (mon, 20, mon + 20), "KEY": (key, 2, key + 2)}
    else:
        assert after == before
