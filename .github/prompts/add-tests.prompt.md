---
name: "add_tests"
description: "Generate pytest tests for the current file or selection"
agent: agent
tools: ['search/codebase', 'edit/editFiles', 'runCommands']
---
# Generate pytest Tests

Create comprehensive pytest tests for the selected code or current file.

## Requirements

1. **Test Structure**:
   - Use pytest conventions (test functions starting with `test_`)
   - Group related tests in classes when testing a class
   - Use descriptive names: `test_<function>_<scenario>_<expected>`

2. **Coverage**:
   - Test happy path scenarios
   - Test edge cases (empty inputs, None values, boundary conditions)
   - Test error cases and exceptions

3. **Fixtures**:
   - Use fixtures for common setup
   - Check `tests/conftest.py` for existing fixtures

4. **Assertions**:
   - Use specific assertions (`assert x == y` not just `assert x`)
   - Include helpful assertion messages for complex checks

## Example Output

```python
import pytest
from template_repo.calculator import Calculator


class TestCalculator:
    """Tests for the Calculator class."""

    def test_add_positive_numbers_returns_sum(self):
        calc = Calculator()
        assert calc.add(2, 3) == 5

    def test_add_negative_numbers_returns_sum(self):
        calc = Calculator()
        assert calc.add(-1, -2) == -3

    def test_divide_by_zero_raises_error(self):
        calc = Calculator()
        with pytest.raises(ZeroDivisionError):
            calc.divide(1, 0)
```

## After Generation

Run the tests to verify: `uv run pytest tests/ -v`
