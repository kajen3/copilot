# Python Project Template

This repository is a template for modern Python projects using uv, ruff, pytest, and GitHub Actions. Follow these steps to convert it into your own fully functional project.

## 🚀 Template Conversion Steps

### 1. Initial Setup
1. Create a new repository from this template via GitHub UI or CLI
2. Clone your new repository locally
3. Install [uv](https://docs.astral.sh/uv/) if not already installed:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

### 2. Project Configuration
1. **Update `pyproject.toml`**:
   - Change `name = "your-project-name"` to your actual project name
   - Update `description = "Your project description here"`
   - Update `authors` with your name and email
   - Update `requires-python` if using different Python version

2. **Rename the source package**:
   ```bash
   mv src/template_repo src/your_package_name
   ```

3. **Update package references in `pyproject.toml`**:
   - Change `packages = ["src/template_repo"]` to `packages = ["src/your_package_name"]`

### 3. Python Version Management (if needed)
If you want to use a different Python version than 3.13.7, update these files:

1. **`.python-version`** - Change to your desired version (e.g., `3.12.7`)
2. **`Dockerfile`** - Update the Python version in two places:
   - Line ~2: `FROM python:3.12.7-slim-bookworm AS builder`
   - Line ~54: `FROM python:3.12.7-slim-bookworm AS final`
   - Also update: `python3.12-dev` and `UV_PYTHON=python3.12`
3. **`pyproject.toml`** - Update four locations:
   - `requires-python = ">=3.12"`
   - Classifiers: Add `"Programming Language :: Python :: 3.12"`
   - `[tool.ruff] target-version = "py312"`
   - `[tool.mypy] python_version = "3.12"`

### 4. Code Updates
1. **Update package metadata** in `src/your_package_name/__init__.py`:
   - Change `__author__` and `__email__`
   - Update version if needed

2. **Update test imports**:
   - In `tests/conftest.py`: Change `from template_repo.calculator` to `from your_package_name.calculator`
   - In `tests/test_calculator.py`: Change `from template_repo.calculator` to `from your_package_name.calculator`

### 5. Documentation
1. **Replace this README**:
   ```bash
   rm README.md
   mv README-TEMPLATE.md README.md
   ```
2. **Customize the new README** with your project-specific information

### 6. Environment Setup
1. **Install dependencies and setup environment**:
   ```bash
   uv sync --dev
   uv run pre-commit install
   ```

### 7. Cleanup (Optional)
Remove template example code if not needed:
```bash
rm src/your_package_name/calculator.py
rm tests/test_calculator.py
```

Then update `src/your_package_name/main.py` with your application logic.

### 8. Final Cleanup
Delete template-specific files:
```bash
rm CHECKLIST.md TEMPLATE_USAGE.md
```

## ✅ Verification

Run these commands to verify your setup is working:

```bash
# Install dependencies
uv sync --dev

# Run tests
uv run pytest

# Check linting
uv run ruff check .

# Check formatting
uv run ruff format --check .

# Check types
uv run mypy src/

# Run all pre-commit hooks
uv run pre-commit run --all-files
```

All commands should complete successfully with no errors.

## 🎯 What You Have Now

After completing these steps, you have a fully functional Python 3.13.7 project with:
- ✅ Modern dependency management with uv
- ✅ Code quality tools (ruff, mypy, pytest) configured
- ✅ GitHub Actions CI/CD pipeline
- ✅ Docker support with multi-stage builds
- ✅ Pre-commit hooks for automated quality checks
- ✅ Comprehensive test suite with coverage reporting
- ✅ Type hints and strict type checking
- ✅ Professional project structure
- ✅ Modern dependency management with uv's dependency-groups

## 📚 Next Steps

- Add your project code to `src/your_package_name/`
- Write tests in `tests/`
- Customize dependencies in `pyproject.toml` using `[dependency-groups]`
- Add new dependencies with: `uv add package-name` or `uv add --group dev package-name`
- See `REFERENCE.md` for advanced customization options

## 🆘 Need Help?

If something doesn't work:
1. Ensure all file references are updated after renaming packages
2. Run `uv sync --dev` if you encounter import errors
3. Check GitHub Actions logs if CI is failing
4. See `REFERENCE.md` for detailed customization guidance

Happy coding! 🚀
