---
title: "Teams: Extract Recurring Retro Bottlenecks Across Sprint Calls"
summary: "Synthesize themes, repeated bottlenecks, and unclosed action items across the last 2–3 Teams sprint retrospective transcripts."
app: "teams"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources:
  - "/meeting"
prerequisites:
  - "Transcription enabled on `/[RETRO_MEETING_1]` and `/[RETRO_MEETING_2]`"
gces:
  goal: "Spot chronic delivery bottlenecks across consecutive sprint retros."
  context: "Single-meeting notes miss problems that recur sprint after sprint without resolution."
  expectations: "Recurring blockers table, dropped action items from previous sprint, and 3 concrete process experiments."
  source: "/[RETRO_MEETING_1] and /[RETRO_MEETING_2]"
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/use-copilot-in-microsoft-teams-meetings-0bf9dd3c-96f7-44e2-8bb8-790bedf066b1"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Compare /[RETRO_MEETING_1] and /[RETRO_MEETING_2] to surface recurring engineering friction:

1. **Chronic Bottlenecks:** Issues raised in BOTH meetings (`Issue | Frequency | Impact | Cited Transcript`).
2. **Dropped Follow-Ups:** Action items agreed in `[RETRO_MEETING_1]` that remained unresolved in `[RETRO_MEETING_2]`.
3. **Top 3 Concrete Experiments:** Specific, owner-bound fixes for next sprint (no vague "communicate better" advice).
```
