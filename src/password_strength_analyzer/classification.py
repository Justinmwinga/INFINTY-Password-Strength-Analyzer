"""Password strength classification."""


def classify_password_strength(score: int) -> str:
    """Classify a password based on its final score.

    Args:
        score: Final password score between 0 and 100.

    Returns:
        A password strength category.
    """
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")

    if score < 20:
        return "Very Weak"
    if score < 40:
        return "Weak"
    if score < 60:
        return "Fair"
    if score < 80:
        return "Strong"

    return "Very Strong"
