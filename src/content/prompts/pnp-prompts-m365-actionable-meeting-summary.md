---
title: "Draft Actionable Tasks from Meeting Summary"
summary: "Drafts planner tasks and meeting summary from email"
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-actionable-meeting-summary"
source_license: "MIT"
source_authors:
  - "Cristian Rodriguez"
last_verified: "2024-12-04"
---

```text
Analyze the most recent email with the subject "Meeting Planning" and summarize the key points. Create a draft to create a task in Planner for each action item mentioned and also to schedule their reminders for the next meeting on [date]. Create a draft also to send an email with the summary and the drafted tasks.

### Description ℹ️
This prompt will help draft post-meeting actions, saving time and ensuring follow-ups are tracked effectively.
```
