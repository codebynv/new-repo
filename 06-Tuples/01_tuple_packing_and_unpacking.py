"""Tuple packing, extended unpacking, swapping, and multi-value returns.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    min_max_sum([4, 1, 9, 2]) -> (1, 9, 16)
    split_record((101, "Nirav", "Python", 95)) -> (101, ['Nirav', 'Python'], 95)
"""

from typing import Any


def min_max_sum(numbers: list[float]) -> tuple[float, float, float]:
    """Return (minimum, maximum, total) as an immutable tuple."""
    if not numbers:
        raise ValueError("numbers cannot be empty")
    return min(numbers), max(numbers), float(sum(numbers))


def split_record(record: tuple[Any, ...]) -> tuple[Any, list[Any], Any]:
    """Unpack first, middle elements, and last element using star syntax."""
    if len(record) < 2:
        raise ValueError("record must contain at least 2 elements")
    first, *middle, last = record
    return first, middle, last


def swap_pair(a: Any, b: Any) -> tuple[Any, Any]:
    """Swap two values cleanly using tuple packing and unpacking."""
    a, b = b, a
    return a, b


def main() -> None:
    """Demonstrate tuple immutability, singletons, and unpacking."""
    single_item = (42,)
    assert isinstance(single_item, tuple) and len(single_item) == 1

    low, high, total = min_max_sum([4, 1, 9, 2])
    assert (low, high, total) == (1, 9, 16.0)

    first, middle, last = split_record((101, "Nirav", "Python", 95))
    assert first == 101 and middle == ["Nirav", "Python"] and last == 95

    assert swap_pair("left", "right") == ("right", "left")

    print(f"min={low}, max={high}, sum={total}")
    print(f"Unpacked record: head={first}, middle={middle}, tail={last}")


if __name__ == "__main__":
    main()
