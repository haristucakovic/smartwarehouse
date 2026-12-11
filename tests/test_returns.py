import pytest

from warehouse.orders import OrderStatus


def test_return_goods_partial_then_remaining_replenishes_inventory(store):
    order = store.create_order({"MON": 4})
    store.reserve(order.id)
    store.ship(order.id)

    store.return_goods(order.id, {"MON": 1})

    assert order.status == OrderStatus.PARTIALLY_RETURNED
    assert store.stock("MON").available == 97

    store.return_goods(order.id, {"MON": 3})

    assert order.status == OrderStatus.RETURNED
    assert store.stock("MON").available == 100


def test_return_goods_excess_second_item_preserves_first_item(store):
    order = store.create_order({"MON": 2, "KEY": 1})
    store.reserve(order.id)
    store.ship(order.id)

    with pytest.raises(ValueError):
        store.return_goods(order.id, {"MON": 1, "KEY": 2})

    assert order.items["MON"].returned == 0
    assert store.stock("MON").available == 98
