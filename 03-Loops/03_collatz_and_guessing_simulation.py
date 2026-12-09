"""Collatz conjecture analyzer and binary-search guessing simulation.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    collatz_sequence(6) -> [6, 3, 10, 5, 16, 8, 4, 2, 1]
    simulate_binary_guess(73, 1, 100) -> (73, 6)
"""


def collatz_sequence(start: int) -> list[int]:
    """Generate the Collatz (3n + 1) sequence starting from a positive int."""
    if isinstance(start, bool) or not isinstance(start, int) or start < 1:
        raise ValueError("start must be a positive integer (>= 1)")

    sequence = [start]
    current = start
    while current != 1:
        if current % 2 == 0:
            current //= 2
        else:
            current = 3 * current + 1
        sequence.append(current)
    return sequence


def longest_collatz_in_range(start: int, end: int) -> tuple[int, int]:
    """Find the integer in [start, end] with the longest Collatz chain."""
    if start < 1 or end < start:
        raise ValueError("Require 1 <= start <= end")

    best_num = start
    best_len = 0
    for num in range(start, end + 1):
        length = len(collatz_sequence(num))
        if length > best_len:
            best_len = length
            best_num = num
    return best_num, best_len


def simulate_binary_guess(target: int, low: int, high: int) -> tuple[int, int]:
    """Simulate guessing `target` in [low, high] using binary search.

    Returns:
        Tuple of (found_target, attempts_taken).
    """
    if low > high:
        raise ValueError("low must be <= high")
    if not low <= target <= high:
        raise ValueError("target must lie within [low, high]")

    attempts = 0
    left, right = low, high
    while left <= right:
        attempts += 1
        mid = (left + right) // 2
        if mid == target:
            return mid, attempts
        if mid < target:
            left = mid + 1
        else:
            right = mid - 1

    raise RuntimeError("Target not found within bounds")


def main() -> None:
    """Demonstrate Collatz analysis and bounded guessing simulation."""
    seq_6 = collatz_sequence(6)
    assert seq_6 == [6, 3, 10, 5, 16, 8, 4, 2, 1]

    best_num, best_len = longest_collatz_in_range(1, 50)
    assert best_num == 27
    assert best_len == 112

    found, tries = simulate_binary_guess(73, 1, 100)
    assert found == 73 and tries <= 7

    print("Collatz(6):", seq_6)
    print(f"Longest Collatz in [1, 50]: n={best_num} (length={best_len})")
    print(f"Binary guess found {found} in {tries} attempts")


if __name__ == "__main__":
    main()
