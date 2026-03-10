import unittest
from src.repo import InMemoryRepo

class TestInMemoryRepo(unittest.TestCase):
    # setUp creates a FRESH repo before every test
    def setUp(self):
        self.repo = InMemoryRepo()

    # tearDown clears repo after every test
    def tearDown(self):
        self.repo.clear()

    # Positive: add and get item
    def test_add_and_get(self):
        self.repo.add("user_101", "John")
        self.assertEqual(self.repo.get("user_101"), "John")

    # Positive: add multiple items
    def test_add_multiple_items(self):
        self.repo.add("product_01", "Laptop")
        self.repo.add("product_02", "Phone")
        self.assertEqual(self.repo.get("product_01"), "Laptop")
        self.assertEqual(self.repo.get("product_02"), "Phone")

    # Positive: clear removes all items
    def test_clear_empties_repo(self):
        self.repo.add("order_01", "Pizza")
        self.repo.clear()
        with self.assertRaises(KeyError):
            self.repo.get("order_01")

    # Positive: add same key after clear works
    def test_add_after_clear(self):
        self.repo.add("student_01", "David")
        self.repo.clear()
        self.repo.add("student_01", "David Miller")  # should not raise
        self.assertEqual(self.repo.get("student_01"), "David Miller")

    # Negative: duplicate key must raise KeyError
    def test_duplicate_key(self):
        self.repo.add("user_101", "John")
        with self.assertRaises(KeyError):
            self.repo.add("user_101", "John Cena")

    # Negative: get missing key must raise KeyError
    def test_get_missing_key(self):
        with self.assertRaises(KeyError):
            self.repo.get("product_199")

    # Negative: duplicate must not overwrite value
    def test_duplicate_does_not_overwrite(self):
        self.repo.add("employee_01", "David")
        try:
            self.repo.add("employee_01", "David Miller")
        except KeyError:
            pass
        self.assertEqual(self.repo.get("employee_01"), "David Miller")

    #Edgecases:
    #None as value should be allowed
    def test_add_none_value(self):
        self.repo.add("user_101", None)
        self.assertIsNone(self.repo.get("user_101"))

    #clearing already empty repo must not crash
    def test_clear_empty_repo_safe(self):
        self.repo.clear()

    #get after clear should raise KeyError
    def test_get_after_clear_raises(self):
        self.repo.add("product_01", "Laptop")
        self.repo.clear()
        with self.assertRaises(KeyError):
            self.repo.get("product_01")

if __name__ == "__main__":
    unittest.main()
