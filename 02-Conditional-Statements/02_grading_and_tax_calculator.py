"""Multi-tier grading system and progressive income tax calculator.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    evaluate_grade(92.5) -> ('A', 4.0, 'Excellent')
    calculate_progressive_tax(85000) -> 12500.0
"""

import math
from typing import Tuple

TAX_BRACKETS: tuple[tuple[float, float], ...] = (
    (10_000.0, 0.00),
    (40_000.0, 0.10),
    (80_000.0, 0.20),
    (float("inf"), 0.30),
)


def evaluate_grade(score: float) -> Tuple[str, float, str]:
    """Map a numeric percentage score (0-100) to (letter, GPA, remark)."""
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise TypeError("score must be numeric")
    if not 0.0 <= score <= 100.0:
        raise ValueError("score must be between 0 and 100")

    if score >= 90:
        return ("A", 4.0, "Excellent")
    if score >= 80:
        return ("B", 3.3, "Very Good")
    if score >= 70:
        return ("C", 2.7, "Good")
    if score >= 60:
        return ("D", 2.0, "Pass")
    return ("F", 0.0, "Needs Improvement")


def calculate_progressive_tax(income: float) -> float:
    """Compute progressive tax across marginal income brackets.

    Brackets:
        - Up to 10,000: 0%
        - 10,001 to 40,000: 10%
        - 40,001 to 80,000: 20%
        - Above 80,000: 30%
    """
    if isinstance(income, bool) or not isinstance(income, (int, float)):
        raise TypeError("income must be numeric")
    if not math.isfinite(income):
        raise ValueError("income must be finite")
    if income < 0:
        raise ValueError("income cannot be negative")

    tax = 0.0
    previous_limit = 0.0

    for upper_limit, rate in TAX_BRACKETS:
        if income <= previous_limit:
            break
        taxable_slice = min(income, upper_limit) - previous_limit
        tax += taxable_slice * rate
        previous_limit = upper_limit

    return round(tax, 2)


def main() -> None:
    """Demonstrate grade mapping and marginal tax computation."""
    assert evaluate_grade(92.5) == ("A", 4.0, "Excellent")
    assert evaluate_grade(75.0) == ("C", 2.7, "Good")
    assert evaluate_grade(54.0) == ("F", 0.0, "Needs Improvement")

    # 30k*0.10 + 40k*0.20 + 5k*0.30 = 3000 + 8000 + 1500 = 12500
    assert calculate_progressive_tax(85_000) == 12_500.0
    assert calculate_progressive_tax(10_000) == 0.0

    for score in (95, 82, 65, 48):
        letter, gpa, remark = evaluate_grade(score)
        print(f"Score {score} -> {letter} (GPA {gpa}) - {remark}")

    for income in (9_500, 35_000, 85_000):
        print(f"Income {income:>7,} -> Tax {calculate_progressive_tax(income):>8,.2f}")


if __name__ == "__main__":
    main()
