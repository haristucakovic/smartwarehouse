import pytest

from warehouse.models import Product


def test_product_catalog_entry_retains_identity():
    product = Product("MON-24", "24-inch monitor", "Displays")

    assert (product.sku, product.name, product.category) == ("MON-24", "24-inch monitor", "Displays")



@pytest.mark.parametrize("fields", [("", "Monitor", "Display"), ("M", " ", "Display"), ("M", "Monitor", None)])
def test_product_missing_field_raises_error(fields):
    with pytest.raises(ValueError):
        Product(*fields)


def test_product_mixed_case_sku_normalizes_identifier():
    product = Product(" mon-24 ", " Monitor ", "Display")

    assert product.sku == "MON-24"
    assert product.name == "Monitor"



def test_register_duplicate_sku_preserves_stock(store):
    with pytest.raises(ValueError, match="already registered"):
        store.register(Product("mon", "Other", "Displays"), 0)

    assert store.inventory["MON"].physical == 100


def test_register_negative_stock_leaves_catalog_unchanged(store):
    with pytest.raises(ValueError):
        store.register(Product("NEW", "Drive", "Storage"), -1)

    assert "NEW" not in store.inventory



def test_receive_delivery_increases_available_and_physical(store):
    store.receive("mon", 1)

    assert (store.stock("MON").available, store.stock("MON").physical) == (101, 101)


def test_receive_unknown_sku_rejects_delivery(store):
    with pytest.raises(ValueError, match="Unknown SKU"):
        store.receive("SSD", 2)


def test_summary_reserved_order_counts_actual_units(store):
    order = store.create_order({"MON": 9})
    store.reserve(order.id)

    assert store.summary() == {"products": 2, "available": 96, "reserved": 9, "active": 1, "completed": 0}


def test_register_stock_at_threshold_flags_replenishment(store):
    entry = store.register(Product("SSD", "Drive", "Storage", 2), 2)

    assert entry.low
    store.receive("SSD", 1)
    assert not entry.low


@pytest.mark.parametrize("count", [-1, 0, True, 1.5])
def test_receive_invalid_quantity_preserves_balance(store, count):
    with pytest.raises(ValueError, match="whole number"):
        store.receive("MON", count)

    assert store.stock("MON").available == 100
