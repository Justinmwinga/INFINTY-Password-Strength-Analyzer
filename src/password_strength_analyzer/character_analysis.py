"""Password character diversity analysis."""


def analyze_characters(password: str) -> dict[str, bool]:
    """Identify the character categories present in a password.

    Args:
        password: The original password string.

    Returns:
        A dictionary indicating whether each character category exists.
    """
    return {
        "lowercase": any(char.islower() for char in password),
        "uppercase": any(char.isupper() for char in password),
        "digits": any(char.isdigit() for char in password),
        "special": any(not char.isalnum() for char in password),
    }


def calculate_diversity_score(analysis: dict[str, bool]) -> int:
    """Calculate the character diversity score.

    Each detected category contributes 5 points.

    Args:
        analysis: Character category results.

    Returns:
        A score between 0 and 20.
    """
    return sum(5 for present in analysis.values() if present)
