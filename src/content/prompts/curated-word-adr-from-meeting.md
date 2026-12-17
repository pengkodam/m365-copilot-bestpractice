---
title: "Word: Draft an Architecture Decision Record (ADR) from Meeting & Spec"
summary: "Draft a crisp MADR-style Architecture Decision Record inside Word grounded in a Teams design review and an existing spec."
app: "word"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources:
  - "/meeting"
  - "/file"
prerequisites:
  - "Open Draft with Copilot in Microsoft Word"
  - "Ensure `/[MEETING_NAME]` has transcription enabled and `/[SPEC_FILENAME]` is accessible"
gces:
  goal: "Generate a structured ADR ready for engineering sign-off."
  context: "Architecture meetings produce nuanced tradeoffs that rarely make it into clean written records."
  expectations: "MADR sections (Context, Options Considered, Decision, Consequences), <= 500 words, explicit `TBD` markers."
  source: "/[MEETING_NAME] and /[SPEC_FILENAME]"
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/draft-and-add-content-with-copilot-in-word-3b4d0f3a-53a4-4f6a-9870-d83148a3597a"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Draft an Architecture Decision Record (ADR) for [DECISION_TOPIC] using /[MEETING_NAME] and /[SPEC_FILENAME].

Structure with Word Heading 2 sections:
- Context and Problem Statement (max 3 sentences)
- Decision Drivers (max 4 terse bullets)
- Considered Options (compact table: Option | Pros | Cons)
- Decision Outcome & Consequences (chosen option, tradeoffs, rollback plan)

Rules:
- Keep total length under 500 words.
- Attribute positions to speakers or documents where stated; mark unresolved items as `TBD — OWNER NEEDED`.
```
