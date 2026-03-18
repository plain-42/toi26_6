import unittest
from task3 import factorial


class TestFactorial(unittest.TestCase):

    def test_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_one(self):
        self.assertEqual(factorial(1), 1)

    def test_small_positive(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(6), 720)

    def test_normal_positive(self):
        self.assertEqual(factorial(10), 3628800)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_negative_message(self):
        with self.assertRaises(ValueError) as ctx:
            factorial(-5)
        self.assertIn("отрицательного", str(ctx.exception))

    def test_overflow_raises(self):
        with self.assertRaises(ValueError):
            factorial(10000)


if __name__ == "__main__":
    # python3 unittest test_task3.py -v
    unittest.main()
