---
title: "Ponytail Terse Engineering Status Brief (Meeting + Spec)"
summary: "Generate a signal-dense engineering status update grounded in a Teams meeting and Word spec with zero executive fluff."
app: "copilot-chat-work"
focus:
  - "token-optimization"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources:
  - "/meeting"
  - "/file"
prerequisites:
  - "M365 Copilot (Work tab) with access to `/[MEETING_NAME]` transcript and `/[SPEC_FILENAME]`"
gces:
  goal: "Produce a terse weekly engineering status brief from meeting + spec sources."
  context: "Engineers need decisions, blockers, and metric deltas without multi-paragraph narrative."
  expectations: "Strictly <= 120 words; three sections only; cite source per line; mark gaps `UNVERIFIED`."
  source: "/[MEETING_NAME] and /[SPEC_FILENAME]"
source_type: "original-curated"
source_url: "https://learn.microsoft.com/en-us/copilot/microsoft-365/copilot-prompts"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Synthesize /[MEETING_NAME] and /[SPEC_FILENAME] into an engineering status brief.

Rules (strict):
- Total output <= 120 words. Omit greetings, intro, and closing lines.
- Three sections only:
  1. `Shipped / Decided` (max 3 bullets, <= 15 words each, include owner)
  2. `Blockers / Risks` (max 3 bullets, include severity + owner)
  3. `Next 7 Days` (max 3 bullets, date-bound)
- Cite source artifact name in parentheses on every bullet.
- If owner or date is absent in sources, write `UNVERIFIED` instead of guessing.
```
