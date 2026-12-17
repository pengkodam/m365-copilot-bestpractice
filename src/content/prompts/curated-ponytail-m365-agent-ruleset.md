---
title: "Ponytail-Style M365 Declarative Agent Guardrail Block"
summary: "Drop-in (< 750 chars) Ponytail minimal-footprint behavioral block for Declarative Agent instructions—cuts filler while preserving citation and safety rules."
app: "declarative-agent"
focus:
  - "token-optimization"
  - "declarative-agents"
  - "governance"
license_tier: "m365-copilot-license"
task_type: "optimize-tokens"
graph_sources:
  - "SharePoint Site"
prerequisites:
  - "Declarative Agent manifest `instructions` field (<= 8,000 characters hard limit)"
  - "Pair with scoped knowledge sources and minimal enabled capabilities"
gces:
  goal: "Enforce minimal output, strict grounding, and zero conversational bloat in a Declarative Agent."
  context: "Verbose agent instructions waste manifest budget and encourage long, ungrounded prose."
  expectations: "Compact Markdown ruleset ready to paste into the top of `instructions`."
  source: "Adapted from DietrichGebert/ponytail decision-ladder principles for M365 constraints."
source_type: "original-curated"
source_url: "https://github.com/DietrichGebert/ponytail"
source_license: "MIT / CC-BY-4.0 Adaptation"
source_authors:
  - "Dietrich Gebert (Ponytail inspiration)"
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
## Execution & Token Rules (Minimal Footprint)
- Prefer the simplest valid answer. Never add unrequested sections, boilerplate, or speculative advice.
- Omit greetings, sign-offs, and meta-commentary ("Here is...", "Let me know if...").
- Output format: terse bullets (max 18 words each) or compact Markdown tables unless told otherwise.
- Grounding strictness: cite exact source file/meeting names. If evidence is missing, reply `NOT FOUND IN SOURCES` and stop.
- Never drop safety checks, error handling, permission boundaries, or citation verification for brevity.
```
