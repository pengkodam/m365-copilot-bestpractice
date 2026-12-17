---
title: "Agents SDK (Python): OBO Auth & CopilotStudioClient Wiring"
summary: "Generate clean Python OBO / MSAL token-acquisition and CopilotStudioClient wiring using current microsoft_agents underscore imports."
app: "copilot-studio-sdk"
focus:
  - "python-data"
  - "governance"
license_tier: "custom-engine-azure"
task_type: "build-agent"
graph_sources: []
prerequisites:
  - "Python project using `microsoft-agents-authentication-msal` and `microsoft-agents-copilotstudio-client`"
  - "Entra ID app registration configured with OBO / Power Platform API permissions"
gces:
  goal: "Scaffold valid MSAL + CopilotStudioClient Python code using current underscore imports."
  context: "Older snippets use deprecated `microsoft.agents` dot imports and omit error handling."
  expectations: "Async Python function <= 40 lines using `microsoft_agents.*` imports and env var config."
  source: "Target environment `[ENV_VAR_PREFIX]` and Copilot Studio schema `[AGENT_SCHEMA_NAME]`."
source_type: "microsoft-official"
source_url: "https://github.com/microsoft/Agents-for-python"
source_license: "Reference Synthesis (MIT)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Write a minimal async Python client using `microsoft_agents.copilotstudio.client` (note underscore package path, NOT `microsoft.agents`) to invoke Copilot Studio agent `[AGENT_SCHEMA_NAME]`.

Requirements:
1. Acquire delegated/OBO token via MSAL using env vars `[TENANT_ID_ENV]` and `[CLIENT_ID_ENV]`—never hardcode secrets.
2. Configure `ConnectionSettings` with `environment_id`, `agent_identifier`, `PowerPlatformCloud.PROD`, and `AgentType.PUBLISHED`.
3. Wrap the call with explicit timeout and auth-failure error handling.
4. Keep the snippet under 40 lines; omit unused boilerplate.
```
