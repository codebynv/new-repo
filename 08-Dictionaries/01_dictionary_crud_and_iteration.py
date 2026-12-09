"""Dictionary CRUD operations, safe lookups, and iteration patterns.

Level: Beginner
Author: Nirav Vala

Sample Output:
    Gradebook: {'Asha': 92, 'Nirav': 95, 'Rohan': 88}
    Lookup 'Maya' safely -> None
    Top scorer: Nirav (95)
"""

from typing import Optional


def safe_lookup(
    mapping: dict[str, int],
    key: str,
    default: Optional[int] = None,
) -> Optional[int]:
    """Retrieve a value from a dictionary without raising KeyError."""
    return mapping.get(key, default)


def upsert_score(gradebook: dict[str, int], student: str, score: int) -> None:
    """Insert or update a student's score after validating bounds."""
    cleaned_name = student.strip()
    if not cleaned_name:
        raise ValueError("student name cannot be empty")
    if isinstance(score, bool) or not isinstance(score, int):
        raise TypeError("score must be an integer")
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    gradebook[cleaned_name] = score


def top_scorer(gradebook: dict[str, int]) -> Optional[tuple[str, int]]:
    """Return the (student, score) pair with the highest score, or None if empty."""
    if not gradebook:
        return None
    return max(gradebook.items(), key=lambda item: item[1])


def main() -> None:
    """Demonstrate dictionary creation, updates, safe deletion, and iteration."""
    gradebook: dict[str, int] = {"Asha": 92, "Rohan": 88}
    upsert_score(gradebook, "Nirav", 95)
    gradebook.setdefault("Kiran", 81)

    assert safe_lookup(gradebook, "Nirav") == 95
    assert safe_lookup(gradebook, "Maya") is None
    assert top_scorer(gradebook) == ("Nirav", 95)

    removed = gradebook.pop("Kiran", None)
    assert removed == 81
    assert gradebook.pop("Unknown", None) is None

    print("Gradebook:", dict(sorted(gradebook.items())))
    print("Lookup 'Maya' safely ->", safe_lookup(gradebook, "Maya"))
    print("Top scorer:", top_scorer(gradebook))


if __name__ == "__main__":
    main()
