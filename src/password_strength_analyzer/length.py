"""Password length analyzer."""


def calculate_length_score(password: str) -> int:
    """Calculate the password length score.
    Args:
        password: The original password string.

    Returns:
        A score between 0 and 80
    """
    length = len(password)

    if length < 8:
        return 0
    if length < 12:
        return 20
    if length < 16:
        return 40
    if length < 20:
        return 60

    return 80
