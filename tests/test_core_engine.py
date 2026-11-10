import unittest
from core_engine import compare_baskets

class TestLeclerc(unittest.TestCase):
    def test_basket(self):
        cat = {"Lait Demi-Ecreme 1L": 1.05, "Pates Penne 500g": 0.89}
        items = [{"name": "Lait Demi-Ecreme 1L", "qty": 3}, {"name": "Pates Penne 500g", "qty": 2}]
        res = compare_baskets(items, cat)
        self.assertAlmostEqual(res["total_cost"], 3*1.05 + 2*0.89)

if __name__ == "__main__":
    unittest.main()
