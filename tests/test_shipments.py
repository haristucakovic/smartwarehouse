import pytest

from warehouse.orders import OrderStatus


def test_ship_order_partial_then_full_consumes_reservations(store):
    order = store.create_order({"MON": 10, "KEY": 2})
    store.reserve(order.id)

    store.ship(order.id, {"MON": 6})

    assert order.status == OrderStatus.PARTIALLY_SHIPPED
    assert (store.stock("MON").physical, order.items["MON"].reserved) == (94, 4)

    store.ship(order.id)

    assert order.status == OrderStatus.SHIPPED
    assert store.stock("KEY").physical == 3


def test_ship_order_excess_second_line_preserves_first_line(store):
    order = store.create_order({"MON": 10, "KEY": 2})
    store.reserve(order.id)

    with pytest.raises(ValueError):
        store.ship(order.id, {"MON": 5, "KEY": 3})

    assert store.stock("MON").physical == 100
    assert order.items["MON"].shipped == 0


def test_cancel_order_after_partial_shipment_releases_only_unshipped_stock(store):
    order = store.create_order({"MON": 30})
    store.reserve(order.id)
    store.ship(order.id, {"MON": 20})

    store.cancel(order.id)

    stock = store.stock("MON")
    line = order.items["MON"]
    assert (stock.available, stock.reserved, stock.physical) == (80, 0, 80)
    assert (line.shipped, line.cancelled) == (20, 10)
    assert order.status == OrderStatus.PARTIALLY_CANCELLED
