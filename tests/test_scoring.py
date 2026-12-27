"""Tests for final password score calculation."""

import unittest

from password_strength_analyzer.scoring import calculate_final_score


class TestFinalScoring(unittest.TestCase):
    """Test final password score calculations."""

    def test_normal_score(self):
        self.assertEqual(calculate_final_score(60, 20, 10), 70)

    def test_maximum_score(self):
        self.assertEqual(calculate_final_score(80, 20, 0), 100)

    def test_minimum_score(self):
        self.assertEqual(calculate_final_score(0, 0, 0), 0)

    def test_negative_score_is_clamped_to_zero(self):
        self.assertEqual(calculate_final_score(0, 0, 30), 0)

    def test_score_above_one_hundred_is_clamped(self):
        self.assertEqual(calculate_final_score(100, 20, 0), 100)

    def test_zero_penalty(self):
        self.assertEqual(calculate_final_score(40, 15, 0), 55)

    def test_penalty_deduction(self):
        self.assertEqual(calculate_final_score(80, 20, 30), 70)


if __name__ == "__main__":
    unittest.main()
