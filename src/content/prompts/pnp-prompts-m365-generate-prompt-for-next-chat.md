---
title: "Generate a prompt to continue a chat"
summary: "Continue a conversation with Microsoft 365 Copilot in a new chat."
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-generate-prompt-for-next-chat"
source_license: "MIT"
source_authors:
  - "Jim Duncan"
last_verified: "2025-06-04"
---

```text
I only have one response left in this chat, so I will have to start a new one after this. Please summarize what we're attempting to accomplish overall and what we've accomplished so far. Include enough detail that I can use it in the next chat and pick up where we're leaving off in this chat. Craft your response as a prompt that I can paste into the new chat.

### Description ℹ️
Sometimes you need to have a chat with Copilot that is longer than the limited number of responses in a single session. This prompt can be used when you have only one response left and it will generate a prompt that you can paste into a new chat session to pick up right where you left off, limiting the need to repeat yourself.
```
