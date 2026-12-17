"""
Basic unit tests for the InventoryManager business logic.

Run with:  python3 -m unittest test_inventory -v
"""

import os
import tempfile
import unittest

from inventory import InventoryManager, InventoryError


class TestInventoryManager(unittest.TestCase):
    def setUp(self):
        # Use a temporary file so tests do not touch real data.
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.tmp.close()
        self.mgr = InventoryManager(self.tmp.name)

    def tearDown(self):
        os.unlink(self.tmp.name)

    def test_add_and_get_product(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        p = self.mgr.get_product("A1")
        self.assertEqual(p.name, "Rice")
        self.assertEqual(p.stock_value(), 50.0)

    def test_duplicate_id_rejected(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        with self.assertRaises(InventoryError):
            self.mgr.add_product("A1", "Flour", "Grocery", 3, 4.0)

    def test_negative_quantity_rejected(self):
        with self.assertRaises(InventoryError):
            self.mgr.add_product("A2", "Sugar", "Grocery", -1, 3.0)

    def test_search_by_keyword(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        self.mgr.add_product("A2", "Soap", "Household", 4, 2.0)
        results = self.mgr.search("soap")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].product_id, "A2")

    def test_update_product(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        self.mgr.update_product("A1", quantity=15)
        self.assertEqual(self.mgr.get_product("A1").quantity, 15)

    def test_delete_product(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        self.mgr.delete_product("A1")
        self.assertIsNone(self.mgr.get_product("A1"))

    def test_low_stock(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        self.mgr.add_product("A2", "Soap", "Household", 2, 2.0)
        low = self.mgr.low_stock(3)
        self.assertEqual([p.product_id for p in low], ["A2"])

    def test_total_value(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        self.mgr.add_product("A2", "Soap", "Household", 2, 2.0)
        self.assertEqual(self.mgr.total_stock_value(), 54.0)

    def test_persistence_reload(self):
        self.mgr.add_product("A1", "Rice", "Grocery", 10, 5.0)
        reloaded = InventoryManager(self.tmp.name)
        self.assertEqual(reloaded.get_product("A1").name, "Rice")


if __name__ == "__main__":
    unittest.main()
