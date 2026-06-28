import math


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide two numbers."""

    if b == 0:
        raise ValueError("Division by zero is not allowed.")

    return a / b


def percentage(value: float, total: float) -> float:
    """Calculate percentage."""
    return (value / total) * 100


def factorial(number: int) -> int:
    """Calculate factorial."""

    if number < 0:
        raise ValueError("Factorial is only defined for non-negative integers.")

    return math.factorial(number)


def average(numbers: list[float]) -> float:
    """Calculate average of numbers."""

    if not numbers:
        return 0

    return sum(numbers) / len(numbers)