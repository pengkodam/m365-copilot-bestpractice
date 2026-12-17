---
title: "Outlook Calendar Meeting Analytics"
summary: "Analyze monthly meeting time and generate a visual breakdown of calendar usage."
app: "outlook"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Microsoft 365 Copilot license with Outlook Graph access"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-outlook-calendar-analytics"
source_license: "MIT"
source_authors:
  - "Sai Siva Ram Bandaru"
last_verified: "2026-02-25"
---

```text
Review my Outlook calendar for the current month:

1. Summarize total time spent in meetings this month.

2. Calculate and provide a clear graphical presentation (bar chart format) showing:

   - Total time blocked on my calendar (including meetings and focus time)
   - Total time in meetings I organized
   - Total time in meetings I accepted or marked tentative
   - Total time in meetings I have not responded to
```
