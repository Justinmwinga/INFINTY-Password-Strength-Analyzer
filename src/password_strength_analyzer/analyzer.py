"""Central password analysis orchestration."""

from password_strength_analyzer.character_analysis import (
    analyze_characters,
    calculate_diversity_score,
)
from password_strength_analyzer.classification import (
    classify_password_strength,
)
from password_strength_analyzer.length import calculate_length_score
from password_strength_analyzer.patterns import analyze_patterns
from password_strength_analyzer.penalties import calculate_pattern_penalty
from password_strength_analyzer.recommendations import generate_recommendations
from password_strength_analyzer.scoring import calculate_final_score


def analyze_password(password: str) -> dict:
    """Analyze a password and return a structured security assessment.

    Args:
        password: The password to analyze.

    Returns:
        A dictionary containing scores, detected patterns,
        classification, and recommendations.
    """
    length_score = calculate_length_score(password)

    character_analysis = analyze_characters(password)
    diversity_score = calculate_diversity_score(character_analysis)

    patterns = analyze_patterns(password)
    pattern_penalty = calculate_pattern_penalty(patterns)

    final_score = calculate_final_score(
        length_score,
        diversity_score,
        pattern_penalty,
    )

    classification = classify_password_strength(final_score)

    recommendations = generate_recommendations(
        len(password),
        character_analysis,
        patterns,
    )

    return {
        "length_score": length_score,
        "character_analysis": character_analysis,
        "diversity_score": diversity_score,
        "patterns": patterns,
        "pattern_penalty": pattern_penalty,
        "final_score": final_score,
        "classification": classification,
        "recommendations": recommendations,
    }
