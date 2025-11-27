"""Calculator module with basic arithmetic operations."""

Number = int | float


class CalculatorError(Exception):
    """Base exception for calculator errors."""

    pass


class DivisionByZeroError(CalculatorError):
    """Raised when attempting to divide by zero."""

    pass


class Calculator:
    """A simple calculator class for basic arithmetic operations."""

    def __init__(self) -> None:
        """Initialize the calculator."""
        self.history: list[str] = []

    def add(self, a: Number, b: Number) -> Number:
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Example:
            >>> calc = Calculator()
            >>> calc.add(2, 3)
            5
        """
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result

    def subtract(self, a: Number, b: Number) -> Number:
        """Subtract two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Example:
            >>> calc = Calculator()
            >>> calc.subtract(5, 3)
            2
        """
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result

    def multiply(self, a: Number, b: Number) -> Number:
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Example:
            >>> calc = Calculator()
            >>> calc.multiply(4, 3)
            12
        """
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result

    def divide(self, a: Number, b: Number) -> float:
        """Divide two numbers.

        Args:
            a: First number (dividend)
            b: Second number (divisor)

        Returns:
            Quotient of a and b

        Raises:
            DivisionByZeroError: If b is zero

        Example:
            >>> calc = Calculator()
            >>> calc.divide(10, 2)
            5.0
        """
        if b == 0:
            raise DivisionByZeroError("Cannot divide by zero")

        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result

    def power(self, base: Number, exponent: Number) -> Number:
        """Raise a number to a power.

        Args:
            base: Base number
            exponent: Exponent

        Returns:
            base raised to the power of exponent

        Example:
            >>> calc = Calculator()
            >>> calc.power(2, 3)
            8
        """
        result = base**exponent
        self.history.append(f"{base} ^ {exponent} = {result}")
        return result

    def clear_history(self) -> None:
        """Clear the calculation history."""
        self.history.clear()

    def get_history(self) -> list[str]:
        """Get the calculation history.

        Returns:
            List of calculation history strings
        """
        return self.history.copy()

    def get_last_result(self) -> str | None:
        """Get the last calculation result.

        Returns:
            Last calculation string or None if no calculations performed
        """
        return self.history[-1] if self.history else None
