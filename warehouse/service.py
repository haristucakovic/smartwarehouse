from .inventory import Inventory, quantity
from .models import Product


class Warehouse:
    def __init__(self):
        self.inventory: dict[str, Inventory] = {}

    def register(self, product: Product, initial: int) -> Inventory:
        if product.sku in self.inventory:
            raise ValueError("SKU already registered.")
        stock = Inventory(product, quantity(initial, 0))
        self.inventory[product.sku] = stock
        return stock
