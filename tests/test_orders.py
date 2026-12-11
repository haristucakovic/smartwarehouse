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
