"""Synthetic order calculations and unit tests. Run: python -m unittest discover -s python-examples"""

import unittest


def order_total(quantity: int, unit_price_cents: int) -> int:
    """Return the order total in cents using non-negative integer inputs."""
    if quantity < 0 or unit_price_cents < 0:
        raise ValueError("Quantity and unit price must be non-negative")
    return quantity * unit_price_cents


class OrderTotalTests(unittest.TestCase):
    def test_single_item(self):
        self.assertEqual(order_total(1, 120), 120)

    def test_multiple_items(self):
        self.assertEqual(order_total(3, 120), 360)

    def test_empty_order(self):
        self.assertEqual(order_total(0, 120), 0)

    def test_negative_inputs(self):
        for quantity, price in [(-1, 120), (1, -120)]:
            with self.subTest(quantity=quantity, price=price):
                with self.assertRaises(ValueError):
                    order_total(quantity, price)


if __name__ == "__main__":
    unittest.main()
