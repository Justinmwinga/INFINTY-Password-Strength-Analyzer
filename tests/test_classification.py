"""Tests for password strength classification."""

import unittest

from password_strength_analyzer.classification import (
    classify_password_strength,
)


class TestPasswordClassification(unittest.TestCase):
    """Test password strength categories."""

    def test_very_weak(self):
        self.assertEqual(classify_password_strength(0), "Very Weak")
        self.assertEqual(classify_password_strength(19), "Very Weak")

    def test_weak(self):
        self.assertEqual(classify_password_strength(20), "Weak")
        self.assertEqual(classify_password_strength(39), "Weak")

    def test_fair(self):
        self.assertEqual(classify_password_strength(40), "Fair")
        self.assertEqual(classify_password_strength(59), "Fair")

    def test_strong(self):
        self.assertEqual(classify_password_strength(60), "Strong")
        self.assertEqual(classify_password_strength(79), "Strong")

    def test_very_strong(self):
        self.assertEqual(classify_password_strength(80), "Very Strong")
        self.assertEqual(classify_password_strength(100), "Very Strong")

    def test_negative_score(self):
        with self.assertRaises(ValueError):
            classify_password_strength(-1)

    def test_score_above_maximum(self):
        with self.assertRaises(ValueError):
            classify_password_strength(101)


if __name__ == "__main__":
    unittest.main()
