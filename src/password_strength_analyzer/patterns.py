"""Detection of predictable password patterns."""

import re

COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
}

KEYBOARD_SEQUENCES = {
    "qwer",
    "rewq",
    "asdf",
    "fdsa",
    "zxcv",
    "vcxz",
}


def has_common_password(password: str) -> bool:
    """Check whether the password matches a known common password."""
    return password.casefold() in COMMON_PASSWORDS


def has_repeated_characters(password: str) -> bool:
    """Detect three or more consecutive identical characters."""
    return re.search(r"(.)\1{2,}", password) is not None


def has_keyboard_sequence(password: str) -> bool:
    """Detect known keyboard sequences, ignoring letter case."""
    normalized = password.casefold()

    return any(sequence in normalized for sequence in KEYBOARD_SEQUENCES)


def analyze_patterns(password: str) -> dict[str, bool]:
    """Analyze a password for four predictable pattern categories."""
    return {
        "common_password": has_common_password(password),
        "repeated_characters": has_repeated_characters(password),
        "sequential_characters": has_sequential_characters(password),
        "keyboard_sequence": has_keyboard_sequence(password),
    }


def has_sequential_characters(password: str) -> bool:
    """Detect four or more consecutive ascending or descending letters or digits."""
    normalized = password.casefold()
    run_length = 1
    direction = 0

    for previous, current in zip(normalized, normalized[1:], strict=False):
        if not previous.isalnum() or not current.isalnum():
            run_length = 1
            direction = 0
            continue

        difference = ord(current) - ord(previous)

        if difference in (1, -1):
            if difference == direction:
                run_length += 1
            else:
                direction = difference
                run_length = 2

            if run_length >= 4:
                return True
        else:
            run_length = 1
            direction = 0

    return False
