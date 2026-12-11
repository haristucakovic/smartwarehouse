from dataclasses import dataclass, field
from enum import StrEnum


class OrderPriority(StrEnum):
    NORMAL = "Normal"
    HIGH = "High"


class OrderStatus(StrEnum):
    CREATED = "Created"
    RESERVED = "Reserved"
    PARTIALLY_SHIPPED = "Partially shipped"
    SHIPPED = "Shipped"
    PARTIALLY_RETURNED = "Partially returned"
    RETURNED = "Returned"
    CANCELLED = "Cancelled"
    PARTIALLY_CANCELLED = "Partially cancelled"


@dataclass
class OrderItem:
    sku: str
    ordered: int
    reserved: int = 0
    shipped: int = 0
    cancelled: int = 0
    returned: int = 0


@dataclass
class Order:
    id: int
    items: dict[str, OrderItem]
    priority: OrderPriority = OrderPriority.NORMAL
    status: OrderStatus = OrderStatus.CREATED
    history: list[str] = field(default_factory=lambda: ["Order created"])

    @property
    def active(self) -> bool:
        return self.status in (OrderStatus.CREATED, OrderStatus.RESERVED, OrderStatus.PARTIALLY_SHIPPED)

    def record(self, status: OrderStatus, message: str) -> None:
        self.status = status
        self.history.append(message)
