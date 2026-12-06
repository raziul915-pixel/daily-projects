import unittest

import main as app


class PasswordTests(unittest.TestCase):
    def test_rules(self):
        checks = app.rules("Abcdefg1!")
        self.assertEqual(checks, {"length8": True, "digit": True, "upper": True,
                                  "lower": True, "symbol": True})

    def test_strong(self):
        self.assertEqual(app.score("Abcdefg1!"), (5, "excellent", []))

    def test_weak(self):
        total, label, missing = app.score("abc")
        self.assertEqual(label, "weak")
        self.assertIn("digit", missing)


if __name__ == "__main__":
    unittest.main()
