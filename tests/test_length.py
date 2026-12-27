"""Tests for password length analysis."""

import unittest

from password_strength_analyzer.length import calculate_length_score


class TestLengthScore(unittest.TestCase):
    """Test password length scoring boundaries."""

    def test_length_score_boundaries(self):
        test_cases = [
            ("", 0),
            ("a" * 7, 0),
            ("a" * 8, 20),
            ("a" * 11, 20),
            ("a" * 12, 40),
            ("a" * 15, 40),
            ("a" * 16, 60),
            ("a" * 19, 60),
            ("a" * 20, 80),
        ]

        for password, expected_score in test_cases:
            with self.subTest(length=len(password)):
                self.assertEqual(
                    calculate_length_score(password),
                    expected_score,
                )


if __name__ == "__main__":
    unittest.main()
