import pytest

from warehouse.models import Product
from warehouse.service import Warehouse


@pytest.fixture
def warehouse():
    store = Warehouse()
    store.register(Product("MON", "Monitor", "Displays"), 10)
    return store


@pytest.mark.parametrize(("packs", "size", "extra"), [(1, 1, 1), (2, 12, 24), (25, 10, 250)])
def test_accepted_receipt_converts_packs(warehouse, packs, size, extra):
    warehouse.receive("MON", packs, pack_size=size)

    assert warehouse.stock("MON").available == 10 + extra


@pytest.mark.parametrize(("packs", "size"), [(251, 1), (21, 12), (1, 0), (0, 10), (True, 10)])
def test_rejected_receipt_preserves_stock(warehouse, packs, size):
    with pytest.raises(ValueError):
        warehouse.receive("MON", packs, pack_size=size)

    assert warehouse.stock("MON").physical == 10


def test_existing_two_argument_receipt_still_books_units(warehouse):
    warehouse.receive("MON", 5)

    assert warehouse.stock("MON").available == 15
