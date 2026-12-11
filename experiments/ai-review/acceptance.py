import pytest

from warehouse.models import Product
from warehouse.service import Warehouse


def stockroom():
    store = Warehouse()
    store.register(Product("MON", "Monitor", "Displays"), 100)
    return store


def test_manifest_repeated_product_books_every_line():
    store = stockroom()
    store.receive_batch([("MON", 3), ("mon", 4)])

    assert store.stock("MON").available == 107


def test_manifest_invalid_later_product_rolls_back_receipt():
    store = stockroom()
    with pytest.raises(ValueError):
        store.receive_batch([("MON", 3), ("UNKNOWN", 4)])

    assert store.stock("MON").available == 100
