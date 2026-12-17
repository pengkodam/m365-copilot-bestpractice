---
title: "List emails and Teams conversations needing attention and not yet replied"
summary: "Ask Copilot to list the emails and Teams conversations needing attention and not yet replied"
app: "outlook"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-manage-pending-emails-conversations-prompt"
source_license: "MIT"
source_authors:
  - "Nanddeep Nachan"
last_verified: "2024-06-14"
---

```text
Show me Emails and Teams conversations that needs my action or attention and I have not replied them yet. Show a table with sender, subject, date, and importance. For Teams conversations show 👨‍👩‍👦‍👦, for emails show ✉️. If I was mentioned show ⬆️, else show 🔔.
```
