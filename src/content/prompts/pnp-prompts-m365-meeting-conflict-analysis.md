---
title: "Meeting conflict analysis in your calendar"
summary: "Review work-calendar overlaps for a date or date range and present a conflict report for manual verification, with documented privacy guidance and limitations."
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "A Microsoft 365 Copilot license and an authorised organisational account with access to your work calendar. Generic or personal Copilot access alone is not sufficient for this work-calendar scenario."
  - "Work-data access in your organisation's Copilot experience, subject to tenant permissions and policies."
  - "A known calendar timezone and a clear date or date range."
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-meeting-conflict-analysis"
source_license: "MIT"
source_authors:
  - "Sohna Sukumaran Hemalatha"
last_verified: "2026-11-30"
---

```text
Review my calendar for [today] and identify any conflicting or overlapping meetings. Ensure that you read the full meeting invite details to extract the agenda/description and the list of attendees.

At the very top of the response, display a clear message showing whether conflicts exist and the total number of conflicts. Use one of the following formats depending on the result:
- “Found X conflict(s)”
- “✅ You are all good – No meeting conflicts found”

Create a table with the following columns: 

Meeting Name | Date & Time | Agenda Summary (if available) | Organiser | Conflict Status

For any meeting that has a conflict, add 🟧 at the beginning of every cell in that row for easy visibility. If there are no conflicts, indicate ✅ at the beginning of the first cell of "Meeting Name" only.

On top of the table, provide a short summary listing only the conflicting meetings (no recommendations). If there are no conflicts, don't include this information.​‌
```
