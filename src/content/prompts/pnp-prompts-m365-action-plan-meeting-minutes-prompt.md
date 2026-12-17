---
title: "Action Plan Minutes After Operational Meetings"
summary: "Generate action plan style minutes from operational meetings in Teams"
app: "teams"
focus:
  - "governance"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-action-plan-meeting-minutes-prompt"
source_license: "MIT"
source_authors:
  - "Roger Scarias"
last_verified: "2026-03-16"
---

```text
Generate "action plan" style minutes using the following structure:

- Very brief summary of the topics discussed.

- List of decisions made.

- List of actions including:
  - Description
  - Owner
  - Target date
  - Dependencies (if any)
  - Identified risks or blockers

- Next follow-up date.

Use a very practical, execution-focused tone.
```
