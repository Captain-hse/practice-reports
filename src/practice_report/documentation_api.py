"""Documented utility functions for the PyDoctor example."""


def calculate_discount(price: float, percentage: float) -> float:
    """Calculate a price after a percentage discount.

    :param price: Original price; must be non-negative.
    :param percentage: Discount percentage in the inclusive range 0–100.
    :returns: The price after applying the discount.
    :raises TypeError: If either argument is not numeric.
    :raises ValueError: If the price or percentage is outside its valid range.
    """
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise TypeError("price must be a number")
    if not isinstance(percentage, (int, float)) or isinstance(percentage, bool):
        raise TypeError("percentage must be a number")
    if price < 0:
        raise ValueError("price must be non-negative")
    if not 0 <= percentage <= 100:
        raise ValueError("percentage must be between 0 and 100")
    return price * (1 - percentage / 100)


def normalize_name(name: str) -> str:
    """Strip surrounding whitespace from a person's name.

    :param name: The name to normalize.
    :returns: The name without leading or trailing whitespace.
    :raises TypeError: If ``name`` is not a string.
    :raises ValueError: If ``name`` is empty or contains only whitespace.
    """
    if not isinstance(name, str):
        raise TypeError("name must be a string")
    normalized = name.strip()
    if not normalized:
        raise ValueError("name must not be empty")
    return normalized


def require_even(value: int) -> int:
    """Validate and return an even integer.

    :param value: The integer to validate.
    :returns: ``value`` when it is even.
    :raises TypeError: If ``value`` is not an integer.
    :raises ValueError: If ``value`` is odd.
    """
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError("value must be an integer")
    if value % 2:
        raise ValueError("value must be even")
    return value
