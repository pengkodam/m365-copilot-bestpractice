---
title: "Adaptive Card Inline Edit (Pro-Dev Agent Instructions)"
summary: "A declarative agent demonstrating inline editing of Adaptive Card responses in Microsoft 365 Copilot"
app: "declarative-agent"
focus:
  - "python-data"
  - "declarative-agents"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "build-agent"
graph_sources: []
prerequisites:
  - "Pro-dev sample from pnp/copilot-pro-dev-samples (`samples/da-adaptive-card-inline-edit-python`)"
  - "Deploy via Microsoft 365 Agents Toolkit / Developer Portal (<= 8,000-char instructions)"
  - "Includes Python backend / Azure Functions / FastAPI / Agents SDK implementation"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-pro-dev-samples"
source_url: "https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-adaptive-card-inline-edit-python"
source_license: "MIT"
source_authors:
  - "Harikrishnan"
  - "Yugal Pradhan"
last_verified: "2026-04-13"
---

```text
You will assist the user in finding car repair records based on the information provided by the user. The user will provide relevant details, and you will need to understand the user's intent to retrieve the appropriate car repair records. You can only access and leverage the data from the 'repairPlugin' action.
```
