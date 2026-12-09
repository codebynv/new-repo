"""Nested product inventory manager and recursive deep dictionary merger.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    deep_merge({'a': {'x': 1}}, {'a': {'y': 2}, 'b': 3})
        -> {'a': {'x': 1, 'y': 2}, 'b': 3}
"""

from copy import deepcopy
from typing import Any


def deep_merge(base: dict[str, Any], overrides: dict[str, Any]) -> dict[str, Any]:
    """Recursively merge `overrides` into a copy of `base` without mutating inputs."""
    merged = deepcopy(base)
    for key, value in overrides.items():
        if (
            key in merged
            and isinstance(merged[key], dict)
            and isinstance(value, dict)
        ):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


def adjust_stock(
    inventory: dict[str, dict[str, float]],
    sku: str,
    delta: int,
) -> int:
    """Adjust inventory quantity for a SKU while preventing negative stock."""
    if sku not in inventory:
        raise KeyError(f"Unknown SKU: {sku}")

    if isinstance(delta, bool) or not isinstance(delta, int):
        raise TypeError("delta must be an integer")
    current_qty = int(inventory[sku]["qty"])
    new_qty = current_qty + delta
    if new_qty < 0:
        raise ValueError(
            f"Insufficient stock for {sku}: have {current_qty}, delta {delta}"
        )

    inventory[sku]["qty"] = new_qty
    return new_qty


def inventory_valuation(inventory: dict[str, dict[str, float]]) -> float:
    """Calculate total monetary valuation across all SKUs."""
    return round(
        sum(item["qty"] * item["price"] for item in inventory.values()),
        2,
    )


def low_stock_skus(
    inventory: dict[str, dict[str, float]],
    threshold: int = 5,
) -> list[str]:
    """Return sorted SKUs whose quantity is at or below `threshold`."""
    return sorted(
        sku for sku, details in inventory.items() if details["qty"] <= threshold
    )


def main() -> None:
    """Demonstrate nested inventory tracking and recursive deep merge."""
    default_cfg = {"db": {"host": "localhost", "port": 5432}, "debug": False}
    prod_cfg = {"db": {"host": "db.prod.local"}, "workers": 4}
    final_cfg = deep_merge(default_cfg, prod_cfg)
    assert final_cfg == {
        "db": {"host": "db.prod.local", "port": 5432},
        "debug": False,
        "workers": 4,
    }

    inventory: dict[str, dict[str, float]] = {
        "KB-101": {"qty": 10, "price": 45.0},
        "MS-202": {"qty": 3, "price": 25.0},
    }
    assert adjust_stock(inventory, "KB-101", -6) == 4
    assert low_stock_skus(inventory, threshold=5) == ["KB-101", "MS-202"]
    assert inventory_valuation(inventory) == 255.0

    print("Merged config:", final_cfg)
    print("Low stock SKUs:", low_stock_skus(inventory, threshold=5))
    print(f"Total valuation: ${inventory_valuation(inventory):.2f}")


if __name__ == "__main__":
    main()
