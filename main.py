"""
Command-line interface for the inventory management system.

Run with:  python3 main.py
The inventory is stored in data/inventory.json and is kept between sessions.
"""

from __future__ import annotations

from inventory import InventoryManager, InventoryError


def ask_int(prompt: str) -> int:
    return int(input(prompt).strip())


def ask_float(prompt: str) -> float:
    return float(input(prompt).strip())


def print_table(products) -> None:
    if not products:
        print("  (no products)")
        return
    for p in products:
        print("  " + str(p))


def main() -> None:
    manager = InventoryManager()
    menu = """
===== Inventory Management System =====
1. Add product
2. List all products
3. Search product
4. Update product
5. Delete product
6. Show total stock value
7. Show low-stock items
0. Save and exit
---------------------------------------"""

    while True:
        print(menu)
        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                pid = input("Product ID: ")
                name = input("Name: ")
                category = input("Category: ")
                qty = ask_int("Quantity: ")
                price = ask_float("Unit price: ")
                p = manager.add_product(pid, name, category, qty, price)
                print(f"  Added: {p}")

            elif choice == "2":
                print_table(manager.list_products())

            elif choice == "3":
                keyword = input("Keyword (ID / name / category): ")
                print_table(manager.search(keyword))

            elif choice == "4":
                pid = input("Product ID to update: ")
                name = input("New name (blank to keep): ") or None
                category = input("New category (blank to keep): ") or None
                qty_raw = input("New quantity (blank to keep): ").strip()
                price_raw = input("New unit price (blank to keep): ").strip()
                qty = int(qty_raw) if qty_raw else None
                price = float(price_raw) if price_raw else None
                p = manager.update_product(pid, name, category, qty, price)
                print(f"  Updated: {p}")

            elif choice == "5":
                pid = input("Product ID to delete: ")
                manager.delete_product(pid)
                print(f"  Product '{pid}' deleted.")

            elif choice == "6":
                print(f"  Total stock value: ${manager.total_stock_value():.2f}")

            elif choice == "7":
                threshold = ask_int("Low-stock threshold: ")
                print_table(manager.low_stock(threshold))

            elif choice == "0":
                manager.save()
                print("  Saved. Goodbye.")
                break

            else:
                print("  Invalid option, please try again.")

        except InventoryError as e:
            print(f"  Error: {e}")
        except ValueError:
            print("  Error: please enter a valid number for quantity / price.")


if __name__ == "__main__":
    main()
