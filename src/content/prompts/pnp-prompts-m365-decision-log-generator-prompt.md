---
title: "Generate a Structured Decision Log from a Meeting"
summary: "Turn a Teams meeting transcript into an auditable decision log capturing each decision, its owner, rationale, reversibility, and review date."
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
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-decision-log-generator-prompt"
source_license: "MIT"
source_authors:
  - "Bhupendra Kaushik"
last_verified: "2026-08-07"
---

```text
Act as a decision archivist. Using the transcript of my most recent Teams meeting, extract every concrete decision that was made and present them as a structured decision log in a Markdown table with these columns: Decision, Owner, Rationale, Alternatives Considered, Reversibility (Reversible / Hard to reverse / Irreversible), and Review Date. Only include actual decisions — ignore open questions, action items, and general discussion. If a decision has no clear owner or review date, mark it as "Unassigned" or "TBD". After the table, add a short "Decisions Needing Follow-up" section listing any decisions that were made without a clear owner. Keep the language factual and neutral.
```
