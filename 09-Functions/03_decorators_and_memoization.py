"""Custom decorators (validation, retry, timing) and lru_cache memoization.

Level: Advanced
Author: Nirav Vala

Sample Output:
    compute_compound(1000, 0.05, 10) -> 1628.89
    Flaky fetch succeeded on attempt 3
"""

from functools import lru_cache, wraps
import time
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])


def validate_positive(func: F) -> F:
    """Decorator ensuring all numeric positional arguments are > 0."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        for arg in args:
            if isinstance(arg, (int, float)) and not isinstance(arg, bool) and arg <= 0:
                raise ValueError(
                    f"Arguments to {func.__name__} must be positive: got {arg}"
                )
        return func(*args, **kwargs)

    return wrapper  # type: ignore[return-value]


def retry(max_attempts: int = 3) -> Callable[[F], F]:
    """Decorator factory that retries a callable on RuntimeError."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")

    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_error: Exception | None = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except RuntimeError as exc:
                    last_error = exc
                    if attempt == max_attempts:
                        raise
            raise last_error  # pragma: no cover

        return wrapper  # type: ignore[return-value]

    return decorator


def measure_time(func: F) -> F:
    """Measure execution duration in milliseconds and store it on `last_ms`."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = (time.perf_counter() - start) * 1000.0
            wrapper.last_ms = elapsed  # type: ignore[attr-defined]

    wrapper.last_ms = 0.0  # type: ignore[attr-defined]
    return wrapper  # type: ignore[return-value]


@validate_positive
@measure_time
def compound_interest(principal: float, rate: float, years: int) -> float:
    """Compute compound amount A = P * (1 + r)^t."""
    return round(principal * ((1.0 + rate) ** years), 2)


@lru_cache(maxsize=128)
def fibonacci_memo(n: int) -> int:
    """Compute nth Fibonacci number using built-in LRU memoization."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n cannot be negative")
    if n < 2:
        return n
    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)


def main() -> None:
    """Demonstrate decorators, metadata preservation, retry, and lru_cache."""
    amount = compound_interest(1000.0, 0.05, 10)
    assert amount == 1628.89
    assert compound_interest.__name__ == "compound_interest"

    attempts = {"count": 0}

    @retry(max_attempts=3)
    def flaky_operation() -> str:
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise RuntimeError("transient glitch")
        return "ok"

    assert flaky_operation() == "ok"
    assert attempts["count"] == 3
    assert fibonacci_memo(30) == 832040

    print(f"Compound amount: {amount} (ran in {compound_interest.last_ms:.4f} ms)")
    print(f"Flaky operation succeeded after {attempts['count']} attempts")
    print("Memoized fib(30):", fibonacci_memo(30))


if __name__ == "__main__":
    main()
