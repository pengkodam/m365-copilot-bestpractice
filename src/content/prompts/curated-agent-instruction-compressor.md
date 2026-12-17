---
title: "Compress Oversized Declarative Agent Instructions (< 3k Chars + SKILL.md Split)"
summary: "Refactor a bloated (> 6,000-char) Declarative Agent prompt into a crisp core instruction block plus modular progressive-disclosure SKILL.md files."
app: "declarative-agent"
focus:
  - "token-optimization"
  - "declarative-agents"
license_tier: "m365-copilot-license"
task_type: "optimize-tokens"
graph_sources: []
prerequisites:
  - "Paste your existing Declarative Agent `instructions` text below the prompt"
  - "M365 Declarative Agents have a hard 8,000-char `instructions` cap and 20,000-char `SKILL.md` cap"
gces:
  goal: "Shrink a bloated agent system prompt by 50%+ without dropping safety or routing rules."
  context: "Prompts near 8,000 chars suffer instruction-following decay and waste orchestrator context every turn."
  expectations: "Compressed core `instructions` (<= 2,500 chars), extracted `SKILL.md` split plan, and preserved guardrails checklist."
  source: "User-supplied `[EXISTING_AGENT_INSTRUCTIONS]`."
source_type: "original-curated"
source_url: "https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/declarative-agent-instructions"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Refactor the Declarative Agent `instructions` below using minimal-footprint prompt design:

1. Produce a compressed **Core `instructions` block** strictly under 2,500 characters containing ONLY: Role, Tool/Knowledge Routing, Hard Guardrails (including negative-case refusal), and Default Output Format.
2. Identify any multi-step procedures or long formatting templates that should be extracted into on-demand **Custom Skills (`SKILL.md`)** via progressive disclosure—do NOT offload instructions into SharePoint files (XPIA risk).
3. Print a 4-column table mapping every safety/compliance guardrail from the original prompt to where it lives in the refactored version (verify zero dropped guardrails).

Existing instructions:
[PASTE_EXISTING_AGENT_INSTRUCTIONS]
```
