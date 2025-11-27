"""Tests for the main module CLI functionality."""

import sys
from unittest.mock import patch

import pytest

from template_repo.main import cmd_calculate, cmd_hello, create_parser, main


def test_create_parser():
    """Test argument parser creation."""
    parser = create_parser()

    # Test that parser exists and has expected attributes
    assert parser is not None
    assert parser.prog is not None

    # Test version argument
    with pytest.raises(SystemExit):
        parser.parse_args(["--version"])


def test_cmd_hello_default():
    """Test hello command with default name."""
    with patch("builtins.print") as mock_print:
        result = cmd_hello("World")
        assert result == 0
        mock_print.assert_called_once_with("Hello, World!")


def test_cmd_hello_custom_name():
    """Test hello command with custom name."""
    with patch("builtins.print") as mock_print:
        result = cmd_hello("Alice")
        assert result == 0
        mock_print.assert_called_once_with("Hello, Alice!")


def test_cmd_calculate_add():
    """Test calculate command with addition."""
    with patch("builtins.print") as mock_print:
        result = cmd_calculate("add", 5.0, 3.0)
        assert result == 0
        mock_print.assert_called_once_with("Result: 8.0")


def test_cmd_calculate_subtract():
    """Test calculate command with subtraction."""
    with patch("builtins.print") as mock_print:
        result = cmd_calculate("subtract", 10.0, 4.0)
        assert result == 0
        mock_print.assert_called_once_with("Result: 6.0")


def test_cmd_calculate_multiply():
    """Test calculate command with multiplication."""
    with patch("builtins.print") as mock_print:
        result = cmd_calculate("multiply", 6.0, 7.0)
        assert result == 0
        mock_print.assert_called_once_with("Result: 42.0")


def test_cmd_calculate_divide():
    """Test calculate command with division."""
    with patch("builtins.print") as mock_print:
        result = cmd_calculate("divide", 15.0, 3.0)
        assert result == 0
        mock_print.assert_called_once_with("Result: 5.0")


def test_cmd_calculate_divide_by_zero():
    """Test calculate command with division by zero."""
    with patch("builtins.print") as mock_print:
        result = cmd_calculate("divide", 10.0, 0.0)
        assert result == 1
        mock_print.assert_called_once_with(
            "Error: Cannot divide by zero", file=sys.stderr
        )


def test_cmd_calculate_unknown_operation():
    """Test calculate command with unknown operation."""
    with patch("builtins.print") as mock_print:
        result = cmd_calculate("modulo", 10.0, 3.0)
        assert result == 1
        mock_print.assert_called_once_with(
            "Error: Unknown operation: modulo", file=sys.stderr
        )


def test_main_no_command():
    """Test main function with no command provided."""
    with patch("sys.argv", ["test"]):
        with patch("template_repo.main.create_parser") as mock_parser:
            mock_parser_instance = mock_parser.return_value
            mock_parser_instance.parse_args.return_value.command = None
            mock_parser_instance.parse_args.return_value.verbose = False

            result = main([])
            assert result == 0
            mock_parser_instance.print_help.assert_called_once()


def test_main_hello_command():
    """Test main function with hello command."""
    result = main(["hello", "TestUser"])
    assert result == 0


def test_main_hello_command_default():
    """Test main function with hello command using default name."""
    result = main(["hello"])
    assert result == 0


def test_main_calculate_command():
    """Test main function with calculate command."""
    result = main(["calculate", "add", "2", "3"])
    assert result == 0


def test_main_calculate_command_divide_by_zero():
    """Test main function with calculate command division by zero."""
    result = main(["calculate", "divide", "5", "0"])
    assert result == 1


def test_main_unknown_command():
    """Test main function with unknown command."""
    with patch("template_repo.main.create_parser") as mock_parser:
        mock_parser_instance = mock_parser.return_value
        mock_parser_instance.parse_args.return_value.command = "unknown"
        mock_parser_instance.parse_args.return_value.verbose = False

        with patch("builtins.print") as mock_print:
            result = main(["unknown"])
            assert result == 1
            mock_print.assert_called_once_with(
                "Error: Unknown command: unknown", file=sys.stderr
            )


def test_main_keyboard_interrupt():
    """Test main function handles KeyboardInterrupt."""
    with patch("template_repo.main.cmd_hello") as mock_cmd:
        mock_cmd.side_effect = KeyboardInterrupt()

        result = main(["hello"])
        assert result == 130


def test_main_unexpected_exception():
    """Test main function handles unexpected exceptions."""
    with patch("template_repo.main.cmd_hello") as mock_cmd:
        mock_cmd.side_effect = RuntimeError("Unexpected error")

        with patch("builtins.print") as mock_print:
            result = main(["hello"])
            assert result == 1
            mock_print.assert_called_once_with(
                "Error: Unexpected error", file=sys.stderr
            )


def test_main_verbose_flag():
    """Test main function with verbose flag."""
    with patch("template_repo.main.setup_logging") as mock_setup:
        result = main(["--verbose", "hello"])
        assert result == 0
        mock_setup.assert_called_once_with(True)


@pytest.mark.parametrize(
    "operation,a,b,expected_result",
    [
        ("add", "2", "3", 0),
        ("subtract", "10", "5", 0),
        ("multiply", "4", "6", 0),
        ("divide", "20", "4", 0),
    ],
)
def test_main_calculate_parametrized(operation, a, b, expected_result):
    """Test main function calculate command with various operations."""
    result = main(["calculate", operation, a, b])
    assert result == expected_result


def test_parser_help():
    """Test that parser help works correctly."""
    parser = create_parser()

    # Test main help
    with pytest.raises(SystemExit) as exc_info:
        parser.parse_args(["--help"])
    assert exc_info.value.code == 0

    # Test subcommand help
    with pytest.raises(SystemExit) as exc_info:
        parser.parse_args(["hello", "--help"])
    assert exc_info.value.code == 0


def test_parser_argument_validation():
    """Test parser argument validation."""
    parser = create_parser()

    # Test valid arguments
    args = parser.parse_args(["hello", "Alice"])
    assert args.command == "hello"
    assert args.name == "Alice"

    # Test calculate with valid arguments
    args = parser.parse_args(["calculate", "add", "1.5", "2.5"])
    assert args.command == "calculate"
    assert args.operation == "add"
    assert args.a == 1.5
    assert args.b == 2.5


def test_setup_logging():
    """Test logging setup function."""
    import logging

    from template_repo.main import setup_logging

    # Test normal logging level
    setup_logging(verbose=False)
    assert logging.getLogger().level == logging.INFO

    # Test verbose logging level
    setup_logging(verbose=True)
    assert logging.getLogger().level == logging.DEBUG
