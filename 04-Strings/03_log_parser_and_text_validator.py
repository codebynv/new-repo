"""Password strength evaluator and structured regex log-line parser.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    evaluate_password("Str0ng!Pass#9") -> ("Strong", [])
    parse_log_line("[2026-12-09 09:15:00] ERROR auth: Invalid token")
        -> {'timestamp': '2026-12-09 09:15:00', 'level': 'ERROR', ...}
"""

import re
from typing import Optional

LOG_PATTERN = re.compile(
    r"^\[(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]\s+"
    r"(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)\s+"
    r"(?P<service>[a-zA-Z0-9_-]+):\s+(?P<message>.+)$"
)


def evaluate_password(password: str) -> tuple[str, list[str]]:
    """Score password strength and return unmet criteria suggestions."""
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    feedback: list[str] = []
    if len(password) < 8:
        feedback.append("Use at least 8 characters")
    if not any(ch.isupper() for ch in password):
        feedback.append("Include at least one uppercase letter")
    if not any(ch.islower() for ch in password):
        feedback.append("Include at least one lowercase letter")
    if not any(ch.isdigit() for ch in password):
        feedback.append("Include at least one digit")
    if not any(not ch.isalnum() for ch in password):
        feedback.append("Include at least one special character")

    passed = 5 - len(feedback)
    if passed == 5:
        strength = "Strong"
    elif passed >= 3:
        strength = "Moderate"
    else:
        strength = "Weak"

    return strength, feedback


def parse_log_line(line: str) -> Optional[dict[str, str]]:
    """Parse a structured application log line into a dictionary."""
    if not isinstance(line, str):
        raise TypeError("line must be a string")

    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    return match.groupdict()


def main() -> None:
    """Demonstrate password validation and log parsing."""
    strong_res = evaluate_password("Str0ng!Pass#9")
    weak_res = evaluate_password("abc")
    assert strong_res == ("Strong", [])
    assert weak_res[0] == "Weak"
    assert len(weak_res[1]) == 4

    sample_log = "[2026-12-09 09:15:00] ERROR auth-api: Invalid token"
    parsed = parse_log_line(sample_log)
    assert parsed == {
        "timestamp": "2026-12-09 09:15:00",
        "level": "ERROR",
        "service": "auth-api",
        "message": "Invalid token",
    }
    assert parse_log_line("malformed log entry") is None

    print("Strong password:", strong_res)
    print("Weak password:", weak_res)
    print("Parsed log:", parsed)


if __name__ == "__main__":
    main()
