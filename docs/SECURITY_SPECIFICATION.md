# INFINTY Password Strength Analyzer
## Security Specification — Version 1.0

### 1. Purpose

Develop a local Python application that evaluates password quality using length, character diversity, predictable patterns, and security-focused heuristics.

### 2. Functional Requirements

1. Accept password input through a command-line interface.
2. Evaluate password length.
3. Identify lowercase and uppercase letters.
4. Identify numeric and special characters.
5. Detect common password patterns.
6. Detect repeated and sequential characters.
7. Calculate a strength score between 0 and 100.
8. Classify password strength.
9. Generate actionable security recommendations.

### 3. Scoring Model

**Length score**

| Length | Points |
|---|---:|
| Below 8 | 0 |
| 8–11 | 15 |
| 12–15 | 30 |
| 16–19 | 40 |
| 20+ | 50 |

**Character diversity**

- Lowercase: 5 points.
- Uppercase: 5 points.
- Numbers: 5 points.
- Special characters: 5 points.

Maximum diversity score: 20.

**Pattern penalties**

- Common password: 30 points.
- Repeated character pattern: 10 points.
- Sequential characters: 10 points.
- Common keyboard sequence: 10 points.

Maximum cumulative penalty: 30 points.

**Final calculation**

Score = Length + Diversity - Penalties.

The result is constrained between 0 and 100.

### 4. Strength Classification

| Score | Classification |
|---|---|
| 0–19 | Very Weak |
| 20–39 | Weak |
| 40–59 | Fair |
| 60–79 | Strong |
| 80–100 | Very Strong |

### 5. Security Requirements

- Passwords must never be written to disk.
- Passwords must never be transmitted over a network.
- Passwords must never appear in application logs.
- Use Python's getpass module for terminal input.
- Preserve the original password exactly during analysis.
- Do not claim that a numerical score guarantees security.

### 6. Technical Constraints

- Python 3.14 or newer.
- Python Standard Library for Version 1.
- Ruff for code quality.
- Git for version control.
- Automated unit tests.

### 7. Known Limitations

This scoring model is a heuristic educational assessment. It does not calculate a verified password-cracking time, consult a comprehensive breached-password database, or guarantee resistance to modern attacks.

Future versions may incorporate more advanced password-strength estimation.

### 8. Version

Version: 1.0

Status: Initial implementation specification.