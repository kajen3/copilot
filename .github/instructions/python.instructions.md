---
applyTo: "**/*.py"
description: "Python coding standards for this repository"
---
# Python Coding Standards

## Code Style

- Use type hints for all function parameters and return values
- Follow PEP 8 naming conventions (snake_case for functions/variables, PascalCase for classes)
- Maximum line length: 100 characters
- Use f-strings for string formatting

## Documentation

- Add docstrings to all public functions and classes using Google-style format
- Include type information in docstrings when complex types are involved

## Error Handling

- Use specific exception types rather than generic `Exception`
- Include helpful error messages with context
- Log errors appropriately before re-raising

## Testing

- Write tests using pytest
- Use fixtures for common test setup
- Name test functions descriptively: `test_<function>_<scenario>_<expected_result>`
