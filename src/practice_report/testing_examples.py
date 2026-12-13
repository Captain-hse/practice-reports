"""Small functions used to demonstrate unit testing."""


def divide(numerator: float, denominator: float) -> float:
    """Divide one number by another.

    :param numerator: The number to divide.
    :param denominator: The number to divide by.
    :returns: The quotient.
    :raises ZeroDivisionError: If ``denominator`` is zero.
    """
    return numerator / denominator


def announce(message: str) -> None:
    """Print a message to the console.

    :param message: The text to print.
    """
    print(message)
