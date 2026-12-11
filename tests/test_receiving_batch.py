def test_receive_batch_distinct_products_books_each_delivery(store):
    store.receive_batch([("MON", 10), ("KEY", 2)])

    assert store.stock("MON").available == 110
    assert store.stock("KEY").available == 7
