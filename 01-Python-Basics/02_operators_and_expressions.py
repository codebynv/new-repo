"""Arithmetic, bitwise, comparison, identity, and logical operators in Python.

Level: Intermediate
Author: Nirav Vala

Sample Output:
    17 / 5 = 3.40, 17 // 5 = 3, 17 % 5 = 2, 2 ** 5 = 32
    Bitwise 6 & 3 = 2, 6 | 3 = 7, 6 ^ 3 = 5, 6 << 1 = 12
    Safe division (10, 0) -> None
"""

from typing import Optional


def safe_divide(numerator: float, denominator: float) -> Optional[float]:
    """Divide numerator by denominator safely, returning None on zero divisor.

    Args:
        numerator: Dividend value.
        denominator: Divisor value.

    Returns:
        Quotient as float, or None when denominator is zero.
    """
    if denominator == 0:
        return None
    return numerator / denominator


def arithmetic_summary(a: int, b: int) -> dict[str, Optional[float]]:
    """Compute core arithmetic operations between two integers."""
    return {
        "add": a + b,
        "sub": a - b,
        "mul": a * b,
        "true_div": safe_divide(a, b),
        "floor_div": None if b == 0 else a // b,
        "modulo": None if b == 0 else a % b,
        "power": a ** b if b >= 0 else safe_divide(1, a ** abs(b)),
    }


def bitwise_flags_demo(read: bool, write: bool, execute: bool) -> int:
    """Encode POSIX-style permission bits using bitwise OR and shifts."""
    perms = 0
    if read:
        perms |= 1 << 2  # 4
    if write:
        perms |= 1 << 1  # 2
    if execute:
        perms |= 1 << 0  # 1
    return perms


def has_permission(perms: int, mask: int) -> bool:
    """Check whether a permission bitmask is enabled."""
    if perms < 0 or mask < 0:
        raise ValueError("Permission values must be non-negative")
    return (perms & mask) == mask


def demonstrate_operators() -> None:
    """Run operator demonstrations including identity vs equality."""
    summary = arithmetic_summary(17, 5)
    print(
        f"17 / 5 = {summary['true_div']:.2f}, "
        f"17 // 5 = {summary['floor_div']}, "
        f"17 % 5 = {summary['modulo']}, "
        f"17 ** 5 = {summary['power']}"
    )

    assert safe_divide(10, 0) is None
    assert safe_divide(10, 4) == 2.5

    # Bitwise permissions: read (4) + execute (1) = 5
    perms = bitwise_flags_demo(read=True, write=False, execute=True)
    assert perms == 5
    assert has_permission(perms, 4) is True
    assert has_permission(perms, 2) is False
    print(f"Encoded permissions (r-x): {perms} (binary: {perms:03b})")

    # Equality (==) compares value; identity (is) compares object reference
    list_a = [1, 2, 3]
    list_b = [1, 2, 3]
    assert list_a == list_b
    assert list_a is not list_b

    # Operator precedence: exponentiation > multiplication > addition
    precedence_result = 2 + 3 * 2 ** 2
    assert precedence_result == 14
    print(f"2 + 3 * 2 ** 2 = {precedence_result}")


if __name__ == "__main__":
    demonstrate_operators()
