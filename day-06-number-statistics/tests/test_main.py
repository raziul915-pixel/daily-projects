import unittest

import main as app


class StatsTests(unittest.TestCase):
    def test_stats(self):
        result = app.stats([1, 2, 3, 4])
        self.assertEqual(result["count"], 4)
        self.assertEqual(result["min"], 1)
        self.assertEqual(result["max"], 4)
        self.assertEqual(result["mean"], 2.5)
        self.assertEqual(result["median"], 2.5)

    def test_odd_median(self):
        self.assertEqual(app.median([3, 1, 2]), 2)

    def test_empty_median(self):
        with self.assertRaises(ValueError):
            app.median([])

    def test_parse(self):
        self.assertEqual(app.parse(" 1, 2 ,3"), [1.0, 2.0, 3.0])


if __name__ == "__main__":
    unittest.main()
