---
title: "Extract Action Items from Teams Meetings"
summary: "Simple prompt to extract action items, decisions, and follow-ups from Teams meetings"
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-teams-meeting-action-items"
source_license: "MIT"
source_authors:
  - "Sai Siva Ram Bandaru"
last_verified: "2026-02-25"
---

```text
Review this meeting and list all action items in this format:

ACTION ITEMS:
1. [What needs to be done] - Assigned to: [Who] - Due: [When]
2. [What needs to be done] - Assigned to: [Who] - Due: [When]

DECISIONS MADE:
- [List any decisions]

QUESTIONS TO FOLLOW UP:
- [Any open questions]
```
