"""Tests for password security recommendations."""

import unittest

from password_strength_analyzer.recommendations import (
    generate_recommendations,
)


class TestSecurityRecommendations(unittest.TestCase):
    """Test security recommendation generation."""

    def setUp(self):
        self.character_analysis = {
            "lowercase": True,
            "uppercase": True,
            "digits": True,
            "special": True,
        }

        self.patterns = {
            "common_password": False,
            "repeated_characters": False,
            "sequential_characters": False,
            "keyboard_sequence": False,
        }

    def test_short_password_recommendation(self):
        result = generate_recommendations(10, self.character_analysis, self.patterns)

        self.assertTrue(any("longer password" in item for item in result))

    def test_common_password_recommendation(self):
        patterns = self.patterns.copy()
        patterns["common_password"] = True

        result = generate_recommendations(20, self.character_analysis, patterns)

        self.assertTrue(any("common passwords" in item for item in result))

    def test_repeated_character_recommendation(self):
        patterns = self.patterns.copy()
        patterns["repeated_characters"] = True

        result = generate_recommendations(20, self.character_analysis, patterns)

        self.assertTrue(any("identical" in item for item in result))

    def test_sequential_character_recommendation(self):
        patterns = self.patterns.copy()
        patterns["sequential_characters"] = True

        result = generate_recommendations(20, self.character_analysis, patterns)

        self.assertTrue(any("sequences" in item for item in result))

    def test_keyboard_sequence_recommendation(self):
        patterns = self.patterns.copy()
        patterns["keyboard_sequence"] = True

        result = generate_recommendations(20, self.character_analysis, patterns)

        self.assertTrue(any("keyboard" in item for item in result))

    def test_low_character_diversity_recommendation(self):
        character_analysis = {
            "lowercase": True,
            "uppercase": False,
            "digits": False,
            "special": False,
        }

        result = generate_recommendations(20, character_analysis, self.patterns)

        self.assertTrue(any("character types" in item for item in result))

    def test_recommendations_for_healthy_input(self):
        result = generate_recommendations(20, self.character_analysis, self.patterns)

        self.assertEqual(len(result), 1)
        self.assertIn("password manager", result[0])

    def test_returns_a_list(self):
        result = generate_recommendations(20, self.character_analysis, self.patterns)

        self.assertIsInstance(result, list)


if __name__ == "__main__":
    unittest.main()
