"""Prime generation, Armstrong numbers, and iterative Fibonacci sequences.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    sieve_primes(20) -> [2, 3, 5, 7, 11, 13, 17, 19]
    is_armstrong(153) -> True
    fibonacci_sequence(7) -> [0, 1, 1, 2, 3, 5, 8]
"""

import math


def is_prime(n: int) -> bool:
    """Determine if an integer is prime using trial division up to sqrt(n)."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = math.isqrt(n)
    for divisor in range(3, limit + 1, 2):
        if n % divisor == 0:
            return False
    return True


def _require_int(value: int, name: str) -> int:
    """Validate that `value` is an integer and not a boolean."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer")
    return value


def sieve_primes(limit: int) -> list[int]:
    """Return all prime numbers <= limit using the Sieve of Eratosthenes."""
    _require_int(limit, "limit")
    if limit < 2:
        return []

    is_candidate = [True] * (limit + 1)
    is_candidate[0] = False
    is_candidate[1] = False

    for value in range(2, math.isqrt(limit) + 1):
        if is_candidate[value]:
            for multiple in range(value * value, limit + 1, value):
                is_candidate[multiple] = False

    return [num for num, prime in enumerate(is_candidate) if prime]


def is_armstrong(number: int) -> bool:
    """Check if a non-negative integer equals the sum of its digits^k."""
    _require_int(number, "number")
    if number < 0:
        return False
    digits = [int(ch) for ch in str(number)]
    power = len(digits)
    return sum(d ** power for d in digits) == number


def fibonacci_sequence(count: int) -> list[int]:
    """Generate the first `count` Fibonacci numbers iteratively."""
    _require_int(count, "count")
    if count < 0:
        raise ValueError("count cannot be negative")
    if count == 0:
        return []

    sequence: list[int] = []
    a, b = 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def main() -> None:
    """Demonstrate prime sieving, Armstrong checks, and Fibonacci loops."""
    primes_20 = sieve_primes(20)
    assert primes_20 == [2, 3, 5, 7, 11, 13, 17, 19]
    assert all(is_prime(p) for p in primes_20)
    assert is_prime(1) is False
    assert is_prime(9) is False

    armstrong_nums = [n for n in range(1, 1000) if is_armstrong(n)]
    assert armstrong_nums == [1, 2, 3, 4, 5, 6, 7, 8, 9, 153, 370, 371, 407]

    fib_8 = fibonacci_sequence(8)
    assert fib_8 == [0, 1, 1, 2, 3, 5, 8, 13]

    print("Primes <= 20:", primes_20)
    print("Armstrong numbers < 1000:", armstrong_nums)
    print("First 8 Fibonacci numbers:", fib_8)


if __name__ == "__main__":
    main()
