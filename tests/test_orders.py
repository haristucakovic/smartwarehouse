import pytest

from warehouse.orders import Order, OrderItem, OrderStatus


def test_order_new_line_starts_unallocated():
    order = Order(1, {"MON": OrderItem("MON", 3)})

    assert order.status == OrderStatus.CREATED
    assert order.items["MON"].reserved == 0
    assert order.history == ["Order created"]


def test_create_order_multiple_products_assigns_sequential_ids(store):
    first = store.create_order({"MON": 2, "KEY": 1})
    second = store.create_order({"MON": 3})

    assert (first.id, second.id) == (1, 2)
    assert list(first.items) == ["MON", "KEY"]
    assert store.stock("MON").available == 100


def test_create_order_invalid_second_line_preserves_order_book(store):
    with pytest.raises(ValueError):
        store.create_order({"MON": 3, "KEY": 0})

    assert not store.orders


def test_reserve_order_insufficient_second_line_preserves_all_stock(store):
    order = store.create_order({"MON": 12, "KEY": 6})

    with pytest.raises(ValueError, match="Insufficient"):
        store.reserve(order.id)

    assert store.stock("MON").available == 100
    assert order.status == OrderStatus.CREATED


@pytest.mark.parametrize("count", [1, 99, 100])
def test_reserve_order_within_available_transfers_quantity(store, count):
    order = store.create_order({"MON": count})

    store.reserve(order.id)

    assert (store.stock("MON").available, store.stock("MON").reserved) == (100 - count, count)
    assert order.items["MON"].reserved == count


def test_cancel_order_unshipped_order_releases_reservation(store):
    order = store.create_order({"MON": 10})
    store.reserve(order.id)

    store.cancel(order.id)

    assert order.status == OrderStatus.CANCELLED
    assert order.items["MON"].cancelled == 10
    assert (store.stock("MON").available, store.stock("MON").reserved) == (100, 0)


def test_cancel_order_created_order_leaves_stock_untouched(store):
    order = store.create_order({"MON": 10})

    store.cancel(order.id)

    assert store.stock("MON").physical == 100
    assert order.items["MON"].cancelled == 10
    with pytest.raises(ValueError):
        store.cancel(order.id)


def test_ship_order_created_order_rejects_dispatch(store):
    order = store.create_order({"MON": 1})

    with pytest.raises(ValueError, match="Reserve"):
        store.ship(order.id)

    assert order.status == OrderStatus.CREATED


def test_create_order_high_priority_retains_priority(store):
    order = store.create_order({"KEY": 1}, "High")

    assert order.priority.value == "High"


def test_pending_mixed_priorities_orders_by_priority_then_creation(store):
    first = store.create_order({"MON": 1})
    urgent = store.create_order({"KEY": 1}, "High")
    later = store.create_order({"KEY": 2}, "High")
    closed = store.create_order({"MON": 2})
    store.cancel(closed.id)

    assert store.pending() == [urgent, later, first]


def test_reserve_available_plus_one_rejects_whole_order(store):
    order = store.create_order({"MON": 101})

    with pytest.raises(ValueError):
        store.reserve(order.id)

    assert order.status == OrderStatus.CREATED


def test_reserve_after_last_unit_allocated_rejects_next_order(store):
    first = store.create_order({"KEY": 5})
    next_order = store.create_order({"KEY": 1})
    store.reserve(first.id)

    with pytest.raises(ValueError, match="Insufficient"):
        store.reserve(next_order.id)

    assert next_order.status == OrderStatus.CREATED
    assert store.stock("KEY").reserved == 5
