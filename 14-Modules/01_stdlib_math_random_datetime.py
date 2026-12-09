"""Practical standard library usage: math, random, datetime, and statistics.

Level: Beginner
Author: Nirav Vala

Sample Output:
    Circle area (r=3.0): 28.2743
    Mean=25.00, Median=25.00, Stdev=12.91
    Deadline (+14 days): 2026-12-23
"""

from datetime import date, timedelta
import math
import random
import statistics


def circle_metrics(radius: float) -> tuple[float, float]:
    """Return (area, circumference) for a non-negative circle radius."""
    if radius < 0:
        raise ValueError("radius cannot be negative")
    area = math.pi * (radius ** 2)
    circumference = 2.0 * math.pi * radius
    return round(area, 4), round(circumference, 4)


def seeded_sample(population: list[str], k: int, seed: int = 42) -> list[str]:
    """Pick `k` unique items deterministically using a local Random instance."""
    if k < 0 or k > len(population):
        raise ValueError("k must satisfy 0 <= k <= len(population)")
    rng = random.Random(seed)
    return rng.sample(population, k)


def add_business_days(start: date, days: int) -> date:
    """Advance `start` by `days` non-negative weekdays (Mon-Fri)."""
    if days < 0:
        raise ValueError("days cannot be negative")
    current = start
    remaining = days
    while remaining > 0:
        current += timedelta(days=1)
        if current.weekday() < 5:
            remaining -= 1
    return current


def main() -> None:
    """Demonstrate math, seeded random, datetime, and statistics."""
    area, circ = circle_metrics(3.0)
    assert area == 28.2743
    assert circ == 18.8496

    topics = ["lists", "tuples", "sets", "dicts", "oop"]
    picked_a = seeded_sample(topics, 3, seed=7)
    picked_b = seeded_sample(topics, 3, seed=7)
    assert picked_a == picked_b

    scores = [10, 20, 30, 40]
    mean_val = statistics.mean(scores)
    stdev_val = round(statistics.stdev(scores), 2)
    assert mean_val == 25 and stdev_val == 12.91

    due = add_business_days(date(2026, 12, 9), 5)
    assert due == date(2026, 12, 16)

    print(f"Circle (r=3): area={area}, circ={circ}")
    print("Seeded sample:", picked_a)
    print(f"Stats: mean={mean_val}, stdev={stdev_val}")
    print("5 business days after 2026-12-09:", due.isoformat())


if __name__ == "__main__":
    main()
