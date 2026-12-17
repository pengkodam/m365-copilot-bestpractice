---
title: "AI-Powered Risk Analysis for Project Management"
summary: "An AI agent that analyzes project data to identify potential risks and suggests mitigation strategies."
app: "copilot-chat-work"
focus:
  - "governance"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-risk-analysis"
source_license: "MIT"
source_authors:
  - "Roger Carias"
last_verified: "2025-09-16"
---

```text
Analyze the project plan below and identify the top 5 risks. For each risk, include:
- Risk description
- Probability (High/Medium/Low)
- Impact (High/Medium/Low)
- Mitigation strategy
- Owner
Format the output as a table and provide a summary of overall project risk exposure.
Project details:
{Paste_Project_Details_Here}
```
