import pytest

from warehouse.models import Product


def test_product_catalog_entry_retains_identity():
    product = Product("MON-24", "24-inch monitor", "Displays")

    assert (product.sku, product.name, product.category) == ("MON-24", "24-inch monitor", "Displays")
