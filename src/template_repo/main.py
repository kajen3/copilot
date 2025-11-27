"""Main entry point for the template repository application."""

import argparse
import logging
import sys

from template_repo import __version__

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def setup_logging(verbose: bool = False) -> None:
    """Set up logging configuration."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.getLogger().setLevel(level)

    # Reduce noise from third-party libraries
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("requests").setLevel(logging.WARNING)


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="Template Python project with modern tooling",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )

    # Add subcommands
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Hello command
    hello_parser = subparsers.add_parser("hello", help="Say hello")
    hello_parser.add_argument("name", nargs="?", default="World", help="Name to greet")

    # Calculate command
    calc_parser = subparsers.add_parser("calculate", help="Perform calculations")
    calc_parser.add_argument(
        "operation", choices=["add", "subtract", "multiply", "divide"]
    )
    calc_parser.add_argument("a", type=float, help="First number")
    calc_parser.add_argument("b", type=float, help="Second number")

    return parser


def cmd_hello(name: str) -> int:
    """Handle the hello command."""
    logger.info(f"Greeting user: {name}")
    print(f"Hello, {name}!")
    return 0


def cmd_calculate(operation: str, a: float, b: float) -> int:
    """Handle the calculate command."""
    logger.info(f"Performing calculation: {a} {operation} {b}")

    try:
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                logger.error("Cannot divide by zero")
                print("Error: Cannot divide by zero", file=sys.stderr)
                return 1
            result = a / b
        else:
            logger.error(f"Unknown operation: {operation}")
            print(f"Error: Unknown operation: {operation}", file=sys.stderr)
            return 1

        print(f"Result: {result}")
        return 0

    except Exception as e:
        logger.error(f"Calculation failed: {e}")
        print(f"Error: Calculation failed: {e}", file=sys.stderr)
        return 1


def main(argv: list[str] | None = None) -> int:
    """Main application entry point."""
    parser = create_parser()
    args = parser.parse_args(argv)

    setup_logging(args.verbose)
    logger.info("Starting template application")

    if not args.command:
        parser.print_help()
        return 0

    try:
        if args.command == "hello":
            return cmd_hello(args.name)
        elif args.command == "calculate":
            return cmd_calculate(args.operation, args.a, args.b)
        else:
            logger.error(f"Unknown command: {args.command}")
            print(f"Error: Unknown command: {args.command}", file=sys.stderr)
            return 1

    except KeyboardInterrupt:
        logger.info("Application interrupted by user")
        return 130
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
