"""Security recommendations based on password analysis."""


def generate_recommendations(
    password_length: int,
    character_analysis: dict[str, bool],
    patterns: dict[str, bool],
) -> list[str]:
    """Generate recommendations based on detected password weaknesses.

    Args:
        password_length: Length of the analyzed password.
        character_analysis: Results from character diversity analysis.
        patterns: Results from password pattern detection.

    Returns:
        A list of security recommendations.
    """
    recommendations = []

    if password_length < 16:
        recommendations.append("Use a longer password, ideally at least 16 characters.")

    if patterns.get("common_password", False):
        recommendations.append("Avoid common passwords. Choose a unique password.")

    if patterns.get("repeated_characters", False):
        recommendations.append(
            "Avoid using three or more identical consecutive characters."
        )

    if patterns.get("sequential_characters", False):
        recommendations.append("Avoid predictable ascending or descending sequences.")

    if patterns.get("keyboard_sequence", False):
        recommendations.append("Avoid predictable keyboard sequences.")

    diversity_count = sum(1 for present in character_analysis.values() if present)

    if diversity_count < 3:
        recommendations.append(
            "Consider using a wider variety of character types, "
            "without relying on complexity alone."
        )

    recommendations.append(
        "Use a unique password for every account. "
        "Consider using a reputable password manager."
    )

    return recommendations
