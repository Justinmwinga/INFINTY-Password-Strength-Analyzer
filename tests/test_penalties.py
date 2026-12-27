"""Tests for password pattern penalty calculation."""

import unittest

from password_strength_analyzer.penalties import (
    calculate_pattern_penalty,
)


class TestPatternPenalties(unittest.TestCase):
    """Test password pattern penalty calculations."""

    def test_no_patterns_detected(self):
        patterns = {
            "common_password": False,
            "repeated_characters": False,
            "sequential_characters": False,
            "keyboard_sequence": False,
        }

        self.assertEqual(calculate_pattern_penalty(patterns), 0)

    def test_common_password_penalty(self):
        patterns = {"common_password": True}

        self.assertEqual(calculate_pattern_penalty(patterns), 30)

    def test_repeated_characters_penalty(self):
        patterns = {"repeated_characters": True}

        self.assertEqual(calculate_pattern_penalty(patterns), 10)

    def test_sequential_characters_penalty(self):
        patterns = {"sequential_characters": True}

        self.assertEqual(calculate_pattern_penalty(patterns), 10)

    def test_keyboard_sequence_penalty(self):
        patterns = {"keyboard_sequence": True}

        self.assertEqual(calculate_pattern_penalty(patterns), 10)

    def test_combined_penalties(self):
        patterns = {
            "common_password": False,
            "repeated_characters": True,
            "sequential_characters": True,
            "keyboard_sequence": False,
        }

        self.assertEqual(calculate_pattern_penalty(patterns), 20)

    def test_penalty_cap(self):
        patterns = {
            "common_password": True,
            "repeated_characters": True,
            "sequential_characters": True,
            "keyboard_sequence": True,
        }

        self.assertEqual(calculate_pattern_penalty(patterns), 30)


if __name__ == "__main__":
    unittest.main()
