import unittest
from  func import add,subtract,multiply,divide

class Testcals(unittest.TestCase):

    def test_add(self):
        self.assertNotEqual(add(3,3),6) 
    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(multiply(10, 2), 20)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5) 

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)    


class Testsample1(unittest.TestCase) :
     def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0) 

if __name__ == "__main__":
    unittest.main()