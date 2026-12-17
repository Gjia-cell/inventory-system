"""
Product model for the inventory management portfolio project.

A Product stores the basic information of one stock item.
The class also handles conversion to/from a plain dictionary so the
inventory can be saved to and loaded from a JSON file.
"""

from __future__ import annotations


class Product:
    def __init__(self, product_id: str, name: str, category: str,
                 quantity: int, unit_price: float):
        self.product_id = product_id.strip()
        self.name = name.strip()
        self.category = category.strip()
        self.quantity = quantity
        self.unit_price = unit_price

    def stock_value(self) -> float:
        """Return the total value of this product's current stock."""
        return round(self.quantity * self.unit_price, 2)

    def to_dict(self) -> dict:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
            "unit_price": self.unit_price,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        return cls(
            product_id=data["product_id"],
            name=data["name"],
            category=data["category"],
            quantity=int(data["quantity"]),
            unit_price=float(data["unit_price"]),
        )

    def __str__(self) -> str:
        return (f"{self.product_id:<10} {self.name:<22} {self.category:<14} "
                f"Qty: {self.quantity:<5} Price: ${self.unit_price:<8.2f} "
                f"Value: ${self.stock_value():.2f}")
