---
title: "Task Recovery Assistant"
summary: "Quickly surface overdue, forgotten or unacknowledged tasks across Outlook, Teams, To Do and Planner, then prioritize and suggests next steps."
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-task-recovery-assistant"
source_license: "MIT"
source_authors:
  - "Adam Bezance"
last_verified: "2025-07-04"
---

```text
Act as my task recovery assistant.

Search across my Microsoft 365 data, including Outlook, Teams, To Do, and Planner and identify any tasks that appear overdue, forgotten, or unacknowledged.

Specifically:
- List tasks that were assigned to me but I haven’t responded to or completed.
- Find action items from emails or Teams chats I didn’t follow up on.
- Highlight calendar events with prep work or follow-ups I’ve likely missed.
- Include To Do or Planner tasks that are past due or have no status update.
- Flag anything urgent or that someone may be waiting on from me.

Then:
- Categorize these tasks by urgency (High, Medium, Low).
- Suggest which ones to tackle today based on my calendar availability.
- Optionally: Draft quick responses I can send to acknowledge or delegate them.

### Description ℹ️
Quickly surface overdue, forgotten or unacknowledged tasks across Outlook, Teams, To Do and Planner, then prioritize and suggests next steps.
```
