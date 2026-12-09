"""Recursive binary search, palindrome verification, and deep list flattening.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    recursive_binary_search([2, 5, 8, 12, 16], 12) -> 3
    deep_flatten([1, [2, [3, 4], 5]]) -> [1, 2, 3, 4, 5]
"""

from typing import Any


def recursive_binary_search(
    sorted_items: list[int],
    target: int,
    low: int = 0,
    high: int | None = None,
) -> int:
    """Return index of `target` in `sorted_items`, or -1 if absent."""
    if high is None:
        high = len(sorted_items) - 1
    if low > high:
        return -1

    mid = (low + high) // 2
    if sorted_items[mid] == target:
        return mid
    if sorted_items[mid] < target:
        return recursive_binary_search(sorted_items, target, mid + 1, high)
    return recursive_binary_search(sorted_items, target, low, mid - 1)


def is_palindrome_recursive(text: str) -> bool:
    """Check palindrome recursively after stripping non-alphanumerics."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())

    def _check(left: int, right: int) -> bool:
        if left >= right:
            return True
        if cleaned[left] != cleaned[right]:
            return False
        return _check(left + 1, right - 1)

    return _check(0, len(cleaned) - 1)


def deep_flatten(nested: list[Any]) -> list[Any]:
    """Recursively flatten arbitrarily nested lists into a single list."""
    flat: list[Any] = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(deep_flatten(item))
        else:
            flat.append(item)
    return flat


def main() -> None:
    """Demonstrate recursive search, palindrome check, and deep flattening."""
    nums = [2, 5, 8, 12, 16, 23]
    assert recursive_binary_search(nums, 12) == 3
    assert recursive_binary_search(nums, 99) == -1
    assert recursive_binary_search([], 5) == -1

    assert is_palindrome_recursive("RaceCar") is True
    assert is_palindrome_recursive("Python") is False

    nested = [1, [2, [3, 4], []], 5, [[6]]]
    assert deep_flatten(nested) == [1, 2, 3, 4, 5, 6]

    print("Binary search for 12:", recursive_binary_search(nums, 12))
    print("Recursive palindrome ('RaceCar'):", is_palindrome_recursive("RaceCar"))
    print("Deep flattened:", deep_flatten(nested))


if __name__ == "__main__":
    main()
