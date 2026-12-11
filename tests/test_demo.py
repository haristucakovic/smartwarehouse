from warehouse.demo_data import demo_warehouse


def test_demo_repeated_load_reconstructs_isolated_balances():
    store = demo_warehouse()
    store.receive("MON-24", 9)

    fresh = demo_warehouse()

    assert fresh.stock("MON-24").available == 100
    assert [order.id for order in fresh.pending()] == [2, 3]
    assert fresh.summary()["completed"] == 1
