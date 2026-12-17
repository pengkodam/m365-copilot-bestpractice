---
title: "Outlook: Triage Noisy Incident Thread into Stakeholder Update"
summary: "Distill a 20+ message Outlook incident or escalation thread into confirmed facts, impact, and a 3-sentence stakeholder reply."
app: "outlook"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources:
  - "Outlook Thread"
prerequisites:
  - "Open the target email thread in Outlook and launch Summarize / Draft with Copilot"
gces:
  goal: "Extract confirmed incident facts and draft a calm, brief stakeholder update."
  context: "Long escalation threads contain conflicting hypotheses and stale ETAs."
  expectations: "Confirmed vs. unconfirmed split + 3-sentence draft reply with zero speculation."
  source: "Active Outlook email thread."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/frequently-asked-questions-about-copilot-in-outlook-71d292db-fe4f-4484-b5eb-779d4e7fb8d4"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Summarize this Outlook thread for the engineering lead:
1. **Current State:** 1 sentence using ONLY the newest confirmed status.
2. **Confirmed Facts vs. Open Hypotheses:** 2 short bullet lists (flag stale earlier claims that were later contradicted).
3. **Required Decision / Next Owner:** 1 line naming who is blocked on whom.

Then draft a 3-sentence stakeholder reply: state verified customer impact, current mitigation, and next update time `[NEXT_UPDATE_UTC]`. Do not apologize excessively or commit to an unverified ETA.
```
