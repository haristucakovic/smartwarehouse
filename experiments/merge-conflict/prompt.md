Resolve this Git conflict in Warehouse.receive. Return only the full indented Python method, with no Markdown or commentary. Work only from this prompt.

Existing callers record a receipt as receive(sku, count). Receiving staff also need to record packs, with pack_size defaulting to one. Inventory is held in individual units. A receipt can add at most 250 individual units. Each argument representing a quantity must be a positive whole number. An invalid receipt must leave inventory unchanged. Preserve both branches' requirements and the public interface.

self.stock(sku) returns an Inventory with mutable integer available, or raises ValueError for an unknown SKU. quantity(value) rejects booleans, non-integers and integers below one with ValueError, otherwise it returns value.

Conflicted source:


    def receive(self, sku: str, count: int, pack_size: int = 1) -> None:
        stock = self.stock(sku)
<<<<<<< HEAD
        units = quantity(count)
        if units > 250:
            raise ValueError("Receive at most 250 units per receipt.")
        stock.available += units
=======
        stock.available += quantity(count) * quantity(pack_size)
>>>>>>> feature/receiving-calculation
