# INFINTY Password Strength Analyzer

A Python-based cybersecurity project that evaluates password strength using security-focused criteria and provides actionable feedback to help users create stronger passwords.

## 1. Project Overview

The INFINTY Password Strength Analyzer is a command-line application designed to assess password quality through a combination of password characteristics and security heuristics.

The application will evaluate passwords and explain weaknesses rather than simply returning a strength score.

## 2. Project Objectives

- Understand password security principles.
- Implement password analysis using Python.
- Evaluate password length and character diversity.
- Identify common password weaknesses.
- Provide actionable recommendations.
- Apply secure coding and software testing practices.

## 3. Planned Features

- Password length analysis.
- Uppercase and lowercase character detection.
- Numeric character detection.
- Special character detection.
- Common password pattern detection.
- Password strength classification.
- Security recommendations.
- Command-line interface.
- Automated unit tests.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14+ | Application development |
| Python Standard Library | Core implementation |
| Ruff | Linting and formatting |
| Git | Version control |
| PyCharm | Development environment |

## 5. Project Structure

```text
01_Password_Strength_Analyzer/
├── docs/
├── reports/
├── src/
│   └── password_strength_analyzer/
│       └── __init__.py
├── tests/
│   └── __init__.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## 6. Security and Privacy

- Passwords must not be stored in files or databases.
- Passwords must not be transmitted over a network.
- Passwords must not appear in application logs.
- Password input should be handled carefully.
- Analysis results should be treated as estimates, not guarantees of security.

## Command-line usage

From the repository root, run the CLI in a terminal with Python 3.14 or newer.

```sh
PYTHONPATH=src python -m password_strength_analyzer.cli
```

Enter the password at the hidden prompt. The CLI displays the score,
classification, detected patterns, and recommendations. It requires a terminal
that supports hidden input and refuses the fallback that could echo input.
Passwords are analyzed locally and are not written to logs or files by the CLI.
An empty entry or end of input exits with status 1. Ctrl+C exits with status 130.
Successful analysis exits with status 0.

## 7. Development Roadmap

1. Establish project configuration.
2. Design the application architecture.
3. Implement password analysis logic.
4. Implement strength classification.
5. Develop security recommendations.
6. Build the command-line interface.
7. Implement automated tests.
8. Perform quality and security reviews.
9. Complete technical documentation.

## 8. Project Status

**Current stage:** Initial project setup.

**Version:** 0.1.0

**Project classification:** Beginner cybersecurity project.

---

Part of the INFINTY Security Projects collection.
