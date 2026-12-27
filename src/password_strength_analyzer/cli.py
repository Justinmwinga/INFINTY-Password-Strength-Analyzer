"""Privacy-first command-line interface for password analysis."""

import getpass
import sys
import warnings

from password_strength_analyzer.analyzer import analyze_password


def main() -> int:
    """Prompt privately, display the assessment, and return an exit status."""
    try:
        # getpass can otherwise fall back to input that echoes on the terminal.
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("Enter password: ")
    except getpass.GetPassWarning:
        print("A secure terminal is required for password input.", file=sys.stderr)
        return 1
    except EOFError:
        print("Input cancelled.", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nInput cancelled.", file=sys.stderr)
        return 130

    if not password:
        print("Password cannot be empty.", file=sys.stderr)
        return 1

    result = analyze_password(password)
    print(f"Score: {result['final_score']}/100")
    print(f"Classification: {result['classification']}")
    print("Patterns:")
    for name, detected in result["patterns"].items():
        label = name.replace("_", " ").capitalize()
        print(f"  {label}: {'Detected' if detected else 'Not detected'}")
    print("Recommendations:")
    for recommendation in result["recommendations"]:
        print(f"  - {recommendation}")
    print("This score is an estimate and does not guarantee security.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
