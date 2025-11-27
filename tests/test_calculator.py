"""Tests for the calculator module."""

import pytest

from template_repo.calculator import Calculator, CalculatorError, DivisionByZeroError


def test_add(calculator):
    """Test addition operation."""
    assert calculator.add(2, 3) == 5
    assert calculator.add(-1, 1) == 0
    assert calculator.add(0, 0) == 0
    assert calculator.add(1.5, 2.5) == 4.0


def test_subtract(calculator):
    """Test subtraction operation."""
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(3, 5) == -2
    assert calculator.subtract(0, 0) == 0
    assert calculator.subtract(10.5, 5.5) == 5.0


def test_multiply(calculator):
    """Test multiplication operation."""
    assert calculator.multiply(3, 4) == 12
    assert calculator.multiply(-2, 3) == -6
    assert calculator.multiply(0, 5) == 0
    assert calculator.multiply(2.5, 4) == 10.0


def test_divide(calculator):
    """Test division operation."""
    assert calculator.divide(10, 2) == 5.0
    assert calculator.divide(9, 3) == 3.0
    assert calculator.divide(1, 4) == 0.25
    assert calculator.divide(-10, 2) == -5.0


def test_divide_by_zero(calculator):
    """Test division by zero raises appropriate exception."""
    with pytest.raises(DivisionByZeroError, match="Cannot divide by zero"):
        calculator.divide(10, 0)

    with pytest.raises(DivisionByZeroError):
        calculator.divide(-5, 0)


def test_power(calculator):
    """Test power operation."""
    assert calculator.power(2, 3) == 8
    assert calculator.power(5, 2) == 25
    assert calculator.power(10, 0) == 1
    assert calculator.power(2, -1) == 0.5
    assert calculator.power(4, 0.5) == 2.0


def test_history_tracking(calculator):
    """Test that operations are recorded in history."""
    calculator.add(2, 3)
    calculator.subtract(10, 4)
    calculator.multiply(3, 7)

    history = calculator.get_history()
    assert len(history) == 3
    assert "2 + 3 = 5" in history
    assert "10 - 4 = 6" in history
    assert "3 * 7 = 21" in history


def test_clear_history(calculator_with_history):
    """Test clearing calculation history."""
    # Verify history exists
    assert len(calculator_with_history.get_history()) > 0

    # Clear history
    calculator_with_history.clear_history()

    # Verify history is empty
    assert len(calculator_with_history.get_history()) == 0


def test_get_last_result(calculator):
    """Test getting the last calculation result."""
    # No calculations yet
    assert calculator.get_last_result() is None

    # Perform a calculation
    calculator.add(5, 3)
    assert calculator.get_last_result() == "5 + 3 = 8"

    # Perform another calculation
    calculator.multiply(2, 4)
    assert calculator.get_last_result() == "2 * 4 = 8"


def test_calculator_error_inheritance():
    """Test that custom exceptions inherit correctly."""
    assert issubclass(DivisionByZeroError, CalculatorError)
    assert issubclass(CalculatorError, Exception)


def test_number_type_handling(calculator):
    """Test handling of different number types."""
    # Integer + float
    result = calculator.add(5, 2.5)
    assert result == 7.5
    assert isinstance(result, float)

    # Float operations
    result = calculator.multiply(2.5, 4.0)
    assert result == 10.0


def test_large_numbers(calculator):
    """Test operations with large numbers."""
    large_num = 999999999
    result = calculator.add(large_num, 1)
    assert result == 1000000000

    result = calculator.multiply(large_num, 2)
    assert result == 1999999998


def test_negative_numbers(calculator):
    """Test operations with negative numbers."""
    assert calculator.add(-5, -3) == -8
    assert calculator.subtract(-5, -3) == -2
    assert calculator.multiply(-5, -3) == 15
    assert calculator.divide(-10, -2) == 5.0


def test_calculator_state_isolation():
    """Test that different calculator instances don't share state."""
    calc1 = Calculator()
    calc2 = Calculator()

    calc1.add(1, 2)
    calc2.add(3, 4)

    assert len(calc1.get_history()) == 1
    assert len(calc2.get_history()) == 1
    assert calc1.get_history() != calc2.get_history()


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (0, 5, 5),
        (10, 0, 10),
        (-3, 7, 4),
        (1.5, 2.5, 4.0),
    ],
)
def test_add_parametrized(calculator, a, b, expected):
    """Test addition with multiple parameter sets."""
    assert calculator.add(a, b) == expected


@pytest.mark.parametrize(
    "base,exponent,expected",
    [
        (2, 0, 1),
        (2, 1, 2),
        (2, 2, 4),
        (3, 3, 27),
        (10, 2, 100),
    ],
)
def test_power_parametrized(calculator, base, exponent, expected):
    """Test power operation with multiple parameter sets."""
    assert calculator.power(base, exponent) == expected
