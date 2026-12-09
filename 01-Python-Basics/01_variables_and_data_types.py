"""Variables, built-in data types, safe type conversion, and f-string formatting.

Level: Beginner
Author: Nirav Vala

Sample Output:
    Name: Nirav Vala (str) | Age: 25 (int) | GPA: 8.95 (float) | Active: True (bool)
    Safe int parse '42' -> 42
    Safe int parse 'abc' -> None (invalid integer literal)
"""

from typing import Optional


def safe_parse_int(raw_value: str) -> Optional[int]:
    """Convert a string to an integer, returning None on invalid input.

    Args:
        raw_value: String representation of an integer.

    Returns:
        Parsed integer if valid, otherwise None.
    """
    if not isinstance(raw_value, str):
        raise TypeError("raw_value must be a string")

    cleaned = raw_value.strip()
    if not cleaned:
        return None

    try:
        return int(cleaned)
    except ValueError:
        return None


def safe_parse_float(raw_value: str) -> Optional[float]:
    """Convert a string to a finite float, returning None if invalid.

    Args:
        raw_value: String representation of a floating-point number.

    Returns:
        Parsed float if finite and valid, otherwise None.
    """
    if not isinstance(raw_value, str):
        raise TypeError("raw_value must be a string")

    cleaned = raw_value.strip()
    if not cleaned:
        return None

    try:
        value = float(cleaned)
    except ValueError:
        return None

    if value != value or value in (float("inf"), float("-inf")):
        return None
    return value


def format_profile(name: str, age: int, gpa: float, is_active: bool) -> str:
    """Format learner profile attributes into a readable summary string."""
    if not name.strip():
        raise ValueError("name cannot be empty")
    if age < 0:
        raise ValueError("age cannot be negative")
    if not 0.0 <= gpa <= 10.0:
        raise ValueError("gpa must be between 0.0 and 10.0")

    return (
        f"Name: {name.strip()} ({type(name).__name__}) | "
        f"Age: {age} ({type(age).__name__}) | "
        f"GPA: {gpa:.2f} ({type(gpa).__name__}) | "
        f"Active: {is_active} ({type(is_active).__name__})"
    )


def demonstrate_types() -> None:
    """Run demonstrations and assertions for variables and type conversions."""
    learner_name = "Nirav Vala"
    learner_age = 25
    learner_gpa = 8.95
    is_active = True
    middle_name = None

    profile = format_profile(learner_name, learner_age, learner_gpa, is_active)
    print(profile)
    print(f"Middle name value: {middle_name!r} ({type(middle_name).__name__})")

    # Safe casting checks
    assert safe_parse_int("  42 ") == 42
    assert safe_parse_int("-17") == -17
    assert safe_parse_int("abc") is None
    assert safe_parse_int("") is None

    assert safe_parse_float("3.14") == 3.14
    assert safe_parse_float("nan") is None
    assert safe_parse_float("inf") is None

    print("Safe int parse '42' ->", safe_parse_int("42"))
    print("Safe int parse 'abc' ->", safe_parse_int("abc"))
    print("Safe float parse '3.14' ->", safe_parse_float("3.14"))


if __name__ == "__main__":
    demonstrate_types()
