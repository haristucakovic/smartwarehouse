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
