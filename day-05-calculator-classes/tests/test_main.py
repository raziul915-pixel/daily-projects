import unittest

import main as app


class CalculatorTests(unittest.TestCase):
    def test_operations(self):
        calc = app.Calculator()
        self.assertEqual(calc.add(2, 3), 5)
        self.assertEqual(calc.sub(5, 2), 3)
        self.assertEqual(calc.mul(3, 4), 12)
        self.assertEqual(calc.div(9, 3), 3)

    def test_zero_division(self):
        with self.assertRaises(ZeroDivisionError):
            app.Calculator().div(1, 0)

    def test_history(self):
        calc = app.Calculator()
        self.assertIsNone(calc.last())
        calc.add(1, 1)
        calc.mul(2, 2)
        self.assertEqual(len(calc.history), 2)
        self.assertEqual(calc.last()[0], "mul")


if __name__ == "__main__":
    unittest.main()
