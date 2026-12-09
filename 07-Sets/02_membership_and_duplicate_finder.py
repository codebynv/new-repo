"""Fast membership lookups, duplicate extraction, subset checks, and pangrams.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    find_duplicates([1, 2, 3, 2, 4, 1, 5]) -> [1, 2]
    is_pangram("The quick brown fox jumps over the lazy dog") -> True
"""

import string
from typing import Hashable, TypeVar

H = TypeVar("H", bound=Hashable)


def find_duplicates(items: list[H]) -> list[H]:
    """Return elements that appear more than once, in order of first repeat."""
    seen: set[H] = set()
    added: set[H] = set()
    duplicates: list[H] = []

    for item in items:
        if item in seen:
            if item not in added:
                duplicates.append(item)
                added.add(item)
        else:
            seen.add(item)
    return duplicates


def is_pangram(sentence: str) -> bool:
    """Return True if `sentence` contains every ASCII letter a-z at least once."""
    if not isinstance(sentence, str):
        raise TypeError("sentence must be a string")
    alphabet = set(string.ascii_lowercase)
    letters_present = {ch for ch in sentence.lower() if "a" <= ch <= "z"}
    return alphabet.issubset(letters_present)


def classify_relationship(a: set[H], b: set[H]) -> str:
    """Describe the set-theoretic relationship between sets `a` and `b`."""
    if a == b:
        return "equal"
    if a.issubset(b):
        return "proper_subset"
    if a.issuperset(b):
        return "proper_superset"
    if a.isdisjoint(b):
        return "disjoint"
    return "overlapping"


def main() -> None:
    """Demonstrate duplicate detection, pangrams, and set relationships."""
    dups = find_duplicates([1, 2, 3, 2, 4, 1, 5, 2])
    assert dups == [2, 1]

    pangram_ok = is_pangram("The quick brown fox jumps over the lazy dog")
    pangram_no = is_pangram("Python sets are fast")
    assert pangram_ok is True
    assert pangram_no is False

    assert classify_relationship({1, 2}, {1, 2, 3}) == "proper_subset"
    assert classify_relationship({1, 2}, {3, 4}) == "disjoint"
    assert classify_relationship({1, 2}, {2, 3}) == "overlapping"

    print("Duplicates found:", dups)
    print("Is pangram:", pangram_ok)
    print("Relationship {1,2} vs {3,4}:", classify_relationship({1, 2}, {3, 4}))


if __name__ == "__main__":
    main()
