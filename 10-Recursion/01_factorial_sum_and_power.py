"""Base cases and recursive steps: factorial, digit sum, and fast power.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    factorial(5) -> 120
    sum_of_digits(9875) -> 29
    fast_power(2, 10) -> 1024.0
"""


def factorial(n: int) -> int:
    """Compute n! recursively for non-negative integers."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a non-negative integer")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def sum_of_digits(n: int) -> int:
    """Recursively sum the decimal digits of an integer (ignoring sign)."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    n = abs(n)
    if n < 10:
        return n
    return (n % 10) + sum_of_digits(n // 10)


def fast_power(base: float, exponent: int) -> float:
    """Compute base ** exponent in O(log |exponent|) recursive steps."""
    if isinstance(exponent, bool) or not isinstance(exponent, int):
        raise TypeError("exponent must be an integer")
    if exponent < 0:
        if base == 0:
            raise ZeroDivisionError("0 cannot be raised to a negative power")
        return 1.0 / fast_power(base, -exponent)
    if exponent == 0:
        return 1.0

    half = fast_power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return base * half * half


def main() -> None:
    """Demonstrate beginner recursion with boundary checks."""
    assert factorial(0) == 1
    assert factorial(5) == 120
    assert sum_of_digits(-9875) == 29
    assert fast_power(2, 10) == 1024.0
    assert fast_power(2, -2) == 0.25

    print("factorial(5):", factorial(5))
    print("sum_of_digits(-9875):", sum_of_digits(-9875))
    print("fast_power(2, 10):", fast_power(2, 10))
    print("fast_power(2, -2):", fast_power(2, -2))


if __name__ == "__main__":
    main()
