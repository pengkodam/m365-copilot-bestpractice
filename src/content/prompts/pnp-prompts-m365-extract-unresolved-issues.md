---
title: "Extract unresolved issues from chat discussions"
summary: "Ask copilot to extract unresolved issues from chat discussions"
app: "copilot-chat-work"
focus:
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Microsoft 365 Copilot"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-extract-unresolved-issues"
source_license: "MIT"
source_authors:
  - "Rabia Williams"
last_verified: "2025-01-13"
---

```text
Extract issues reported in this chat and create concise list of issues that can be easily used to create GitHub issues by the maintainers. Make sure you don't include issues which were already discussed and closed. Look for discussion which reached nowhere.
```
