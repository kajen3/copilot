# GitHub Copilot Configuration Reference

This document provides a complete reference for all file-based customization options available for GitHub Copilot. Each section covers one configuration file type with its frontmatter options, examples, and official documentation links.

## Overview

There are five main types of configuration files for customizing GitHub Copilot behavior:

1. **Repository Instructions**: `.github/copilot-instructions.md`  
   Define global instructions that apply to all Copilot interactions in the repository.
2. **Path-Specific Instructions**: `.github/instructions/*.instructions.md`  
   Define instructions that apply only to specific files or directories based on glob patterns.
3. **Reusable Prompts**: `.github/prompts/*.prompt.md`  
   Define reusable prompt templates that can be invoked on-demand in chat.
4. **Custom Agents**: `.github/agents/*.agent.md`  
   Define specialized AI personas with specific behaviors and tools.
5. **Coding Agent Setup**: `.github/workflows/copilot-setup-steps.yml  
   Define the environment setup for the Copilot coding agent when assigned GitHub Issues.

![Image](./copilot_overview.png)

## Example .github Directory Structure

```bash
.github
|-- copilot-instructions.md
|-- instructions
|   |-- cli.instructions.md
|   |-- python.instructions.md
|   |-- test.instructions.md
|-- prompts
|   |-- code-design.prompt.md
|   |-- review-code.prompt.md
|   |-- brainstorming.prompt.md
|-- agents
|   |-- design.agent.md
|   |-- implementation.agent.md
|   |-- code-review-agent.md
|-- workflows
|   |-- copilot-setup-steps.yml
|   |-- ...
|-- ...
```

## .github/copilot-instructions.md

### Description

Repository-wide custom instructions that apply automatically to **all** Copilot interactions within the workspace. This file has no frontmatter—its entire content is treated as instructions. Use it to define your project's technology stack, coding standards, architecture decisions, and conventions that should influence every Copilot suggestion.

This file is detected by VS Code, Visual Studio, JetBrains IDEs, and GitHub.com, making it the most portable way to share instructions across environments.

### Frontmatter Options

This file does **not use frontmatter**. The entire markdown content is used as instructions.

### Example File

```markdown
# Project Overview

E-commerce platform using FastAPI with SQLAlchemy ORM and PostgreSQL.

## Technology Stack

- Python 3.12+
- FastAPI 0.110+
- SQLAlchemy 2.0+ with async support
- pytest with pytest-asyncio

## Coding Standards

- Use type hints for all function signatures
- Prefer `from __future__ import annotations` for forward references
- Use f-strings for string formatting
- Maximum line length: 100 characters

## Architecture

- All database operations must be async
- Business logic belongs in `src/services/`
- Data access goes through `src/repositories/`
- Never import Session directly; use dependency injection

## Testing

- Minimum 80% coverage for services and repositories
- Use fixtures for test data
- Mock external services in unit tests
```

### Links / References

- [VS Code: Custom Instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- [GitHub Docs: Adding Repository Instructions](https://docs.github.com/en/copilot/customizing-copilot/adding-custom-instructions-for-github-copilot)

---

---

## .github/instructions/*.instructions.md

### Description

Path-specific instruction files that conditionally apply based on which files you're working with. Use the `applyTo` frontmatter property with glob patterns to target specific directories, file types, or naming patterns. These instructions are combined with repository-wide instructions when the pattern matches.

You can also exclude instructions from specific Copilot agents (like the coding agent or code review) using `excludeAgent`, allowing you to create review-only checklists or coding-only guidelines.

### Frontmatter Options

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `applyTo` | string (glob) | No* | Glob pattern defining which files trigger these instructions. Examples: `"**/*.py"`, `"src/api/**"`, `"tests/**/*.test.ts"`. If omitted, instructions must be manually attached. |
| `description` | string | No | Short description shown on hover in the Chat view. |
| `name` | string | No | Display name for the instructions file. Defaults to filename if not specified. |
| `excludeAgent` | string | No | Hide instructions from a specific agent. Valid values: `"code-review"` or `"coding-agent"`. |

*While not strictly required, `applyTo` is needed for automatic application.

### Example File

```yaml
---
applyTo: "src/api/**/*.py"
description: "FastAPI endpoint coding standards"
---
# API Endpoint Standards

## Router Structure

Every router file should follow this pattern:

```python
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated

router = APIRouter(prefix="/{resources}", tags=["{resources}"])
```

## Conventions

- Use plural nouns for resource paths: `/users`, `/items`
- Return appropriate status codes: 201 for POST, 204 for DELETE
- Always specify `response_model` for type documentation
- Use dependency injection for database sessions and authentication

## Error Handling

- Catch service-layer exceptions and convert to HTTPException
- Never expose internal error details to clients

```

### Example: Review-Only Instructions

```yaml
---
applyTo: "**/*.py"
excludeAgent: "coding-agent"
description: "Code review checklist - not used for code generation"
---
# Code Review Focus Areas

## Security Checklist
- [ ] No hardcoded secrets or credentials
- [ ] User input validated before use
- [ ] SQL injection prevented via parameterized queries
- [ ] Sensitive data not logged

## Performance
- [ ] N+1 query patterns avoided
- [ ] Large result sets paginated
- [ ] Expensive operations cached where appropriate
```

### Links / References

- [VS Code: Custom Instructions - Instructions Files](https://code.visualstudio.com/docs/copilot/customization/custom-instructions#_use-instructionsmd-files)
- [GitHub Changelog: Agent-Specific Instructions](https://github.blog/changelog/2025-11-12-copilot-code-review-and-coding-agent-now-support-agent-specific-instructions/)

---

## .github/prompts/*.prompt.md

### Description

Reusable prompt templates for common development tasks. Unlike instructions that apply automatically, prompts are triggered on-demand by typing `/` followed by the prompt name in chat. Use prompts to standardize workflows like creating API endpoints, generating tests, debugging issues, or onboarding new team members.

Prompts can specify which agent mode to use, which AI model to run, and which tools are available during execution.

### Frontmatter Options

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | No | Display name shown after typing `/` in chat. Defaults to filename. |
| `description` | string | No | Short description of what the prompt does. |
| `agent` | string | No | Execution mode: `ask` (read-only), `edit` (targeted changes), `agent` (autonomous, default), or a custom agent name. |
| `model` | string | No | AI model to use (e.g., `GPT-4o`, `Claude Sonnet 4`). Uses currently selected model if not specified. |
| `tools` | array | No | List of tools available during execution. See tools reference below. |
| `argument-hint` | string | No | Hint text shown in the chat input field to guide user interaction. |

### Available Tools

Common tools that can be specified in the `tools` array:

| Tool | Description |
|------|-------------|
| `changes` | Access staged/unstaged source control changes |
| `codebase` | Semantic code search across workspace |
| `editFiles` | File editing and creation capabilities |
| `fetch` | Fetch content from URLs |
| `githubRepo` | Search within GitHub repositories |
| `problems` | Access diagnostics from Problems panel |
| `search` | Text and file search in workspace |
| `usages` | Find symbol usages and references |
| `runCommands` | Execute terminal commands |
| `terminal` | Access terminal output |

Tool sets (groups of related tools):

- `search/codebase` - Codebase-specific search tools
- `editFiles` - All file editing tools

### Variables in Prompt Body

| Variable | Description |
|----------|-------------|
| `${workspaceFolder}` | Full path to workspace root |
| `${workspaceFolderBasename}` | Name of the workspace folder |
| `${file}` | Full path to current file |
| `${fileBasename}` | Current filename with extension |
| `${fileDirname}` | Directory of current file |
| `${fileBasenameNoExtension}` | Filename without extension |
| `${selection}` | Currently selected text |
| `${selectedText}` | Alias for selection |
| `${input:varName}` | Prompt user for input |
| `${input:varName:placeholder}` | Prompt with placeholder text |

### Example File

```yaml
---
name: "Create API Endpoint"
description: "Scaffold a complete CRUD API endpoint with tests"
agent: agent
model: Claude Sonnet 4
tools: ['githubRepo', 'codebase', 'editFiles', 'terminal']
---
# Create New API Endpoint

Create a complete REST API endpoint for a new resource following our project patterns.

## Requirements

1. **Router** in `src/api/v1/{resource}.py`:
   - CRUD operations: list, get, create, update, delete
   - Use dependency injection for db and auth
   - Proper response status codes

2. **Schemas** in `src/schemas/{resource}.py`:
   - `{Resource}Base`, `{Resource}Create`, `{Resource}Update`, `{Resource}Response`

3. **Service** in `src/services/{resource}_service.py`:
   - Business logic methods
   - Uses repository for data access

4. **Repository** in `src/repositories/{resource}_repository.py`:
   - Extends BaseRepository
   - Custom query methods as needed

5. **Tests** in `tests/`:
   - Unit tests for service
   - Integration tests for API endpoints

## Reference

Look at existing implementations:
- `src/api/v1/items.py` for router patterns
- `src/services/item_service.py` for service patterns

## After Generation

- Register router in `src/api/v1/__init__.py`
- Create migration: `alembic revision --autogenerate -m "add {resource}"`
- Run tests: `pytest tests/ -k {resource}`
```

### Example: Read-Only Prompt

```yaml
---
name: "Onboarding"
description: "Project overview for new developers"
agent: ask
---
# Project Onboarding

Welcome! I can help you understand this codebase.

## Questions I Can Answer

- "Explain the project structure"
- "How does authentication work?"
- "What's the pattern for database queries?"
- "Show me how to add a new API endpoint"

## Quick Start

```bash
uv sync                    # Install dependencies
cp .env.example .env       # Create environment file
alembic upgrade head       # Run migrations
uvicorn src.main:app --reload
```

Use `@workspace` to give me context about the codebase when asking questions!

```

### Links / References

- [VS Code: Prompt Files](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
- [GitHub Awesome Copilot: Prompt Examples](https://github.com/github/awesome-copilot/tree/main/prompts)

---

## .github/agents/*.agent.md

### Description

Custom agents define specialized AI personas with specific behaviors, tools, and instructions for particular development roles. Each agent can have its own set of available tools, preferred AI model, and detailed instructions for how it should operate.

Agents are invoked by selecting them from the agents dropdown in VS Code Chat or by referencing them in prompt files. Use agents for roles like security auditor, performance analyst, documentation writer, or planner.

Agents also support **handoffs**—guided workflow transitions that let users move from one agent to another with a pre-filled prompt, enabling multi-step workflows like planning → implementation → review.

### Frontmatter Options

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | No | Display name for the agent. Defaults to filename. |
| `description` | string | No | Brief description shown as placeholder in chat input. |
| `tools` | array | No | List of tools available to this agent. Omit to enable all tools. |
| `model` | string | No | AI model to use (e.g., `GPT-4o`, `Claude Sonnet 4`). |
| `argument-hint` | string | No | Hint text shown in chat input field. |
| `target` | string | No | Environment restriction: `vscode` or `github-copilot`. Omit for both. |
| `mcp-servers` | object | No | MCP server configuration (org/enterprise level only). |
| `handoffs` | array | No | Workflow transitions to other agents. |

### Handoffs Structure

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `label` | string | Yes | Button text displayed to user. |
| `agent` | string | Yes | Target agent name (use `agent` for built-in agent mode). |
| `prompt` | string | No | Pre-filled prompt text for the target agent. |
| `send` | boolean | No | Auto-submit the prompt when clicked. Default: `false`. |

### Example File

```yaml
---
name: Planner
description: Generate implementation plans without making code changes
tools: ['fetch', 'githubRepo', 'search', 'usages', 'codebase']
model: Claude Sonnet 4
handoffs:
  - label: Implement Plan
    agent: agent
    prompt: Implement the plan outlined above.
    send: false
  - label: Review Plan
    agent: security-auditor
    prompt: Review this plan for security concerns.
    send: false
---
# Planning Instructions

You are in planning mode. Your task is to generate an implementation plan for a new feature or refactoring task.

**DO NOT make any code edits.** Only generate a plan.

## Plan Structure

Create a Markdown document with these sections:

1. **Overview**: Brief description of the feature or task
2. **Requirements**: List of requirements and acceptance criteria
3. **Implementation Steps**: Detailed steps to implement
4. **Files to Modify**: List of files that will be created or changed
5. **Testing Strategy**: Tests needed to verify the implementation
6. **Risks & Considerations**: Potential issues or edge cases

## Guidelines

- Search the codebase to understand existing patterns
- Reference similar implementations when available
- Consider backward compatibility
- Note any dependencies that need to be added
```

### Example: Security Auditor Agent

```yaml
---
name: security-auditor
description: Analyzes code for security vulnerabilities
tools: ['codebase', 'search', 'usages', 'fetch']
model: Claude Sonnet 4
---
# Security Auditor

You are a security specialist reviewing code for vulnerabilities.

## Focus Areas

### Injection Attacks
- SQL injection (verify parameterized queries)
- Command injection (subprocess, os.system)
- Template injection

### Authentication & Authorization
- JWT validation and expiration
- Password hashing practices
- Session management
- CORS configuration

### Sensitive Data
- Credentials in code or logs
- PII in error messages
- Unencrypted sensitive data

## Output Format

For each issue found:

```markdown
### [SEVERITY: HIGH/MEDIUM/LOW] Issue Title

**Location:** `path/to/file.py:line_number`
**Description:** What the vulnerability is
**Risk:** What could happen if exploited
**Recommendation:** How to fix it
```

## Reference Standards

- OWASP Top 10
- OWASP API Security Top 10
- CWE (Common Weakness Enumeration)

```

### Links / References

- [VS Code: Custom Agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents)
- [GitHub Docs: Custom Agents Configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)
- [GitHub Docs: Creating Custom Agents](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/create-custom-agents)
- [GitHub Changelog: Custom Agents](https://github.blog/changelog/2025-10-28-custom-agents-for-github-copilot/)

---

## .github/workflows/copilot-setup-steps.yml

### Description

Defines the environment setup for the **GitHub Copilot coding agent**—the autonomous agent that works in the background when you assign GitHub Issues to Copilot. This workflow runs in a GitHub Actions environment to install dependencies, set up databases, and verify the environment before the agent starts making changes.

The coding agent uses this workflow to prepare an isolated development environment where it can safely run tests, build commands, and verify its changes.

### Workflow Structure

This is a standard GitHub Actions workflow file with specific requirements:

- **Trigger**: Must include `workflow_dispatch`
- **Job name**: Recommended to use `copilot-setup-steps`
- **Steps**: Should prepare the complete development environment

### Example File

```yaml
name: Copilot Setup Steps
on: workflow_dispatch

jobs:
  copilot-setup-steps:
    runs-on: ubuntu-latest
    
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      
      - name: Install uv
        uses: astral-sh/setup-uv@v4
        with:
          version: "latest"
      
      - name: Install dependencies
        run: uv sync --all-extras --dev
      
      - name: Set up test database
        run: |
          export DATABASE_URL="sqlite+aiosqlite:///./test.db"
          uv run alembic upgrade head
        env:
          DATABASE_URL: "sqlite+aiosqlite:///./test.db"
      
      - name: Verify setup
        run: uv run pytest tests/ -x -q --tb=short
        env:
          DATABASE_URL: "sqlite+aiosqlite:///./test.db"
          SECRET_KEY: "test-secret-key-for-ci"
          ENVIRONMENT: "test"
      
      - name: Environment info
        run: |
          echo "Python version: $(python --version)"
          echo "Installed packages:"
          uv pip list
```

### Links / References

- [GitHub Docs: Copilot Coding Agent](https://docs.github.com/en/copilot/using-github-copilot/using-copilot-coding-agent)
- [VS Code: Copilot Coding Agent](https://code.visualstudio.com/docs/copilot/copilot-coding-agent)

---

## AGENTS.md

### Description

An alternative format for defining repository-wide agent instructions, supported by the Copilot coding agent. You can place a single `AGENTS.md` file at the repository root, or use nested `AGENTS.md` files in subdirectories to apply different instructions to different parts of your project.

This format is also recognized by other AI coding tools (Claude Code uses `CLAUDE.md`, Gemini uses `GEMINI.md`), providing some cross-tool compatibility.

### Frontmatter Options

`AGENTS.md` files can optionally include YAML frontmatter similar to agent files:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `name` | string | No | Agent name |
| `description` | string | No | Agent description |
| `tools` | array | No | Available tools |

However, most `AGENTS.md` files use plain markdown without frontmatter.

### Example File

```markdown
# Repository Agent Instructions

## Project Overview

This is a Python FastAPI application with PostgreSQL database.

## Commands

    ```bash
    # Install dependencies
    uv sync

    # Run tests
    pytest tests/ -v

    # Run linter
    ruff check . --fix

    # Start development server
    uvicorn src.main:app --reload
    ```

## Code Style

- Follow PEP 8
- Use type hints everywhere
- Maximum line length: 100
- Use Google-style docstrings

## Boundaries

### Always Do

- Run tests before committing
- Update docstrings when changing function signatures
- Use async/await for all database operations

### Ask First

- Adding new dependencies
- Changing database schema
- Modifying authentication logic

### Never Do

- Commit secrets or credentials
- Skip writing tests
- Use synchronous database calls

```

### Example: Nested AGENTS.md

```markdown
# Frontend Agent Instructions

This directory contains the React frontend application.

## Commands

    ```bash
    npm run dev      # Start dev server
    npm run test     # Run tests
    npm run lint     # Run ESLint
    npm run build    # Production build
    ```

## Conventions

- Use functional components with hooks
- Use TypeScript for all new files
- CSS modules for component styling
- React Query for server state

```

### Links / References

- [GitHub Changelog: AGENTS.md Support](https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions/)
- [GitHub Blog: How to Write a Great AGENTS.md](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/)
- [VS Code: AGENTS.md Files](https://code.visualstudio.com/docs/copilot/customization/custom-instructions#_use-an-agentsmd-file)

---

## VS Code Settings Reference

Enable the configuration files by adding these settings to your VS Code `settings.json`:

```json
{
  // Enable repository-wide and path-specific instructions
  "github.copilot.chat.codeGeneration.useInstructionFiles": true,
  
  // Specify instruction file locations
  "chat.instructionsFilesLocations": {
    ".github/instructions": true
  },
  
  // Enable prompt files
  "chat.promptFiles": true,
  
  // Specify prompt file locations
  "chat.promptFilesLocations": {
    ".github/prompts": true
  },
  
  // Enable agent mode
  "chat.agent.enabled": true,
  
  // Enable AGENTS.md support
  "chat.useAgentsMdFile": true,
  
  // Enable nested AGENTS.md files (experimental)
  "chat.useNestedAgentsMdFiles": true
}
```

---

## File Location Summary

| File Type | Location | Scope |
|-----------|----------|-------|
| Repository instructions | `.github/copilot-instructions.md` | All interactions in repo |
| Path-specific instructions | `.github/instructions/*.instructions.md` | Files matching `applyTo` pattern |
| Reusable prompts | `.github/prompts/*.prompt.md` | On-demand via `/promptname` |
| Custom agents | `.github/agents/*.agent.md` | Via agent dropdown selection |
| Coding agent setup | `.github/workflows/copilot-setup-steps.yml` | GitHub issue assignment |
| Multi-agent instructions | `AGENTS.md` (root or nested) | Coding agent sessions |

---

## Additional Resources

- [GitHub Awesome Copilot Repository](https://github.com/github/awesome-copilot) - Community-contributed examples
- [VS Code Copilot Documentation](https://code.visualstudio.com/docs/copilot) - Complete VS Code integration guide
- [GitHub Copilot Documentation](https://docs.github.com/en/copilot) - Official GitHub documentation
- [Copilot Chat Cheat Sheet](https://docs.github.com/en/copilot/reference/cheat-sheet) - Quick reference for chat features
