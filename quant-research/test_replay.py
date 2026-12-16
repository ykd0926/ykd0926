"""在本目录运行 python -m unittest -v。"""

import unittest

from replay import pearson, replay


class LedgerTests(unittest.TestCase):
    def test_first_divergence_and_settlement(self):
        correct = replay(8_000, early=False)
        early = replay(8_000, early=True)
        self.assertEqual((correct.kept, correct.b_shares, correct.cash_before_c),
                         ("甲", 0, 10_000))
        self.assertEqual((early.kept, early.b_shares, early.cash_before_c),
                         ("乙", 300, 7_000))
        self.assertEqual((correct.cash_after_c, correct.pending), (2_000, 0))
        self.assertEqual((early.cash_after_c, early.pending), (0, 3_000))

    def test_same_order_different_available_cash(self):
        # 意向金额、按时序买丙股数、提前使用信息买丙股数。
        for amount, correct, early in [
            (6_000, 600, 600),
            (7_000, 700, 700),
            (7_999, 700, 700),
            (8_000, 800, 700),
            (9_000, 900, 700),
        ]:
            with self.subTest(amount=amount):
                a = replay(amount, early=False)
                b = replay(amount, early=True)
                self.assertNotEqual(a.kept, b.kept)
                self.assertEqual((a.c_shares, b.c_shares), (correct, early))
                self.assertEqual(a.day3_cash, 10_000 - 10 * correct)
                self.assertEqual(b.day3_cash, 10_000 - 10 * early)
                self.assertEqual((a.day3_total, b.day3_total), (10_000, 10_000))

    def test_negative_budget(self):
        with self.assertRaises(ValueError):
            replay(-1, early=False)


class PearsonTests(unittest.TestCase):
    def test_synthetic_examples(self):
        x = [-2, -1, 0, 1, 2]
        square = pearson(x, [2, -1, -2, -1, 2])
        linear = pearson(x, [-3, -1, 1, 3, 5])
        self.assertEqual((square.n, square.r), (5, 0.0))
        self.assertEqual((linear.n, linear.r), (5, 1.0))

    def test_pairwise_removal_preserves_alignment(self):
        result = pearson([1, None, 2, 7, 3, float("inf")],
                         [3, 9, 2, float("nan"), 1, 4])
        self.assertEqual((result.n, result.r), (3, -1.0))

    def test_undefined_is_not_zero(self):
        for x, y, n in [
            ([], [], 0),
            ([1, 2], [None, 1], 1),
            ([1, 1, 2], [3, 4, None], 2),
            ([1, 2, 3], [4, 4, 4], 3),
        ]:
            with self.subTest(x=x, y=y):
                result = pearson(x, y)
                self.assertEqual(result.n, n)
                self.assertIsNone(result.r)
                self.assertTrue(result.note)

    def test_two_nonconstant_pairs_give_a_warning(self):
        result = pearson([1, 2], [4, 2])
        self.assertEqual((result.n, result.r), (2, -1.0))
        self.assertTrue(result.note)

    def test_unequal_lengths(self):
        with self.assertRaises(ValueError):
            pearson([1, 2], [1])


if __name__ == "__main__":
    unittest.main()
