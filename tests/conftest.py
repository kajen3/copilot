"""Pytest configuration and fixtures for the template repository."""

import pytest

from template_repo.calculator import Calculator


@pytest.fixture
def calculator():
    """Provide a fresh Calculator instance for tests."""
    return Calculator()


@pytest.fixture
def calculator_with_history():
    """Provide a Calculator instance with some history."""
    calc = Calculator()
    calc.add(10, 5)
    calc.subtract(20, 8)
    calc.multiply(3, 4)
    return calc


@pytest.fixture
def sample_numbers():
    """Provide sample numbers for testing."""
    return {
        "positive": [1, 2, 5, 10, 100],
        "negative": [-1, -5, -10],
        "zero": [0],
        "decimal": [1.5, 2.7, 3.14159],
        "large": [1000000, 999999999],
    }
