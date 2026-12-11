from .inventory import Inventory, quantity
from .models import Product
from .orders import Order, OrderItem, OrderStatus


class Warehouse:
    def __init__(self):
        self.orders: dict[int, Order] = {}
        self.inventory: dict[str, Inventory] = {}

    def register(self, product: Product, initial: int) -> Inventory:
        if product.sku in self.inventory:
            raise ValueError("SKU already registered.")
        stock = Inventory(product, quantity(initial, 0))
        self.inventory[product.sku] = stock
        return stock


    def stock(self, sku: str) -> Inventory:
        key = sku.strip().upper()
        if key not in self.inventory:
            raise ValueError(f"Unknown SKU: {sku}.")
        return self.inventory[key]

    def receive(self, sku: str, count: int) -> None:
        stock = self.stock(sku)
        stock.available += quantity(count)

    def create_order(self, quantities: dict[str, int]) -> Order:
        if not quantities:
            raise ValueError("Select at least one product.")
        items = {}
        for sku, count in quantities.items():
            key = self.stock(sku).product.sku
            if key in items:
                raise ValueError("Each SKU must appear only once.")
            items[key] = OrderItem(key, quantity(count))
        order = Order(len(self.orders) + 1, items)
        self.orders[order.id] = order
        return order

    def reserve(self, order_id: int) -> None:
        order = self.orders[order_id]
        if order.status != OrderStatus.CREATED:
            raise ValueError("Only a created order can be reserved.")
        for line in order.items.values():
            stock = self.stock(line.sku)
            if line.ordered > stock.available:
                raise ValueError(f"Insufficient available stock for {line.sku}.")
        for line in order.items.values():
            stock = self.stock(line.sku)
            stock.available -= line.ordered
            stock.reserved += line.ordered
            line.reserved = line.ordered
        order.record(OrderStatus.RESERVED, "Stock reserved")
