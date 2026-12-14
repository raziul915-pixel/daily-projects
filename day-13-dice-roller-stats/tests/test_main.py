import unittest

import main as app


class DiceTests(unittest.TestCase):
    def test_seed(self):
        self.assertEqual(app.rolls(30, seed=4), app.rolls(30, seed=4))

    def test_range(self):
        values = app.rolls(100, sides=6, seed=1)
        self.assertTrue(all(1 <= value <= 6 for value in values))

    def test_distribution(self):
        self.assertEqual(app.distribution([1, 1, 2, 6]), {1: 2, 2: 1, 6: 1})

    def test_average_empty(self):
        self.assertEqual(app.average([]), 0.0)


if __name__ == "__main__":
    unittest.main()
