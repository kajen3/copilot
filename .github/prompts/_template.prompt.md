---
# OPTIONAL: Display name shown after typing `/` in chat (defaults to filename)
name: "my_prompt_name"

# OPTIONAL: Short description of what the prompt does
description: "Brief description of the prompt's purpose"

# OPTIONAL: Execution mode
# - "ask"   : Read-only, won't make changes (for explanations, analysis)
# - "edit"  : Targeted file changes (for specific edits)
# - "agent" : Autonomous mode with full capabilities (default)
# - Custom agent name from .github/agents/
agent: agent

# OPTIONAL: AI model to use (uses currently selected model if not specified)
# Examples: "GPT-4o", "Claude Sonnet 4", "o3-mini"
# model: Claude Sonnet 4

# OPTIONAL: List of tools available during execution
# Omit to use default tools for the agent mode
tools: ['search/codebase', 'edit/editFiles', 'runCommands', 'search']

# OPTIONAL: Hint text shown in the chat input field
# argument-hint: "Describe the feature to implement"
---

# [Prompt Title]

[Brief introduction of what this prompt does]

## Requirements

1. **Requirement Category 1**:
   - Specific requirement
   - Another requirement

2. **Requirement Category 2**:
   - More requirements here

## Context

[Provide any context the AI needs to complete the task]

## Example Output

```python
# Show what the expected output should look like
def example():
    pass
```

## After Execution (Optional)

[Commands or steps to run after the prompt completes]

---

<!--
TEMPLATE NOTES:

1. File Location: .github/prompts/*.prompt.md

2. Agent Modes:
   - ask   : Best for questions, explanations, analysis (no file changes)
   - edit  : Best for targeted changes to specific files
   - agent : Best for complex, multi-file tasks (default)

3. Available Tools:
   | Tool          | Description                                    |
   |---------------|------------------------------------------------|
   | changes       | Access staged/unstaged git changes             |
   | codebase      | Semantic code search across workspace          |
   | editFiles     | File editing and creation                      |
   | fetch         | Fetch content from URLs                        |
   | githubRepo    | Search within GitHub repositories              |
   | problems      | Access diagnostics from Problems panel         |
   | search        | Text and file search in workspace              |
   | usages        | Find symbol usages and references              |
   | runCommands   | Execute terminal commands                      |
   | terminal      | Access terminal output                         |

4. Variables (use in prompt body):
   | Variable                      | Description                         |
   |-------------------------------|-------------------------------------|
   | ${workspaceFolder}            | Full path to workspace root         |
   | ${file}                       | Full path to current file           |
   | ${fileBasename}               | Current filename with extension     |
   | ${fileBasenameNoExtension}    | Filename without extension          |
   | ${selection}                  | Currently selected text             |
   | ${input:varName}              | Prompt user for input               |
   | ${input:varName:placeholder}  | Prompt with placeholder text        |

5. Tips:
   - Be specific about what you want generated
   - Include examples of expected output
   - Reference existing code patterns in the project
   - Include post-execution steps (tests, commands)
-->
