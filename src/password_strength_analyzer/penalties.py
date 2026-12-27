"""Password pattern penalty calculation."""

PATTERN_PENALTIES = {
    "common_password": 30,
    "repeated_characters": 10,
    "sequential_characters": 10,
    "keyboard_sequence": 10,
}

MAXIMUM_PENALTY = 30


def calculate_pattern_penalty(patterns: dict[str, bool]) -> int:
    """Calculate the penalty for detected password patterns.

    Args:
        patterns: Dictionary containing detected password patterns.

    Returns:
        A penalty between 0 and 30.
    """
    total_penalty = sum(
        penalty
        for pattern, penalty in PATTERN_PENALTIES.items()
        if patterns.get(pattern, False)
    )

    return min(total_penalty, MAXIMUM_PENALTY)
