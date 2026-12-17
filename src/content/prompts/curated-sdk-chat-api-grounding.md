---
title: "M365 Copilot Chat API (Python): Grounded Q&A Wrapper"
summary: "Build a concise Python adapter calling the M365 Copilot Chat API (beta) with conversation state and explicit non-action boundaries."
app: "copilot-studio-sdk"
focus:
  - "python-data"
  - "token-optimization"
license_tier: "custom-engine-azure"
task_type: "build-agent"
graph_sources: []
prerequisites:
  - "Install `microsoft-agents-m365copilot-beta` and `azure-identity`"
  - "Ensure calling user has an eligible M365 Copilot license and delegated Chat API scopes"
gces:
  goal: "Create a clean Python wrapper for M365 Copilot Chat API multi-turn Q&A."
  context: "Chat API handles Graph+Web grounding natively inside M365 without an external vector DB."
  expectations: "Thin async wrapper reusing `CopilotClient`, enforcing response word budget via prompt suffix."
  source: "Query topic `[PORTAL_USE_CASE]`."
source_type: "microsoft-official"
source_url: "https://github.com/microsoft/Agents-M365Copilot"
source_license: "Reference Synthesis (MIT)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Write a thin Python async wrapper class around `microsoft-agents-m365copilot-beta` for [PORTAL_USE_CASE]:
1. Reuse a single `CopilotClient` + `AzureIdentityAuthenticationProvider` instance across turns (do not re-init per request).
2. Accept `conversation_id` (create new if `None`) and `user_prompt`, appending a compact formatting suffix (`<= 150 words, cite source files`).
3. Return a minimal dict `{ "conversation_id", "answer", "citations" }` stripped of transport metadata.
4. Add a clear docstring noting that the Chat API is read/Q&A-only and does not perform write actions.
```
