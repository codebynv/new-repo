"""Basic list operations, safe element access, and descriptive statistics.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    compute_stats([10, 20, 30, 40])
        -> {'min': 10.0, 'max': 40.0, 'sum': 100.0, 'mean': 25.0, 'median': 25.0}
    safe_get([1, 2, 3], 5, default=-1) -> -1
"""

import math
from typing import Optional, Sequence, TypeVar

T = TypeVar("T")


def safe_get(
    items: Sequence[T],
    index: int,
    default: Optional[T] = None,
) -> Optional[T]:
    """Return items[index] if in bounds (including negative indices), else default."""
    if -len(items) <= index < len(items):
        return items[index]
    return default


def compute_stats(numbers: list[float]) -> dict[str, float]:
    """Compute min, max, sum, mean, and median for a non-empty numeric list."""
    if not numbers:
        raise ValueError("numbers list cannot be empty")
    for val in numbers:
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise TypeError("all elements must be numeric")
        if not math.isfinite(val):
            raise ValueError(f"all elements must be finite: {val}")

    ordered = sorted(numbers)
    n = len(ordered)
    mid = n // 2
    median = (
        float(ordered[mid])
        if n % 2 == 1
        else (ordered[mid - 1] + ordered[mid]) / 2.0
    )

    total = float(sum(ordered))
    return {
        "min": float(ordered[0]),
        "max": float(ordered[-1]),
        "sum": total,
        "mean": total / n,
        "median": median,
    }


def main() -> None:
    """Demonstrate list slicing, safe indexing, and statistics."""
    sample = [40, 10, 30, 20]
    stats = compute_stats(sample)
    assert stats == {
        "min": 10.0,
        "max": 40.0,
        "sum": 100.0,
        "mean": 25.0,
        "median": 25.0,
    }

    odd_stats = compute_stats([5, 1, 9])
    assert odd_stats["median"] == 5.0

    assert safe_get(sample, 1) == 10
    assert safe_get(sample, -1) == 20
    assert safe_get(sample, 99, default=-1) == -1

    print("Sample stats:", stats)
    print("Odd count median:", odd_stats["median"])
    print("Safe get index 99:", safe_get(sample, 99, default=-1))


if __name__ == "__main__":
    main()
