from dataclasses import dataclass

from .models import Product


def quantity(value: int, minimum: int = 1) -> int:
    if type(value) is not int or value < minimum:
        raise ValueError(f"Quantity must be a whole number of at least {minimum}.")
    return value


@dataclass
class Inventory:
    product: Product
    available: int
    reserved: int = 0

    @property
    def physical(self) -> int:
        return self.available + self.reserved

    @property
    def low(self) -> bool:
        threshold = self.product.threshold
        return threshold is not None and self.available <= threshold
