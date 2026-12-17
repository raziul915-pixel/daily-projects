import unittest

import main as app


class DrillTests(unittest.TestCase):
    def test_tokenize(self):
        self.assertEqual(app.tokenize("Hi, there!"), ["hi", "there"])

    def test_rank(self):
        self.assertEqual(app.rank(["a", "b", "a"]), [("a", 2), ("b", 1)])

    def test_report(self):
        self.assertEqual(app.report("a a b")["tokens"], 3)


if __name__ == "__main__":
    unittest.main()
