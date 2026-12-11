from .inventory import Inventory, quantity
from .models import Product
from .orders import Order, OrderItem, OrderPriority, OrderStatus


class Warehouse:
    def __init__(self):
        self.activity: list[tuple[int, str]] = []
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

    def receive_batch(self, deliveries: list[tuple[str, int]]) -> None:
        validated = []
        # Phase 1: Resolve and validate without changing inventory.
        for sku, count in deliveries:
            stock = self.stock(sku)
            units = quantity(count)
            validated.append((stock, units))
        # Phase 2: Apply all validated deliveries.
        for stock, units in validated:
            stock.available += units

    def create_order(
        self, quantities: dict[str, int], priority: OrderPriority = OrderPriority.NORMAL
    ) -> Order:
        if not quantities:
            raise ValueError("Select at least one product.")
        items = {}
        for sku, count in quantities.items():
            key = self.stock(sku).product.sku
            if key in items:
                raise ValueError("Each SKU must appear only once.")
            items[key] = OrderItem(key, quantity(count))
        order = Order(len(self.orders) + 1, items, OrderPriority(priority))
        self.orders[order.id] = order
        self.activity.append((order.id, order.history[-1]))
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
        self._record(order, OrderStatus.RESERVED, "Stock reserved")

    def ship(self, order_id: int, quantities: dict[str, int] | None = None) -> None:
        order = self.orders[order_id]
        if order.status not in (OrderStatus.RESERVED, OrderStatus.PARTIALLY_SHIPPED):
            raise ValueError("Reserve the order before shipping.")
        if quantities is None:
            quantities = {sku: line.reserved for sku, line in order.items.items() if line.reserved}
        if not quantities:
            raise ValueError("Enter a shipment quantity.")
        for sku, count in quantities.items():
            if sku not in order.items or quantity(count) > order.items[sku].reserved:
                raise ValueError(f"Shipment exceeds reservation for {sku}.")
        for sku, count in quantities.items():
            line = order.items[sku]
            line.reserved -= count
            line.shipped += count
            self.stock(sku).reserved -= count
        remaining = any(line.reserved for line in order.items.values())
        status = OrderStatus.PARTIALLY_SHIPPED if remaining else OrderStatus.SHIPPED
        self._record(order, status, "Shipped " + ", ".join(f"{n} × {sku}" for sku, n in quantities.items()))

    def cancel(self, order_id: int) -> None:
        order = self.orders[order_id]
        if order.status not in (OrderStatus.CREATED, OrderStatus.RESERVED, OrderStatus.PARTIALLY_SHIPPED):
            raise ValueError("This order has no open quantities to cancel.")
        for line in order.items.values():
            stock = self.stock(line.sku)
            stock.reserved -= line.reserved
            stock.available += line.reserved
            line.cancelled = line.ordered - line.shipped
            line.reserved = 0
        partial = any(line.shipped for line in order.items.values())
        status = OrderStatus.PARTIALLY_CANCELLED if partial else OrderStatus.CANCELLED
        self._record(order, status, "Open quantities cancelled")

    def pending(self) -> list[Order]:
        active = (order for order in self.orders.values() if order.active)
        return sorted(active, key=lambda order: (order.priority != OrderPriority.HIGH, order.id))

    def return_goods(self, order_id: int, quantities: dict[str, int]) -> None:
        order = self.orders[order_id]
        if order.status not in (OrderStatus.SHIPPED, OrderStatus.PARTIALLY_CANCELLED,
                                OrderStatus.PARTIALLY_RETURNED):
            raise ValueError("Finish shipping or cancel the remainder before recording a return.")
        if not quantities:
            raise ValueError("Enter a return quantity.")
        for sku, count in quantities.items():
            line = order.items.get(sku)
            if line is None or quantity(count) > line.shipped - line.returned:
                raise ValueError(f"Return exceeds outstanding shipped quantity for {sku}.")
        for sku, count in quantities.items():
            order.items[sku].returned += count
            self.stock(sku).available += count
        complete = all(line.returned == line.shipped for line in order.items.values())
        status = OrderStatus.RETURNED if complete else OrderStatus.PARTIALLY_RETURNED
        self._record(order, status, "Returned " + ", ".join(f"{n} × {sku}" for sku, n in quantities.items()))

    def summary(self) -> dict[str, int]:
        stock = self.inventory.values()
        active = len(self.pending())
        return {
            "products": len(self.inventory),
            "available": sum(entry.available for entry in stock),
            "reserved": sum(entry.reserved for entry in stock),
            "active": active,
            "completed": len(self.orders) - active,
        }

    def _record(self, order: Order, status: OrderStatus, message: str) -> None:
        order.record(status, message)
        self.activity.append((order.id, message))
