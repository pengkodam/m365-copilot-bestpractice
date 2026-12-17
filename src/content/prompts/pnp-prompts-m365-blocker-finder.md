---
title: "Blocker Finder"
summary: "Identify key blockers across Microsoft 365 and generate clear next actions and replies."
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-blocker-finder"
source_license: "MIT"
source_authors:
  - "Adam Bezance"
last_verified: "2026-03-18"
---

```text
Search across my Microsoft 365 data, including Outlook, Teams, To Do, and Planner and identify anything that is blocking a decision, delivery, or response.

Output in this exact structure:
1) Top 5 blockers (most urgent first)
   - Subject / sender
   - What’s blocked (1 sentence)
   - What’s needed from me (1 sentence)
   - Deadline or urgency signal (if any)
   - Suggested action (1 line)

2) “Waiting on others” list
   - Who I’m waiting on
   - What I’m waiting for
   - How long it’s been waiting (estimate from thread)

3) Draft replies for the top 3 blockers
   - Keep each draft under 120 words
   - Be polite but direct
   - Include a clear ask and a specific deadline

Rules:
- Don’t invent deadlines or owners, use “TBC” if unclear.
- If a blocker is in a long thread, summarise the thread in 2 bullets first.

### Description ℹ️
Scan Outlook, Teams, To Do, and Planner to surface urgent blockers, stalled items, and dependencies. Get prioritised actions, “waiting on” insights, and ready-to-send draft responses to keep work moving.
```
