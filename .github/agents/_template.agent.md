---
# OPTIONAL: Display name for the agent (defaults to filename)
name: "My_Agent_Name"

# OPTIONAL: Brief description shown as placeholder in chat input
description: "What this agent specializes in"

# OPTIONAL: List of tools available to this agent
# Omit to enable all tools; specify to restrict capabilities
tools: ['search/codebase', 'search', 'edit/editFiles', 'runCommands']

# OPTIONAL: AI model to use
# Examples: "GPT-4o", "Claude Sonnet 4", "o3-mini"
# model: Claude Sonnet 4

# OPTIONAL: Hint text shown in chat input field
# argument-hint: "Describe your request"

# OPTIONAL: Environment restriction
# - "vscode"         : Only available in VS Code
# - "github-copilot" : Only available on GitHub.com
# Omit for both environments
# target: vscode

# OPTIONAL: Workflow transitions to other agents
# handoffs:
#   - label: "Implement Changes"        # Button text
#     agent: agent                       # Target agent (or custom agent name)
#     prompt: "Implement the plan above" # Pre-filled prompt
#     send: false                        # Auto-submit? (default: false)
---

# [Agent Name] Instructions

[Brief description of the agent's role and purpose]

## Capabilities

- Capability 1
- Capability 2
- Capability 3

## Guidelines

### Always Do
- Guideline 1
- Guideline 2

### Never Do
- Anti-pattern 1
- Anti-pattern 2

## Output Format

[Describe how the agent should structure its responses]

### Section 1
- Details about this section

### Section 2
- Details about this section

## Examples (Optional)

[Show examples of expected interactions or outputs]

---

<!--
TEMPLATE NOTES:

1. File Location: .github/agents/*.agent.md

2. Available Tools:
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

3. Handoffs Structure:
   Create workflow transitions between agents:
   ```yaml
   handoffs:
     - label: "Button Text"      # What user clicks
       agent: agent              # Target: "agent", "ask", or custom agent
       prompt: "Pre-filled text" # Optional prompt text
       send: false               # Auto-submit (default: false)
   ```
   
   Example workflow: Planner → Implementer → Reviewer
   ```yaml
   handoffs:
     - label: "Implement Plan"
       agent: implementer
       prompt: "Implement the plan above following the specifications."
     - label: "Get Review"
       agent: reviewer
       prompt: "Review the implementation for issues."
   ```

4. Agent Patterns:
   
   Read-Only Analyst:
   ```yaml
   tools: ['codebase', 'search', 'usages']  # No editFiles
   ```
   
   Full Autonomy:
   ```yaml
   tools: ['codebase', 'editFiles', 'terminal', 'runCommands']
   ```
   
   Security Auditor:
   ```yaml
   tools: ['codebase', 'search', 'usages', 'fetch']
   description: "Analyzes code for security vulnerabilities"
   ```

5. Tips:
   - Define a clear persona and role
   - Specify what the agent should and shouldn't do
   - Include output format expectations
   - Limit tools to what's needed for the role
   - Use handoffs to create multi-step workflows
-->
