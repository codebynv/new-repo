"""Closures, higher-order functions, composition pipelines, and partials.

Level: Intermediate
Author: Nirav Vala

Sample Input -> Output:
    make_multiplier(3)(10) -> 30
    compose_pipeline("  Hello World  ", [str.strip, str.lower]) -> "hello world"
"""

from functools import partial
from typing import Callable, TypeVar

T = TypeVar("T")


def make_multiplier(factor: float) -> Callable[[float], float]:
    """Return a closure that multiplies its argument by `factor`."""
    def multiply(value: float) -> float:
        return value * factor

    return multiply


def make_counter(start: int = 0) -> Callable[[], int]:
    """Return a stateful counter closure using `nonlocal`."""
    count = start

    def increment() -> int:
        nonlocal count
        count += 1
        return count

    return increment


def compose_pipeline(initial: T, steps: list[Callable[[T], T]]) -> T:
    """Apply a sequence of unary transform functions left-to-right."""
    result = initial
    for step in steps:
        result = step(result)
    return result


def power(base: float, exponent: float) -> float:
    """Raise `base` to `exponent`."""
    return base ** exponent


def main() -> None:
    """Demonstrate closures, pipelines, and functools.partial."""
    triple = make_multiplier(3)
    assert triple(10) == 30

    counter = make_counter(10)
    assert [counter(), counter(), counter()] == [11, 12, 13]

    normalized = compose_pipeline(
        "  Python Learning Repo  ",
        [str.strip, str.lower, lambda s: s.replace(" ", "-")],
    )
    assert normalized == "python-learning-repo"

    square = partial(power, exponent=2)
    cube = partial(power, exponent=3)
    assert square(5) == 25 and cube(3) == 27

    print("Closure triple(10):", triple(10))
    print("Pipeline result:", normalized)
    print(f"Partial square(5)={square(5)}, cube(3)={cube(3)}")


if __name__ == "__main__":
    main()
