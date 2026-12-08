import unittest

import main as app


class SortTests(unittest.TestCase):
    def test_merge(self):
        self.assertEqual(app.merge([1, 3], [2, 4], lambda value: value), [1, 2, 3, 4])

    def test_sort(self):
        self.assertEqual(app.merge_sort([5, 2, 9, 1]), [1, 2, 5, 9])

    def test_duplicates(self):
        self.assertEqual(app.merge_sort([3, 1, 3, 1]), [1, 1, 3, 3])

    def test_empty(self):
        self.assertEqual(app.merge_sort([]), [])

    def test_stable(self):
        items = [("a", 2), ("b", 1), ("c", 2)]
        result = app.merge_sort(items, key=lambda item: item[1])
        self.assertEqual(result, [("b", 1), ("a", 2), ("c", 2)])


if __name__ == "__main__":
    unittest.main()
