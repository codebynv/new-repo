"""Validated unit converter supporting temperature, length, and mass.

Level: Advanced
Author: Nirav Vala

Sample Input -> Output:
    convert_temperature(100, "C", "F") -> 212.0
    convert_length(5, "km", "m") -> 5000.0
    convert_mass(2.5, "kg", "g") -> 2500.0
"""

LENGTH_TO_METERS: dict[str, float] = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "mi": 1609.344,
}

MASS_TO_GRAMS: dict[str, float] = {
    "mg": 0.001,
    "g": 1.0,
    "kg": 1000.0,
    "oz": 28.349523125,
    "lb": 453.59237,
}

ABSOLUTE_ZERO_C = -273.15


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between Celsius (C), Fahrenheit (F), and Kelvin (K).

    Raises:
        ValueError: If units are unsupported or temperature is below absolute zero.
    """
    src = from_unit.strip().upper()
    dst = to_unit.strip().upper()
    valid_units = {"C", "F", "K"}

    if src not in valid_units or dst not in valid_units:
        raise ValueError(f"Unsupported temperature unit: {from_unit} -> {to_unit}")

    if src == "C":
        celsius = value
    elif src == "F":
        celsius = (value - 32.0) * 5.0 / 9.0
    else:
        celsius = value - 273.15

    if celsius < ABSOLUTE_ZERO_C - 1e-9:
        raise ValueError("Temperature cannot be below absolute zero")

    if dst == "C":
        return celsius
    if dst == "F":
        return celsius * 9.0 / 5.0 + 32.0
    return celsius + 273.15


def _convert_linear(
    value: float,
    from_unit: str,
    to_unit: str,
    factors: dict[str, float],
    category: str,
) -> float:
    """Convert non-negative quantities using a base-unit factor table."""
    if value < 0:
        raise ValueError(f"{category} cannot be negative: {value}")

    src = from_unit.strip().lower()
    dst = to_unit.strip().lower()
    if src not in factors or dst not in factors:
        raise ValueError(f"Unsupported {category} unit: {from_unit} -> {to_unit}")

    base_value = value * factors[src]
    return base_value / factors[dst]


def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert non-negative length values across metric and imperial units."""
    return _convert_linear(value, from_unit, to_unit, LENGTH_TO_METERS, "length")


def convert_mass(value: float, from_unit: str, to_unit: str) -> float:
    """Convert non-negative mass values across metric and imperial units."""
    return _convert_linear(value, from_unit, to_unit, MASS_TO_GRAMS, "mass")


def main() -> None:
    """Demonstrate conversions and edge-case validation."""
    boiling_f = convert_temperature(100.0, "C", "F")
    freezing_k = convert_temperature(32.0, "F", "K")
    assert round(boiling_f, 4) == 212.0
    assert round(freezing_k, 4) == 273.15

    meters = convert_length(5.0, "km", "m")
    grams = convert_mass(2.5, "kg", "g")
    assert meters == 5000.0
    assert grams == 2500.0

    print(f"100 C -> {boiling_f:.2f} F")
    print(f"32 F  -> {freezing_k:.2f} K")
    print(f"5 km  -> {meters:.1f} m")
    print(f"2.5 kg -> {grams:.1f} g")

    # Verify invalid cases are rejected cleanly
    for bad_call in (
        lambda: convert_temperature(-300.0, "C", "K"),
        lambda: convert_length(-2.0, "m", "cm"),
        lambda: convert_mass(1.0, "kg", "stone"),
    ):
        try:
            bad_call()
            raise AssertionError("Expected ValueError was not raised")
        except ValueError as exc:
            print(f"Caught expected error: {exc}")


if __name__ == "__main__":
    main()
