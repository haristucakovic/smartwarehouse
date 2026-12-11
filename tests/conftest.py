import pytest

from warehouse.models import Product
from warehouse.service import Warehouse


@pytest.fixture
def store():
    warehouse = Warehouse()
    warehouse.register(Product("MON", "Monitor", "Displays"), 100)
    warehouse.register(Product("KEY", "Keyboard", "Input"), 5)
    return warehouse
