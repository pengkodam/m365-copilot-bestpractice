---
title: "Confirming Understanding mode"
summary: "This prompt is designed to put Copilot into a 'confirm understanding' mode."
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-understanding-mode"
source_license: "MIT"
source_authors:
  - "Jim Duncan"
last_verified: "2025-09-18"
---

```text
I will explain what we are trying to accomplish. Please endeavor, for now, to simply understand the goal and wait to provide guidance or a solution until I have verified that your understanding is accurate. Deal?

### Description ℹ️
Ocassionally, Copilot will go straight to the "solution" before fully understanding what your actual goal is. With GPT-5 this "premature solution" might be even more long-winded and detailed, but not really the solution you need.
This prompt can be used to ensure that Copilot doesn't offer a solution until you have verified that it understands the issue sufficiently.

![Copilot in Confirm Understainding mode](./assets/confirm-understanding-mode-active.png)
```
