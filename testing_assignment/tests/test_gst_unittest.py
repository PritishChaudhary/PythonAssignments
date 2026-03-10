import unittest
from src.gst import price_with_gst

class TestPriceWithGST(unittest.TestCase):

    #Individual positive tests
    def test_five_percent(self):
        self.assertEqual(price_with_gst(100, 0.05), 105.0)

    def test_twelve_percent(self):
        self.assertEqual(price_with_gst(100, 0.12), 112.0)

    def test_eighteen_percent(self):
        self.assertEqual(price_with_gst(100, 0.18), 118.0)

    def test_twentyeight_percent(self):
        self.assertEqual(price_with_gst(100, 0.28), 128.0)

    def test_zero_price(self):
        self.assertEqual(price_with_gst(0, 0.18), 0.0)

    def test_zero_rate(self):
        self.assertEqual(price_with_gst(100, 0.0), 100.0)

    def test_float_price(self):
        self.assertEqual(price_with_gst(49.99, 0.18), 58.99)

    # subTest = parametrize equivalent in unittest
    def test_multiple_slabs_subtest(self):
        cases = [
            (100, 0.05, 105.0),
            (100, 0.12, 112.0),
            (100, 0.18, 118.0),
            (100, 0.28, 128.0),
        ]
        for price, rate, expected in cases:
            with self.subTest(price=price, rate=rate):
                self.assertEqual(price_with_gst(price, rate), expected)

    #Negative tests:

    #negative price
    def test_negative_price(self):
        with self.assertRaises(ValueError):
            price_with_gst(-100, 0.18)

    #negative rate
    def test_negative_rate(self):
        with self.assertRaises(ValueError):
            price_with_gst(100, -0.18)

    #both negative price and rate
    def test_both_negative(self):
        with self.assertRaises(ValueError):
            price_with_gst(-100, -0.18)

    #Edgecases:

    #result must be rounded to 2 decimal places
    def test_rounded_to_two_decimals(self):
        result = price_with_gst(1.005, 0.10)
        self.assertEqual(result, round(result, 2))

    #return type must be float
    def test_return_type_float(self):
        self.assertIsInstance(price_with_gst(100, 0.18), float)

    #large amount
    def test_large_amount(self):
        self.assertEqual(price_with_gst(10000, 0.28), 12800.0)

if __name__ == "__main__":
    unittest.main()