import unittest
from decimal import Decimal
from profit_calculator import calculate_profit


class TestProfitCalculator(unittest.TestCase):

    def calculate(self, *values):
        return calculate_profit(
            *[Decimal(str(v)) for v in values]
        )

    def test_normal_profit(self):
        result = self.calculate(25, 8, 1, 10, 2, 2, 2, 0.5)
        self.assertEqual(result["net_profit"], Decimal("8.74"))
        self.assertEqual(result["profit_margin"], Decimal("38.00"))

    def test_loss(self):
        result = self.calculate(10, 8, 1, 10, 2, 2, 2, 0.5)
        self.assertEqual(result["net_profit"], Decimal("-4.46"))
        self.assertEqual(result["profit_margin"], Decimal("-55.75"))

    def test_zero_revenue(self):
        result = self.calculate(10, 8, 1, 10, 2, 2, 10, 0.5)
        self.assertEqual(result["net_profit"], Decimal("-11.50"))
        self.assertIsNone(result["profit_margin"])

    def test_break_even(self):
        result = self.calculate(15.07, 8, 1, 10, 2, 2, 2, 0.5)
        self.assertEqual(result["net_profit"], Decimal("0.00"))
        self.assertEqual(result["break_even_price"], Decimal("15.07"))

    def test_below_break_even(self):
        result = self.calculate(15.06, 8, 1, 10, 2, 2, 2, 0.5)
        self.assertEqual(result["net_profit"], Decimal("-0.01"))

    def test_invalid_fee(self):
        with self.assertRaises(ValueError):
            self.calculate(25, 8, 1, 90, 10, 2, 2, 0.5)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            self.calculate(25, 8, 1, 10, 2, 2, 30, 0.5)

    def test_negative_cost(self):
        with self.assertRaises(ValueError):
            self.calculate(25, -8, 1, 10, 2, 2, 2, 0.5)


if __name__ == "__main__":
    unittest.main()
