"""
InventoryManager: business logic for the inventory system.

Responsibilities:
- Add, list, search, update and delete products.
- Validate user input (unique ID, non-negative quantity and price).
- Persist the inventory to a JSON file and reload it on start-up.
- Report total stock value and low-stock items.
"""

from __future__ import annotations

import json
import os
from typing import List, Optional

from product import Product


class InventoryError(Exception):
    """Raised when an inventory operation violates a business rule."""


class InventoryManager:
    def __init__(self, data_file: str = "data/inventory.json"):
        self.data_file = data_file
        self.products: dict[str, Product] = {}
        self._load()

    # ---------- persistence ----------

    def _load(self) -> None:
        if not os.path.exists(self.data_file):
            return
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                raw = json.load(f)
            self.products = {
                item["product_id"]: Product.from_dict(item) for item in raw
            }
        except (json.JSONDecodeError, KeyError, ValueError):
            # A corrupted file should not crash the application; start empty.
            self.products = {}

    def save(self) -> None:
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        payload = [p.to_dict() for p in self.products.values()]
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

    # ---------- validation helpers ----------

    @staticmethod
    def _validate_non_negative(number: float, field: str) -> None:
        if number < 0:
            raise InventoryError(f"{field} cannot be negative.")

    # ---------- CRUD ----------

    def add_product(self, product_id: str, name: str, category: str,
                    quantity: int, unit_price: float) -> Product:
        product_id = product_id.strip()
        if not product_id:
            raise InventoryError("Product ID cannot be empty.")
        if product_id in self.products:
            raise InventoryError(f"Product ID '{product_id}' already exists.")
        if not name.strip():
            raise InventoryError("Product name cannot be empty.")
        self._validate_non_negative(quantity, "Quantity")
        self._validate_non_negative(unit_price, "Unit price")

        product = Product(product_id, name, category, quantity, unit_price)
        self.products[product_id] = product
        self.save()
        return product

    def list_products(self) -> List[Product]:
        return sorted(self.products.values(), key=lambda p: p.product_id)

    def get_product(self, product_id: str) -> Optional[Product]:
        return self.products.get(product_id.strip())

    def search(self, keyword: str) -> List[Product]:
        keyword = keyword.strip().lower()
        if not keyword:
            return self.list_products()
        return [
            p for p in self.products.values()
            if keyword in p.name.lower()
            or keyword in p.category.lower()
            or keyword in p.product_id.lower()
        ]

    def update_product(self, product_id: str, name: Optional[str] = None,
                       category: Optional[str] = None,
                       quantity: Optional[int] = None,
                       unit_price: Optional[float] = None) -> Product:
        product = self.get_product(product_id)
        if product is None:
            raise InventoryError(f"Product '{product_id}' not found.")

        if name is not None and name.strip():
            product.name = name.strip()
        if category is not None and category.strip():
            product.category = category.strip()
        if quantity is not None:
            self._validate_non_negative(quantity, "Quantity")
            product.quantity = quantity
        if unit_price is not None:
            self._validate_non_negative(unit_price, "Unit price")
            product.unit_price = unit_price

        self.save()
        return product

    def delete_product(self, product_id: str) -> None:
        if self.get_product(product_id) is None:
            raise InventoryError(f"Product '{product_id}' not found.")
        del self.products[product_id.strip()]
        self.save()

    # ---------- reports ----------

    def total_stock_value(self) -> float:
        return round(sum(p.stock_value() for p in self.products.values()), 2)

    def low_stock(self, threshold: int) -> List[Product]:
        return [p for p in self.products.values() if p.quantity <= threshold]
