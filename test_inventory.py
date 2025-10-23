import unittest
from inventory import Inventory

class TestInventory(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()

    def test_add_item(self):
        self.inventory.add_item("apple", 10)
        self.assertEqual(self.inventory.get_inventory(), {"apple": 10})

    def test_add_existing_item(self):
        self.inventory.add_item("apple", 10)
        self.inventory.add_item("apple", 5)
        self.assertEqual(self.inventory.get_inventory(), {"apple": 15})

    def test_remove_item(self):
        self.inventory.add_item("apple", 10)
        self.inventory.remove_item("apple", 5)
        self.assertEqual(self.inventory.get_inventory(), {"apple": 5})

    def test_remove_item_completely(self):
        self.inventory.add_item("apple", 10)
        self.inventory.remove_item("apple", 10)
        self.assertEqual(self.inventory.get_inventory(), {})

    def test_remove_more_items_than_exist(self):
        self.inventory.add_item("apple", 10)
        self.inventory.remove_item("apple", 15)
        self.assertEqual(self.inventory.get_inventory(), {})

    def test_remove_non_existent_item(self):
        self.inventory.remove_item("orange", 5)
        self.assertEqual(self.inventory.get_inventory(), {})

if __name__ == '__main__':
    unittest.main()
