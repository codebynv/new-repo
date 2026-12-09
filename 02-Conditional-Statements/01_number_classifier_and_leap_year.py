"""Number classification and Gregorian leap-year checker using conditionals.

Level: Beginner
Author: Nirav Vala

Sample Input -> Output:
    classify_number(-12) -> ('negative', 'even')
    is_leap_year(2024) -> True
    is_leap_year(1900) -> False
"""


def classify_number(number: int) -> tuple[str, str]:
    """Return the sign ('positive', 'negative', 'zero') and parity of an int.

    Raises:
        TypeError: If number is a bool or not an int.
    """
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be an integer (not bool)")

    if number > 0:
        sign = "positive"
    elif number < 0:
        sign = "negative"
    else:
        sign = "zero"

    parity = "even" if number % 2 == 0 else "odd"
    return sign, parity


def is_leap_year(year: int) -> bool:
    """Check whether a Gregorian year (>= 1) is a leap year.

    Rules:
        - Divisible by 400 -> leap year
        - Divisible by 100 -> not a leap year
        - Divisible by 4 -> leap year
    """
    if isinstance(year, bool) or not isinstance(year, int):
        raise TypeError("year must be an integer")
    if year < 1:
        raise ValueError("year must be >= 1")

    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def main() -> None:
    """Run conditional logic demonstrations and assertions."""
    assert classify_number(-12) == ("negative", "even")
    assert classify_number(0) == ("zero", "even")
    assert classify_number(7) == ("positive", "odd")

    assert is_leap_year(2000) is True
    assert is_leap_year(1900) is False
    assert is_leap_year(2024) is True
    assert is_leap_year(2025) is False

    for sample in (-12, 0, 7):
        sign, parity = classify_number(sample)
        print(f"{sample:>3} -> {sign}, {parity}")

    for yr in (1900, 2000, 2024, 2025):
        print(f"Year {yr} leap? {is_leap_year(yr)}")


if __name__ == "__main__":
    main()
