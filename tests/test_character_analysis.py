"""Tests for password character analysis."""

import unittest

from password_strength_analyzer.character_analysis import (
    analyze_characters,
    calculate_diversity_score,
)


class TestCharacterAnalysis(unittest.TestCase):
    """Test character category detection."""

    def test_all_character_categories(self):
        result = analyze_characters("Hello123!")

        self.assertEqual(
            result,
            {
                "lowercase": True,
                "uppercase": True,
                "digits": True,
                "special": True,
            },
        )

    def test_lowercase_only(self):
        result = analyze_characters("hello")

        self.assertEqual(
            calculate_diversity_score(result),
            5,
        )

    def test_uppercase_only(self):
        result = analyze_characters("HELLO")

        self.assertEqual(
            calculate_diversity_score(result),
            5,
        )

    def test_digits_only(self):
        result = analyze_characters("123456")

        self.assertEqual(
            calculate_diversity_score(result),
            5,
        )

    def test_special_characters_only(self):
        result = analyze_characters("!@#$%")

        self.assertEqual(
            calculate_diversity_score(result),
            5,
        )

    def test_empty_password(self):
        result = analyze_characters("")

        self.assertEqual(
            calculate_diversity_score(result),
            0,
        )

    def test_all_categories_score_twenty(self):
        result = analyze_characters("Hello123!")

        self.assertEqual(
            calculate_diversity_score(result),
            20,
        )


if __name__ == "__main__":
    unittest.main()
