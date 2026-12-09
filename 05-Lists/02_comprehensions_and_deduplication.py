"""List comprehensions, order-preserving deduplication, chunking, and rotation.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    deduplicate_preserve_order([3, 1, 3, 2, 1]) -> [3, 1, 2]
    chunk_list([1, 2, 3, 4, 5], 2) -> [[1, 2], [3, 4], [5]]
    rotate_right([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]
"""

from typing import Hashable, TypeVar

H = TypeVar("H", bound=Hashable)
T = TypeVar("T")


def deduplicate_preserve_order(items: list[H]) -> list[H]:
    """Remove duplicate hashable items while preserving original order."""
    seen: set[H] = set()
    result: list[H] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def chunk_list(items: list[T], size: int) -> list[list[T]]:
    """Split a list into consecutive sublists of at most `size` elements."""
    if isinstance(size, bool) or not isinstance(size, int) or size < 1:
        raise ValueError("size must be an integer >= 1")
    return [items[i : i + size] for i in range(0, len(items), size)]


def rotate_right(items: list[T], steps: int) -> list[T]:
    """Return a new list rotated right by `steps` positions."""
    if not items:
        return []
    shift = steps % len(items)
    if shift == 0:
        return items.copy()
    return items[-shift:] + items[:-shift]


def flatten_one_level(nested: list[list[T]]) -> list[T]:
    """Flatten a 2D list using a nested list comprehension."""
    return [element for row in nested for element in row]


def main() -> None:
    """Demonstrate list transformations and edge cases."""
    deduped = deduplicate_preserve_order([3, 1, 3, 2, 1, 4])
    assert deduped == [3, 1, 2, 4]

    chunks = chunk_list([1, 2, 3, 4, 5], 2)
    assert chunks == [[1, 2], [3, 4], [5]]

    rotated = rotate_right([1, 2, 3, 4, 5], 2)
    assert rotated == [4, 5, 1, 2, 3]
    assert rotate_right([], 5) == []

    flat = flatten_one_level([[1, 2], [], [3, 4, 5]])
    assert flat == [1, 2, 3, 4, 5]

    print("Deduplicated:", deduped)
    print("Chunked (size 2):", chunks)
    print("Rotated right (+2):", rotated)
    print("Flattened:", flat)


if __name__ == "__main__":
    main()
