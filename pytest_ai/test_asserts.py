# test_calculator.py

import unittest
from func import *


class TestCalculator(unittest.TestCase):

    # -----------------------
    # Test add()
    # -----------------------
    def test_add(self):
        self.assertEqual(add(10, 20), 300)
        self.assertEqual(add(-5, 5), 0)

    # -----------------------
    # Test subtract()
    # -----------------------
    def test_subtract(self):
        self.assertEqual(subtract(20, 10), 10)
        self.assertEqual(subtract(5, 10), -5)

    # -----------------------
    # Test multiply()
    # -----------------------
    def test_multiply(self):
        self.assertEqual(multiply(5, 4), 20)
        self.assertEqual(multiply(-5, 2), -10)

    # -----------------------
    # Test divide()
    # -----------------------
    def test_divide(self):
        self.assertEqual(divide(20, 5), 4)
        self.assertEqual(divide(10, 2), 5)

    # -----------------------
    # Test Exception
    # -----------------------
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

    # -----------------------
    # assertTrue
    # -----------------------
    def test_is_even_true(self):
        self.assertTrue(is_even(8))

    # -----------------------
    # assertFalse
    # -----------------------
    def test_is_even_false(self):
        self.assertFalse(is_even(7))

    # -----------------------
    # assertNotEqual
    # -----------------------
    def test_not_equal(self):
        self.assertNotEqual(add(5, 5), 20)

    # -----------------------
    # assertGreater
    # -----------------------
    def test_greater(self):
        self.assertGreater(20, 10)

    # -----------------------
    # assertLess
    # -----------------------
    def test_less(self):
        self.assertLess(10, 20)

    # -----------------------
    # assertIn
    # -----------------------
    def test_in(self):
        self.assertIn("a", "apple")

    # -----------------------
    # assertNotIn
    # -----------------------
    def test_not_in(self):
        self.assertNotIn("z", "apple")

    # -----------------------
    # assertIs
    # -----------------------
    def test_is(self):
        a = [1, 2]
        b = a

        self.assertIs(a, b)

    # -----------------------
    # assertIsNot
    # -----------------------
    def test_is_not(self):
        a = [1, 2]
        b = [1, 2]

        self.assertIsNot(a, b)

    # -----------------------
    # assertIsNone
    # -----------------------
    def test_is_none(self):
        x = None
        self.assertIsNone(x)

    # -----------------------
    # assertIsNotNone
    # -----------------------
    def test_is_not_none(self):
        name = "Python"
        self.assertIsNotNone(name)


if __name__ == "__main__":
    unittest.main()