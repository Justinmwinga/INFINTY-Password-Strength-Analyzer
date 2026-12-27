"""Integration tests for the central password analyzer."""

import unittest

from password_strength_analyzer.analyzer import analyze_password


class TestPasswordAnalyzer(unittest.TestCase):
    """Test the complete password analysis pipeline."""

    def test_returns_all_expected_fields(self):
        result = analyze_password("Mango!River#Cloud")

        expected_fields = {
            "length_score",
            "character_analysis",
            "diversity_score",
            "patterns",
            "pattern_penalty",
            "final_score",
            "classification",
            "recommendations",
        }

        self.assertEqual(set(result.keys()), expected_fields)

    def test_final_score_is_within_valid_range(self):
        result = analyze_password("Mango!River#Cloud")

        self.assertGreaterEqual(result["final_score"], 0)
        self.assertLessEqual(result["final_score"], 100)

    def test_common_password_is_detected(self):
        result = analyze_password("123456")

        self.assertTrue(result["patterns"]["common_password"])

    def test_password_is_not_returned_in_results(self):
        password = "Mango!River#Cloud"
        result = analyze_password(password)

        self.assertNotIn("password", result)
        self.assertNotIn(password, str(result))

    def test_recommendations_are_returned(self):
        result = analyze_password("abc")

        self.assertIsInstance(result["recommendations"], list)
        self.assertGreater(len(result["recommendations"]), 0)

    def test_empty_password(self):
        result = analyze_password("")

        self.assertEqual(result["length_score"], 0)
        self.assertEqual(result["final_score"], 0)
        self.assertEqual(result["classification"], "Very Weak")


if __name__ == "__main__":
    unittest.main()
