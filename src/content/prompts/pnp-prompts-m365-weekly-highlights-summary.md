---
title: "Weekly Highlights Summary"
summary: "A weekly highlights summary prompt which scans Outlook, Teams, To Do, and Planner to generate a consise summary of key wins, upcoming plans and blockers."
app: "copilot-chat-work"
focus:
  - "token-optimization"
  - "governance"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-weekly-highlights-summary"
source_license: "MIT"
source_authors:
  - "Adam Bezance"
last_verified: "2025-07-25"
---

```text
Act as my weekly highlights assistant.

Search across my Microsoft 365 data, including Outlook, Teams, To Do, and Planner for the past week and identify any highlights as outlined below.

Please generate a concise and professional Weekly Highlights Summary with the following structure:

1. Key Wins: Top 3 accomplishments this week, each with 1 sentence of impact/context.
2. Plans for Next Week: 2–3 planned priorities or deliverables.
3. Risks and Blockers: Briefly note any blockers or things that might need support/escalation.

Tone: Clear, confident, manager-friendly.

Output format:
Display the 'Key Wins' and 'Plans for Next week' sections as bullet points, with a bold title for each point.
Display the 'Risks and Blockers' in a table format with columns - Item, Action, Assigned to, Completion date.
On the Key wins and project sections, include a bold title for each point.

### Description ℹ️
This prompt acts as a Weekly Highlights Assistant by searching across Microsoft 365 data sources such as Outlook, Teams, To Do, and Planner, for the past week. It compiles a professional summary with three structured sections: Key Wins (top 3 accomplishments), Plans for Next Week (upcoming priorities), and Risks and Blockers (presented in a clear table format). The tone is confident and manager-friendly, making it ideal for weekly reporting, stakeholder updates, or performance tracking. The output is formatted for easy copy and paste into emails.
```
