"""Multiplication tables and nested-loop pattern generators.

Level: Beginner
Author: Nirav Vala

Sample Output:
    Pyramid (height 3):
      *
     ***
    *****
"""


def multiplication_table(number: int, upto: int = 10) -> list[str]:
    """Generate formatted multiplication table lines for a given integer."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("number must be an integer")
    if isinstance(upto, bool) or not isinstance(upto, int) or upto < 1:
        raise ValueError("upto must be an integer >= 1")

    return [f"{number} x {i:>2} = {number * i}" for i in range(1, upto + 1)]


def centered_pyramid(rows: int, symbol: str = "*") -> list[str]:
    """Build a centered star pyramid of a specified row count."""
    if rows < 1:
        raise ValueError("rows must be >= 1")
    if len(symbol) != 1:
        raise ValueError("symbol must be a single character")

    lines: list[str] = []
    for row in range(1, rows + 1):
        spaces = " " * (rows - row)
        stars = symbol * (2 * row - 1)
        lines.append(f"{spaces}{stars}")
    return lines


def hollow_rectangle(width: int, height: int, border: str = "#") -> list[str]:
    """Build a hollow rectangle pattern using nested loops."""
    if width < 2 or height < 2:
        raise ValueError("width and height must be >= 2")
    if len(border) != 1:
        raise ValueError("border must be a single character")

    lines: list[str] = []
    for row in range(height):
        if row in (0, height - 1):
            lines.append(border * width)
        else:
            lines.append(border + " " * (width - 2) + border)
    return lines


def main() -> None:
    """Print sample multiplication table and geometric patterns."""
    table_7 = multiplication_table(7, upto=5)
    assert table_7 == [
        "7 x  1 = 7",
        "7 x  2 = 14",
        "7 x  3 = 21",
        "7 x  4 = 28",
        "7 x  5 = 35",
    ]
    print("Multiplication Table of 7:")
    print("\n".join(table_7))

    pyramid = centered_pyramid(4)
    assert len(pyramid) == 4
    assert pyramid[-1] == "*******"
    print("\nCentered Pyramid:")
    print("\n".join(pyramid))

    box = hollow_rectangle(6, 4)
    assert box == ["######", "#    #", "#    #", "######"]
    print("\nHollow Rectangle:")
    print("\n".join(box))


if __name__ == "__main__":
    main()
