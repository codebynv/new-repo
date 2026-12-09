"""Word frequency counting, dictionary inversion, and record grouping.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    word_frequencies("Python is great and Python is fast")
        -> {'python': 2, 'is': 2, 'great': 1, 'and': 1, 'fast': 1}
    invert_mapping({'a': 1, 'b': 2, 'c': 1}) -> {1: ['a', 'c'], 2: ['b']}
"""

from collections import defaultdict
import re
from typing import Hashable, TypeVar

K = TypeVar("K", bound=Hashable)
V = TypeVar("V", bound=Hashable)


def word_frequencies(text: str) -> dict[str, int]:
    """Count normalized alphanumeric word frequencies in text."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    counts: dict[str, int] = {}
    for word in re.findall(r"[a-z0-9]+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


def invert_mapping(mapping: dict[K, V]) -> dict[V, list[K]]:
    """Invert a mapping so each value maps to a list of original keys."""
    inverted: dict[V, list[K]] = defaultdict(list)
    for key, value in mapping.items():
        inverted[value].append(key)
    return dict(inverted)


def group_by_key(
    records: list[dict[str, str]],
    key_field: str,
) -> dict[str, list[dict[str, str]]]:
    """Group a list of dictionaries by a required string field."""
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for record in records:
        if key_field not in record:
            raise KeyError(f"Missing grouping key '{key_field}' in {record}")
        grouped[record[key_field]].append(record)
    return dict(grouped)


def main() -> None:
    """Demonstrate frequency maps, inversion, and grouping."""
    freqs = word_frequencies("Python is great, and Python is fast!")
    assert freqs == {"python": 2, "is": 2, "great": 1, "and": 1, "fast": 1}

    inverted = invert_mapping({"Alice": "A", "Bob": "B", "Charlie": "A"})
    assert inverted == {"A": ["Alice", "Charlie"], "B": ["Bob"]}

    employees = [
        {"name": "Nirav", "dept": "Eng"},
        {"name": "Asha", "dept": "Design"},
        {"name": "Rohan", "dept": "Eng"},
    ]
    by_dept = group_by_key(employees, "dept")
    assert len(by_dept["Eng"]) == 2
    assert len(by_dept["Design"]) == 1

    print("Word frequencies:", freqs)
    print("Inverted grades:", inverted)
    print("Grouped by dept:", by_dept)


if __name__ == "__main__":
    main()
