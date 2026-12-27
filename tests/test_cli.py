"""Tests for the password analyzer command-line interface."""

import os
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from importlib import import_module
from io import StringIO
from unittest.mock import patch


class TestCliTerminal(unittest.TestCase):
    def test_refuses_unsafe_input_without_a_terminal(self):
        if os.name != "posix":
            self.skipTest("Detached terminal test requires POSIX")

        result = subprocess.run(
            [sys.executable, "-m", "password_strength_analyzer.cli"],
            input="private-test-value\n",
            capture_output=True,
            text=True,
            start_new_session=True,
            timeout=5,
        )

        self.assertEqual(result.returncode, 1)
        self.assertIn("secure terminal", result.stderr.lower())
        self.assertNotIn("private-test-value", result.stdout + result.stderr)


class TestCli(unittest.TestCase):
    def setUp(self):
        self.cli = import_module("password_strength_analyzer.cli")

    def run_cli(self, **input_options):
        stdout, stderr = StringIO(), StringIO()
        with (
            patch.object(self.cli.getpass, "getpass", **input_options),
            redirect_stdout(stdout),
            redirect_stderr(stderr),
        ):
            status = self.cli.main()
        return status, stdout.getvalue(), stderr.getvalue()

    def test_displays_analysis_without_exposing_password(self):
        password = "  Unique!TestPhrase9  "
        status, stdout, stderr = self.run_cli(return_value=password)

        self.assertEqual(status, 0)
        self.assertEqual(stderr, "")
        self.assertIn("Score:", stdout)
        self.assertIn("Classification:", stdout)
        self.assertIn("Patterns:", stdout)
        self.assertIn("Recommendations:", stdout)
        self.assertIn("common password", stdout.lower())
        self.assertIn("password manager", stdout)
        self.assertNotIn(password, stdout + stderr)

    def test_preserves_input_exactly_for_analysis(self):
        password = "  Unique!TestPhrase9  "
        with patch.object(
            self.cli, "analyze_password", wraps=self.cli.analyze_password
        ) as analyze:
            status, _, _ = self.run_cli(return_value=password)
        self.assertEqual(status, 0)
        analyze.assert_called_once_with(password)

    def test_reports_real_analysis_and_pattern_flags(self):
        status, stdout, _ = self.run_cli(return_value="123456")

        self.assertEqual(status, 0)
        self.assertIn("Score: 0/100", stdout)
        self.assertIn("Classification: Very Weak", stdout)
        self.assertIn("Common password: Detected", stdout)
        self.assertIn("Sequential characters: Detected", stdout)
        self.assertIn("Keyboard sequence: Not detected", stdout)
        self.assertIn("does not guarantee security", stdout)
        self.assertNotIn("123456", stdout)

    def test_empty_input_is_rejected_without_analysis(self):
        with patch.object(self.cli, "analyze_password") as analyze:
            status, stdout, stderr = self.run_cli(return_value="")
        self.assertEqual(status, 1)
        self.assertEqual(stdout, "")
        self.assertIn("empty", stderr.lower())
        analyze.assert_not_called()

    def test_eof_exits_gracefully(self):
        status, stdout, stderr = self.run_cli(side_effect=EOFError)
        self.assertEqual(status, 1)
        self.assertEqual(stdout, "")
        self.assertIn("cancel", stderr.lower())

    def test_interrupt_exits_gracefully(self):
        status, stdout, stderr = self.run_cli(side_effect=KeyboardInterrupt)
        self.assertEqual(status, 130)
        self.assertEqual(stdout, "")
        self.assertIn("cancel", stderr.lower())


if __name__ == "__main__":
    unittest.main()
