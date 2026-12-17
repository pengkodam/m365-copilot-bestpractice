---
title: "Teams: Extract Architecture Decisions, Tradeoffs & Owners"
summary: "Pull technical decisions, rejected alternatives, and owner-bound follow-ups from a Teams engineering review meeting."
app: "teams"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources:
  - "/meeting"
prerequisites:
  - "Teams meeting transcription must have been turned on during the call"
  - "Run in Teams Meeting Recap Copilot pane or Work Copilot Chat referencing `/[MEETING_NAME]`"
gces:
  goal: "Distill a 60-minute architecture call into verifiable decisions and blockers."
  context: "Generic meeting summaries bury technical tradeoffs under conversational chatter."
  expectations: "Three compact tables/lists (Decisions, Rejected Alternatives, Follow-Ups) with speaker attribution."
  source: "/[MEETING_NAME] Teams meeting transcript."
source_type: "microsoft-official"
source_url: "https://support.microsoft.com/en-us/office/use-copilot-in-microsoft-teams-meetings-0bf9dd3c-96f7-44e2-8bb8-790bedf066b1"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
From /[MEETING_NAME], extract ONLY technical decisions, rejected alternatives, and engineering action items. Omit social chatter and routine status updates.

Output format:
1. **Decisions Table:** `Topic | Decision | Rationale | Decider`
2. **Rejected Alternatives:** max 4 bullets (`Option — Why rejected`)
3. **Action Items:** `Task | Owner | Target Date` (write `UNASSIGNED` if no owner was named)
4. **Unresolved Disagreements:** max 3 bullets flagging exact points of contention.
```
