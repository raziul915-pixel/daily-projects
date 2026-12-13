import unittest

import main as app


class LogTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(app.parse("2026-11-29 INFO hello"), ("INFO", "hello"))

    def test_bad_line(self):
        self.assertIsNone(app.parse("random text"))

    def test_counts(self):
        lines = ["a INFO x", "b WARN y", "c INFO z", "broken"]
        self.assertEqual(app.analyze(lines), {"INFO": 2, "WARN": 1, "ERROR": 0})

    def test_empty(self):
        self.assertEqual(app.analyze([]), {"INFO": 0, "WARN": 0, "ERROR": 0})


if __name__ == "__main__":
    unittest.main()
