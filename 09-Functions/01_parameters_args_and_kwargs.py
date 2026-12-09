"""Function parameters, safe default arguments, *args, and **kwargs.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    calculate_total(100, 200, discount=0.1, tax=0.05) -> 283.5
    append_log("init") -> ["init"]
"""

from typing import Optional
import math


def append_log(entry: str, logs: Optional[list[str]] = None) -> list[str]:
    """Append a log entry safely without using a mutable default list."""
    if not entry.strip():
        raise ValueError("log entry cannot be empty")
    target = [] if logs is None else logs
    target.append(entry.strip())
    return target


def calculate_total(
    *prices: float,
    discount: float = 0.0,
    tax: float = 0.0,
) -> float:
    """Calculate total price from variadic line items with discount and tax."""
    if not prices:
        return 0.0
    for val in prices:
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise TypeError("Item prices must be numeric")
        if not math.isfinite(val) or val < 0:
            raise ValueError("Item prices cannot be negative or non-finite")
    if isinstance(discount, bool) or not math.isfinite(discount) or not 0.0 <= discount <= 1.0:
        raise ValueError("discount must be finite and in [0.0, 1.0]")
    if isinstance(tax, bool) or not math.isfinite(tax) or tax < 0.0:
        raise ValueError("tax must be finite and non-negative")

    subtotal = sum(prices) * (1.0 - discount)
    return round(subtotal * (1.0 + tax), 2)


def build_user_profile(
    username: str,
    /,
    *,
    role: str = "member",
    **extra: str,
) -> dict[str, str]:
    """Combine positional-only, keyword-only, and arbitrary keyword metadata."""
    if not username.strip():
        raise ValueError("username cannot be empty")
    profile = {"username": username.strip(), "role": role}
    for key, value in extra.items():
        profile[key] = str(value)
    return profile


def main() -> None:
    """Demonstrate safe defaults, *args, and **kwargs."""
    first_logs = append_log("started")
    second_logs = append_log("ready")
    assert first_logs == ["started"]
    assert second_logs == ["ready"]

    total = calculate_total(100.0, 200.0, discount=0.1, tax=0.05)
    assert total == 283.5

    profile = build_user_profile("nirav", role="author", track="python")
    assert profile == {"username": "nirav", "role": "author", "track": "python"}

    print("Separate default logs:", first_logs, second_logs)
    print(f"Total after 10% discount & 5% tax: {total:.2f}")
    print("User profile:", profile)


if __name__ == "__main__":
    main()
