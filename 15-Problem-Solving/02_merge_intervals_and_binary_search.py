"""Interval merging and lower/upper bound binary search algorithms.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    merge_intervals([(1, 3), (2, 6), (8, 10)]) -> [(1, 6), (8, 10)]
    find_value_range([1, 2, 2, 2, 5], 2) -> (1, 3)
"""

Interval = tuple[int, int]


def merge_intervals(intervals: list[Interval]) -> list[Interval]:
    """Merge all overlapping [start, end] integer intervals."""
    if not intervals:
        return []
    for start, end in intervals:
        if start > end:
            raise ValueError(f"Invalid interval ({start}, {end}): start > end")

    ordered = sorted(intervals, key=lambda iv: (iv[0], iv[1]))
    merged: list[Interval] = [ordered[0]]

    for start, end in ordered[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))
    return merged


def find_value_range(sorted_nums: list[int], target: int) -> tuple[int, int]:
    """Return (first_index, last_index) of `target` in sorted_nums, or (-1, -1)."""
    def _bound(find_first: bool) -> int:
        left, right = 0, len(sorted_nums) - 1
        ans = -1
        while left <= right:
            mid = (left + right) // 2
            if sorted_nums[mid] == target:
                ans = mid
                if find_first:
                    right = mid - 1
                else:
                    left = mid + 1
            elif sorted_nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return ans

    first = _bound(find_first=True)
    if first == -1:
        return -1, -1
    return first, _bound(find_first=False)


def main() -> None:
    """Demonstrate interval merging and binary search range queries."""
    merged = merge_intervals([(8, 10), (1, 3), (2, 6), (15, 18)])
    assert merged == [(1, 6), (8, 10), (15, 18)]
    assert merge_intervals([]) == []

    rng = find_value_range([1, 2, 2, 2, 5, 7], 2)
    missing = find_value_range([1, 2, 5], 4)
    assert rng == (1, 3)
    assert missing == (-1, -1)

    print("Merged intervals:", merged)
    print("Range of 2 in [1, 2, 2, 2, 5, 7]:", rng)


if __name__ == "__main__":
    main()
