import unittest

from baseline import score


class BaselineTest(unittest.TestCase):
    def test_fit_uses_only_train(self):
        self.assertEqual(score(["late", "ok", "ok"], ["late", "late"]), ("ok", 0, 2))

    def test_tie_is_deterministic(self):
        self.assertEqual(score(["ok", "late"], ["late"]), ("late", 1, 1))

    def test_empty_split(self):
        with self.assertRaises(ValueError):
            score(["ok"], [])
