import unittest

import main as app


class CoinTests(unittest.TestCase):
    def test_seed_is_reproducible(self):
        self.assertEqual(app.flips(20, 7), app.flips(20, 7))

    def test_different_seeds_differ(self):
        self.assertNotEqual(app.flips(20, 1), app.flips(20, 2))

    def test_summary(self):
        result = app.summary(["H", "H", "T", "T"])
        self.assertEqual(result, {"n": 4, "H": 2, "T": 2, "heads_pct": 50.0})

    def test_streak(self):
        self.assertEqual(app.longest_streak(["H", "H", "T", "T", "T"]), 3)
        self.assertEqual(app.longest_streak([]), 0)


if __name__ == "__main__":
    unittest.main()
