---
title: "Generate Portable SKILL.md Module (Progressive Disclosure)"
summary: "Draft an agentskills.io-compliant SKILL.md package for M365 Declarative Agents or Cowork to keep core instructions under 2,500 chars."
app: "declarative-agent"
focus:
  - "token-optimization"
  - "declarative-agents"
license_tier: "m365-copilot-license"
task_type: "build-agent"
graph_sources: []
prerequisites:
  - "Target procedure `[WORKFLOW_NAME]` that would otherwise bloat your `declarativeAgent.json`"
  - "Follow `agentskills.io` YAML frontmatter (`name`, `description`, `compatibility`)"
gces:
  goal: "Produce a lean, on-demand SKILL.md file plus a 1-line manifest pointer."
  context: "Progressive disclosure keeps core agent instructions small while allowing up to 20k chars per skill."
  expectations: "Valid YAML frontmatter, step-by-step workflow, failure/refusal rule, and 1-line manifest reference."
  source: "Workflow spec `[WORKFLOW_NAME]` and optional runtime `[RUNTIME_REQUIREMENT]`."
source_type: "microsoft-official"
source_url: "https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-skills"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Create a modular `SKILL.md` file for [WORKFLOW_NAME] following the M365 Agent Skills (`agentskills.io`) format:

1. YAML frontmatter with:
   - `name`: kebab-case slug
   - `description`: 1 crisp sentence stating exact trigger conditions (so the orchestrator never misfires)
   - `compatibility`: `[RUNTIME_REQUIREMENT]` (e.g., `Requires python3` or omit if none)
2. Markdown body (target <= 3,500 chars, hard max 20,000): Role, numbered Workflow steps, explicit Negative-Case Refusal rule, and compact Output Schema.
3. Also output the 1-line reference bullet to paste into my main Declarative Agent `instructions` without duplicating the skill body.
```
