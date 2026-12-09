"""Abstract base classes, dataclasses, operator overloading, and composition.

Level: Advanced
Author: Nirav Vala

Sample Output:
    Cart total before discount: $125.00 USD
    Cart total after 10% off:   $112.50 USD
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Money:
    """Immutable monetary value object stored in integer minor units (cents)."""

    cents: int
    currency: str = "USD"

    def __post_init__(self) -> None:
        if self.cents < 0:
            raise ValueError("Money cents cannot be negative")
        if len(self.currency) != 3 or not self.currency.isalpha():
            raise ValueError("currency must be a 3-letter ISO code")

    def __add__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} vs {other.currency}")
        return Money(self.cents + other.cents, self.currency)

    def scale(self, factor: float) -> "Money":
        """Return a new Money scaled by a non-negative factor."""
        if factor < 0:
            raise ValueError("factor cannot be negative")
        return Money(round(self.cents * factor), self.currency)

    def __str__(self) -> str:
        return f"${self.cents / 100:.2f} {self.currency}"


class DiscountPolicy(ABC):
    """Abstract strategy for discounting a cart subtotal."""

    @abstractmethod
    def apply(self, subtotal: Money) -> Money:
        """Return discounted total."""


class PercentageDiscount(DiscountPolicy):
    """Applies a fixed percentage discount in [0, 100]."""

    def __init__(self, percent: float) -> None:
        if not 0.0 <= percent <= 100.0:
            raise ValueError("percent must be between 0 and 100")
        self.percent = percent

    def apply(self, subtotal: Money) -> Money:
        return subtotal.scale((100.0 - self.percent) / 100.0)


@dataclass(frozen=True)
class LineItem:
    """Item inside a shopping cart."""

    name: str
    unit_price: Money
    quantity: int = 1

    def total(self) -> Money:
        if self.quantity < 1:
            raise ValueError("quantity must be >= 1")
        return self.unit_price.scale(self.quantity)


class ShoppingCart:
    """Cart composed of LineItems and an optional DiscountPolicy."""

    def __init__(self, discount: DiscountPolicy | None = None) -> None:
        self._items: list[LineItem] = []
        self._discount = discount

    def add_item(self, item: LineItem) -> None:
        self._items.append(item)

    def subtotal(self, currency: str = "USD") -> Money:
        total = Money(0, currency)
        for item in self._items:
            total = total + item.total()
        return total

    def final_total(self, currency: str = "USD") -> Money:
        sub = self.subtotal(currency)
        return self._discount.apply(sub) if self._discount else sub


def main() -> None:
    """Demonstrate dataclasses, ABC strategy pattern, and dunder addition."""
    cart = ShoppingCart(discount=PercentageDiscount(10.0))
    cart.add_item(LineItem("Python Book", Money(4500), quantity=2))
    cart.add_item(LineItem("Notebook", Money(1750), quantity=2))

    sub = cart.subtotal()
    final = cart.final_total()
    assert sub == Money(12500)
    assert final == Money(11250)

    print("Cart subtotal:", sub)
    print("Final total (10% off):", final)


if __name__ == "__main__":
    main()
