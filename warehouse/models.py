from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    category: str
    threshold: int | None = None


    def __post_init__(self):
        if self.threshold is not None and (type(self.threshold) is not int or self.threshold < 0):
            raise ValueError("Threshold must be a nonnegative whole number.")
        for field in ("sku", "name", "category"):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Enter a product {field}.")
            cleaned = value.strip().upper() if field == "sku" else value.strip()
            object.__setattr__(self, field, cleaned)
