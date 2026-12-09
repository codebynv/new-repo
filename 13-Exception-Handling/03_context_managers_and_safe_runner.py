"""Custom context manager resource guard and fault-tolerant batch runner.

Level: Advanced
Author: Nirav Vala

Sample Output:
    Resource 'db-conn' closed cleanly even after failure
    Batch summary: succeeded=[2.0, 5.0], failed=['0: division by zero', 'bad: invalid literal']
"""

from contextlib import contextmanager
from typing import Callable, Iterator, TypeVar

T = TypeVar("T")
R = TypeVar("R")


@contextmanager
def managed_resource(name: str, audit_log: list[str]) -> Iterator[str]:
    """Yield a simulated resource and guarantee cleanup on exit."""
    audit_log.append(f"OPEN:{name}")
    try:
        yield name
    finally:
        audit_log.append(f"CLOSE:{name}")


def run_safe_batch(
    items: list[T],
    handler: Callable[[T], R],
) -> tuple[list[R], list[str]]:
    """Process every item, isolating per-item exceptions into an error list."""
    successes: list[R] = []
    errors: list[str] = []

    for item in items:
        try:
            successes.append(handler(item))
        except Exception as exc:  # noqa: BLE001 - intentional batch isolation
            errors.append(f"{item!r}: {exc}")
    return successes, errors


def main() -> None:
    """Demonstrate guaranteed resource cleanup and resilient batch execution."""
    audit: list[str] = []
    try:
        with managed_resource("db-conn", audit) as conn:
            assert conn == "db-conn"
            raise RuntimeError("Simulated query failure")
    except RuntimeError:
        pass

    assert audit == ["OPEN:db-conn", "CLOSE:db-conn"]

    def invert_str(raw: str) -> float:
        return round(10.0 / float(raw), 2)

    ok_vals, err_vals = run_safe_batch(["5", "0", "2", "bad"], invert_str)
    assert ok_vals == [2.0, 5.0]
    assert len(err_vals) == 2

    print("Resource audit log:", audit)
    print("Batch successes:", ok_vals)
    print("Batch errors   :", err_vals)


if __name__ == "__main__":
    main()
