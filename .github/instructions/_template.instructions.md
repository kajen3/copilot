---
# REQUIRED (for auto-apply): Glob pattern defining which files trigger these instructions
# Examples: "**/*.py", "src/api/**", "tests/**/*.test.ts", "**/models/*.py"
applyTo: "**/*.py"

# OPTIONAL: Short description shown on hover in the Chat view
description: "Brief description of these instructions"

# OPTIONAL: Display name for the instructions file (defaults to filename)
# name: "My Instructions"

# OPTIONAL: Hide instructions from a specific agent
# Valid values: "code-review" or "coding-agent"
# Use case: Create review-only checklists that shouldn't influence code generation
# excludeAgent: "coding-agent"
---

# [Title of Instructions]

## Section 1: [Category Name]

- Instruction point 1
- Instruction point 2
- Instruction point 3

## Section 2: [Another Category]

- More instructions here
- Be specific and actionable

## Code Examples (Optional)

```python
# Show preferred patterns
def example_function(param: str) -> bool:
    """Demonstrate the expected style."""
    return True
```

## Anti-Patterns (Optional)

Avoid:
- Pattern to avoid 1
- Pattern to avoid 2

---

<!--
TEMPLATE NOTES:

1. File Location: .github/instructions/*.instructions.md

2. applyTo Glob Pattern Examples:
   - "**/*.py"              → All Python files
   - "src/**/*.py"          → Python files in src/
   - "tests/**"             → All files in tests/
   - "**/models/*.py"       → Python files in any models/ directory
   - "**/*.{js,ts}"         → All JS and TS files

3. excludeAgent Use Cases:
   - "code-review": Instructions won't be used during code review
   - "coding-agent": Instructions won't be used by coding agent (GitHub Issues)
   
   Example: Create a security checklist only for code reviews:
   ```yaml
   excludeAgent: "coding-agent"
   ```

4. Tips:
   - Keep instructions concise and actionable
   - Use code examples to show preferred patterns
   - Group related instructions under clear headings
   - Reference project-specific files or patterns
-->
