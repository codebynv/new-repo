"""High-utility standard library tools: collections and itertools.

Level: Intermediate
Author: Nirav Vala

Sample Output:
    Top 2 tags: [('python', 3), ('cli', 2)]
    Bounded history (maxlen=3): [3, 4, 5]
    Pairs of ['A', 'B', 'C']: [('A', 'B'), ('A', 'C'), ('B', 'C')]
"""

from collections import Counter, deque
from itertools import combinations, groupby


def top_k_items(items: list[str], k: int) -> list[tuple[str, int]]:
    """Return the `k` most frequent strings using collections.Counter."""
    if k < 0:
        raise ValueError("k cannot be negative")
    return Counter(items).most_common(k)


def sliding_history(events: list[int], capacity: int) -> list[int]:
    """Maintain a fixed-capacity rolling event buffer with deque."""
    if capacity < 1:
        raise ValueError("capacity must be >= 1")
    buffer: deque[int] = deque(maxlen=capacity)
    for event in events:
        buffer.append(event)
    return list(buffer)


def group_sorted_records(records: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Group (category, item) pairs by category using itertools.groupby."""
    ordered = sorted(records, key=lambda r: r[0])
    return {
        category: [item for _, item in group]
        for category, group in groupby(ordered, key=lambda r: r[0])
    }


def main() -> None:
    """Demonstrate Counter, deque, groupby, and combinations."""
    top2 = top_k_items(["python", "cli", "python", "oop", "cli", "python"], 2)
    assert top2 == [("python", 3), ("cli", 2)]

    recent = sliding_history([1, 2, 3, 4, 5], capacity=3)
    assert recent == [3, 4, 5]

    grouped = group_sorted_records(
        [("fruit", "apple"), ("veg", "carrot"), ("fruit", "mango")]
    )
    assert grouped == {"fruit": ["apple", "mango"], "veg": ["carrot"]}

    pairs = list(combinations(["A", "B", "C"], 2))
    assert pairs == [("A", "B"), ("A", "C"), ("B", "C")]

    print("Top 2 tags:", top2)
    print("Bounded deque:", recent)
    print("Grouped records:", grouped)
    print("Combinations:", pairs)


if __name__ == "__main__":
    main()
