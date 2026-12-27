"""Final password score calculation."""

MINIMUM_SCORE = 0
MAXIMUM_SCORE = 100


def calculate_final_score(
    length_score: int,
    diversity_score: int,
    pattern_penalty: int,
) -> int:
    """Calculate the final password score.

    Args:
        length_score: Score from password length analysis.
        diversity_score: Score from character diversity analysis.
        pattern_penalty: Penalty from pattern detection.

    Returns:
        A final score between 0 and 100.
    """
    raw_score = length_score + diversity_score - pattern_penalty

    return max(MINIMUM_SCORE, min(raw_score, MAXIMUM_SCORE))
