"""Tests for password pattern detection."""

import unittest

from password_strength_analyzer.patterns import (
    analyze_patterns,
    has_common_password,
    has_keyboard_sequence,
    has_repeated_characters,
    has_sequential_characters,
)


class TestPasswordPatterns(unittest.TestCase):
    """Test predictable password pattern detection."""

    def test_common_password(self):
        self.assertTrue(has_common_password("password"))
        self.assertTrue(has_common_password("PASSWORD"))
        self.assertFalse(has_common_password("myuniquephrase"))

    def test_repeated_characters(self):
        self.assertTrue(has_repeated_characters("aaaPassword"))
        self.assertTrue(has_repeated_characters("111abc"))
        self.assertFalse(has_repeated_characters("aabbcc"))

    def test_sequential_characters(self):
        self.assertTrue(has_sequential_characters("abcdXYZ"))
        self.assertTrue(has_sequential_characters("123456"))
        self.assertTrue(has_sequential_characters("4321"))
        self.assertFalse(has_sequential_characters("a1b2c3"))
        self.assertFalse(has_sequential_characters("abc"))

    def test_keyboard_sequences(self):
        self.assertTrue(has_keyboard_sequence("qwerty123"))
        self.assertTrue(has_keyboard_sequence("ASDFpassword"))
        self.assertFalse(has_keyboard_sequence("mysecurephrase"))

    def test_analyze_patterns(self):
        result = analyze_patterns("123456")

        self.assertTrue(result["common_password"])
        self.assertTrue(result["sequential_characters"])
        self.assertFalse(result["repeated_characters"])

    def test_password_without_detected_patterns(self):
        result = analyze_patterns("Mango!River#Cloud")

        self.assertEqual(
            result,
            {
                "common_password": False,
                "repeated_characters": False,
                "sequential_characters": False,
                "keyboard_sequence": False,
            },
        )


if __name__ == "__main__":
    unittest.main()
