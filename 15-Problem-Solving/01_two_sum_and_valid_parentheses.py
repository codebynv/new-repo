"""Classic algorithmic problems: O(n) Two Sum and balanced bracket validation.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    two_sum([2, 7, 11, 15], 9) -> (0, 1)
    is_valid_parentheses("{[()]}") -> True
"""

from typing import Optional


def two_sum(numbers: list[int], target: int) -> Optional[tuple[int, int]]:
    """Find indices (i, j) with i < j such that numbers[i] + numbers[j] == target."""
    seen: dict[int, int] = {}
    for idx, value in enumerate(numbers):
        complement = target - value
        if complement in seen:
            return seen[complement], idx
        seen[value] = idx
    return None


def is_valid_parentheses(expression: str) -> bool:
    """Validate whether brackets (), [], {} in `expression` are balanced."""
    if not isinstance(expression, str):
        raise TypeError("expression must be a string")

    closing_to_opening = {")": "(", "]": "[", "}": "{"}
    opening_set = set(closing_to_opening.values())
    stack: list[str] = []

    for ch in expression:
        if ch in opening_set:
            stack.append(ch)
        elif ch in closing_to_opening:
            if not stack or stack.pop() != closing_to_opening[ch]:
                return False
    return len(stack) == 0


def main() -> None:
    """Run Two Sum and Valid Parentheses test cases."""
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1, 2, 3], 99) is None

    assert is_valid_parentheses("{[()]}") is True
    assert is_valid_parentheses("([)]") is False
    assert is_valid_parentheses("(a + [b * c])") is True
    assert is_valid_parentheses("") is True

    print("two_sum([2, 7, 11, 15], 9) ->", two_sum([2, 7, 11, 15], 9))
    print("is_valid_parentheses('{[()]}') ->", is_valid_parentheses("{[()]}"))
    print("is_valid_parentheses('([)]') ->", is_valid_parentheses("([)]"))


if __name__ == "__main__":
    main()
