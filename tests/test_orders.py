import pytest

from warehouse.orders import Order, OrderItem, OrderStatus


def test_order_new_line_starts_unallocated():
    order = Order(1, {"MON": OrderItem("MON", 3)})

    assert order.status == OrderStatus.CREATED
    assert order.items["MON"].reserved == 0
    assert order.history == ["Order created"]
