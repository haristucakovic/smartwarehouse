from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    category: str


    def __post_init__(self):
        for field in ("sku", "name", "category"):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"Enter a product {field}.")
            cleaned = value.strip().upper() if field == "sku" else value.strip()
            object.__setattr__(self, field, cleaned)
