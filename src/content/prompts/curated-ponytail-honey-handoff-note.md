---
title: "Ponytail + Honey: Minimalist Agent-to-Team Handoff Page"
summary: "Distill a long Researcher or Copilot Chat thread into a compact, machine- and human-readable handoff block for Copilot Pages."
app: "pages-notebooks"
focus:
  - "token-optimization"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "optimize-tokens"
graph_sources:
  - "/file"
  - "Copilot Pages"
prerequisites:
  - "Run as follow-up in Chat/Researcher, then click 'Edit in Pages'"
gces:
  goal: "Compress multi-turn chat findings into a zero-bloat handoff spec."
  context: "Long chat explorations waste reader time and Notebook context tokens if saved verbatim."
  expectations: "Structured 4-block handoff (`Goal`, `Verified Facts`, `Open Unknowns`, `Next Action`) <= 160 words."
  source: "Current conversation / /[SOURCE_DOC]"
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-microsoft-365-copilot-pages-95620520-e57c-414b-9c25-445e29e2f2e0"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Compress our findings so far into a handoff block (<= 160 words) for Copilot Pages:

- **Decision / Goal:** 1 sentence.
- **Verified Facts (with sources):** max 4 bullets, <= 15 words each.
- **Unverified / Open Risks:** max 3 bullets (`UNKNOWN` if missing evidence).
- **Next Action:** `Owner | Action | Due Date`.

Omit conversational history and redundant rationale.
```
