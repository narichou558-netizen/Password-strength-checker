# Password Strength Checker

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Privacy](https://img.shields.io/badge/Privacy-Offline-brightgreen)

A lightweight Python command-line tool that checks passwords against basic security rules without transmitting or storing credentials.

## Features

- Minimum password length of 15 characters by default.
- Detection of selected common passwords and repeated characters.
- Optional checks against usernames and email addresses.
- Hidden password input, Unicode support and actionable feedback.
- No third-party runtime dependencies or network requests.
- Automated unit tests and cross-platform GitHub Actions configuration.

## Installation

Requires Python 3.10 or newer. Open a terminal in the repository directory:

```bash
python -m pip install .
password-strength-checker
```

Alternatively, run directly without installation:

```bash
python -m password_strength_checker
```

## Example

```text
Password: [hidden input]
Your password must be at least 15 characters long
```

Optional account identifier checks:

```bash
python -m password_strength_checker --username example
```

## Python API

```python
from password_strength_checker import check_pass

issues = check_pass('example passphrase here')
print(issues)
```

An empty list means the password passed the implemented checks. It does not guarantee password strength.

## Project structure

```text
password-strength-checker/
├── .github/workflows/tests.yml
├── password_strength_checker/
│   ├── __init__.py
│   └── __main__.py
├── tests/test_policy.py
├── .gitignore
├── LICENSE
├── README.md
└── pyproject.toml
```

## Testing

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow is configured to test Python 3.10–3.14 on Linux, Windows and macOS.

## Security limitations

This educational tool implements basic local policy checks, not a comprehensive strength estimator. Its common-password list is illustrative; it does not check breached passwords or password reuse. Use unique randomly generated passwords or passphrases, a password manager and MFA. Do not enter passwords in command-line arguments or share them in issues.

## License and attribution

MIT License. Adapted from [evilpass](https://git.sr.ht/~sircmpwn/evilpass), originally copyrighted by Drew DeVault (2017). The original license is retained. This offline adaptation removes external authentication attempts and adds local validation, packaging, tests and documentation.
