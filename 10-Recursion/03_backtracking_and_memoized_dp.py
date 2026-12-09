"""Backtracking (subsets), Tower of Hanoi, and memoized coin change.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    generate_subsets([1, 2]) -> [[], [1], [1, 2], [2]]
    min_coins_memo([1, 2, 5], 11) -> 3
"""

from functools import lru_cache


def generate_subsets(items: list[int]) -> list[list[int]]:
    """Generate the power set of `items` using depth-first backtracking."""
    subsets: list[list[int]] = []
    current: list[int] = []

    def backtrack(index: int) -> None:
        subsets.append(current.copy())
        for i in range(index, len(items)):
            current.append(items[i])
            backtrack(i + 1)
            current.pop()

    backtrack(0)
    return subsets


def tower_of_hanoi(
    disks: int,
    source: str = "A",
    auxiliary: str = "B",
    target: str = "C",
) -> list[tuple[str, str]]:
    """Return the ordered list of moves to solve Tower of Hanoi for `disks`."""
    if disks < 0:
        raise ValueError("disks cannot be negative")
    if disks == 0:
        return []

    moves: list[tuple[str, str]] = []
    moves.extend(tower_of_hanoi(disks - 1, source, target, auxiliary))
    moves.append((source, target))
    moves.extend(tower_of_hanoi(disks - 1, auxiliary, source, target))
    return moves


def min_coins_memo(coins: list[int], amount: int) -> int:
    """Find minimum coins needed to make `amount`, or -1 if impossible."""
    if amount < 0:
        raise ValueError("amount cannot be negative")
    valid_coins = tuple(sorted({c for c in coins if c > 0}))

    @lru_cache(maxsize=None)
    def solve(remaining: int) -> int:
        if remaining == 0:
            return 0
        best = float("inf")
        for coin in valid_coins:
            if coin <= remaining:
                sub = solve(remaining - coin)
                if sub != -1:
                    best = min(best, 1 + sub)
        return -1 if best == float("inf") else int(best)

    return solve(amount)


def main() -> None:
    """Demonstrate backtracking, Tower of Hanoi, and memoized recursion."""
    subsets = generate_subsets([1, 2, 3])
    assert len(subsets) == 8

    hanoi_3 = tower_of_hanoi(3)
    assert len(hanoi_3) == 7

    assert min_coins_memo([1, 2, 5], 11) == 3
    assert min_coins_memo([2], 3) == -1
    assert min_coins_memo([1, 5], 0) == 0

    print("Subsets of [1, 2, 3]:", subsets)
    print("Tower of Hanoi (3 disks) moves:", hanoi_3)
    print("Min coins for 11 with [1, 2, 5]:", min_coins_memo([1, 2, 5], 11))


if __name__ == "__main__":
    main()
