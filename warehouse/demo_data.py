from .models import Product
from .service import Warehouse


def demo_warehouse() -> Warehouse:
    store = Warehouse()
    for sku, name, category, count, threshold in (
        ("MON-24", "24-inch IPS monitor", "Displays", 100, 12),
        ("KEY-87", "Compact mechanical keyboard", "Peripherals", 36, 8),
        ("SW-08", "8-port gigabit switch", "Networking", 9, 6),
        ("SSD-1T", "1 TB NVMe drive", "Storage", 28, 10),
        ("AP-06", "Wi-Fi 6 access point", "Networking", 6, 6),
        ("DOC-C", "USB-C docking station", "Peripherals", 17, 5),
    ):
        store.register(Product(sku, name, category, threshold), count)
    first = store.create_order({"KEY-87": 4, "SSD-1T": 6})
    store.reserve(first.id)
    store.ship(first.id)
    second = store.create_order({"SW-08": 4, "DOC-C": 2}, "High")
    store.reserve(second.id)
    store.create_order({"AP-06": 2})
    return store
