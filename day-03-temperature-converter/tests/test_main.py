import unittest

import main as app


class ConverterTests(unittest.TestCase):
    def test_freezing(self):
        self.assertEqual(app.c_to_f(0.0), 32.0)

    def test_boiling(self):
        self.assertEqual(app.c_to_f(100.0), 212.0)

    def test_roundtrip(self):
        self.assertAlmostEqual(app.f_to_c(app.c_to_f(37.0)), 37.0)

    def test_equal_point(self):
        self.assertAlmostEqual(app.c_to_f(-40.0), -40.0)

    def test_bad_unit(self):
        with self.assertRaises(ValueError):
            app.convert(1.0, "K")


if __name__ == "__main__":
    unittest.main()
