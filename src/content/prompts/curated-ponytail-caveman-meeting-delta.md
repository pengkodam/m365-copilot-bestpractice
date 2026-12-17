---
title: "Ponytail + Caveman: Ultra-Terse Teams Meeting Delta"
summary: "Compress a Teams recurring standup or architecture sync into a <= 80-word delta list (changes only, zero repeated status)."
app: "teams"
focus:
  - "token-optimization"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources:
  - "/meeting"
prerequisites:
  - "Teams meeting transcription enabled on `/[MEETING_NAME]`"
gces:
  goal: "Extract only what changed since last meeting in minimal tokens."
  context: "Recurring syncs repeat static context; engineers only want state changes."
  expectations: "Strictly <= 80 words; terse fragments; zero filler or intros."
  source: "/[MEETING_NAME]"
source_type: "original-curated"
source_url: "https://github.com/DietrichGebert/ponytail"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
From /[MEETING_NAME], output ONLY state changes, new blockers, and new decisions. Total <= 80 words.

Rules:
- Terse fragments only (`Service: change — owner`). Drop greetings, filler, and background recap.
- Three micro-lists max: `Changed`, `Blocked`, `Decided`.
- Missing owner/date -> `UNASSIGNED`.
```
