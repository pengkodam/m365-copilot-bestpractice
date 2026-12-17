---
title: M365 Agents SDK for Python
description: Building multi-channel custom engine agents for Microsoft 365, Teams, and Copilot Studio using microsoft/Agents-for-python.
---

When a Declarative Agent is too constrained—for example, you need custom model routing, stateful multi-agent orchestration, streaming LLM responses, or custom OBO/OAuth flows—use the **[Microsoft 365 Agents SDK for Python](https://github.com/microsoft/Agents-for-python)**.

## Modular PyPI Packages

Install only the slices your service needs:

```bash
# Core + hosting (choose aiohttp or FastAPI)
pip install microsoft-agents-activity \
            microsoft-agents-hosting-core \
            microsoft-agents-hosting-aiohttp \
            microsoft-agents-hosting-fastapi

# Auth, Copilot Studio client & state storage
pip install microsoft-agents-authentication-msal \
            microsoft-agents-copilotstudio-client \
            microsoft-agents-storage-blob \
            microsoft-agents-storage-cosmos
```

| Package | Responsibility |
| :--- | :--- |
| `microsoft-agents-activity` | Typed `Activity` schema for messages, adaptive cards, streaming chunks, and channel events |
| `microsoft-agents-hosting-core` | `AgentApplication` routing, turn context, and state abstractions |
| `microsoft-agents-hosting-aiohttp` / `-fastapi` | Async HTTP adapters & `CloudAdapter` middleware for `/api/messages` |
| `microsoft-agents-authentication-msal` | Entra ID token acquisition, Auto Sign-In, and On-Behalf-Of (OBO) flows via MSAL |
| `microsoft-agents-copilotstudio-client` | Direct Python client integration with published Copilot Studio agents |
| `microsoft-agents-storage-blob` / `-cosmos` | Persistent conversation/user state backends for production scaling |

:::caution
**Underscore import migration:** Current `microsoft/Agents-for-python` releases migrated imports from dot notation (`microsoft.agents`) to underscore notation (`microsoft_agents`), e.g. `from microsoft_agents.activity import Activity`. Older blog posts showing `microsoft.agents.*` will fail with `ModuleNotFoundError`.
:::

---

## 1. Minimal `AgentApplication` Hosting Skeleton

```python
from aiohttp import web
from microsoft_agents.hosting.core import AgentApplication, TurnContext, TurnState
from microsoft_agents.hosting.aiohttp import CloudAdapter, start_agent_process

AGENT_APP = AgentApplication()


@AGENT_APP.activity("message")
async def on_message(context: TurnContext, state: TurnState) -> None:
    user_text = (context.activity.text or "").strip()
    if not user_text:
        return

    # Route to your Retrieval API / LLM pipeline here
    reply = await run_minimal_pipeline(user_text)
    await context.send_activity(reply)


async def messages(req: web.Request) -> web.Response:
    return await start_agent_process(req, AGENT_APP, req.app["adapter"])


app = web.Application()
app["adapter"] = CloudAdapter()
app.router.add_post("/api/messages", messages)
```

---

## 2. Calling Copilot Studio from Python (`CopilotStudioClient`)

Use `microsoft-agents-copilotstudio-client` (with MSAL token acquisition) when a Python service or Agent Framework orchestrator delegates specialized workflows to a published Copilot Studio agent:

```python
import asyncio
import os
from agent_framework.microsoft import CopilotStudioAgent, acquire_token
from microsoft_agents.copilotstudio.client import (
    AgentType,
    ConnectionSettings,
    CopilotClient,
    PowerPlatformCloud,
)


async def query_copilot_studio(prompt: str) -> str:
    token = acquire_token(
        client_id=os.environ["COPILOTSTUDIOAGENT__AGENTAPPID"],
        tenant_id=os.environ["COPILOTSTUDIOAGENT__TENANTID"],
    )
    settings = ConnectionSettings(
        environment_id=os.environ["COPILOTSTUDIOAGENT__ENVIRONMENTID"],
        agent_identifier=os.environ["COPILOTSTUDIOAGENT__SCHEMANAME"],
        cloud=PowerPlatformCloud.PROD,
        copilot_agent_type=AgentType.PUBLISHED,
    )
    client = CopilotClient(settings=settings, token=token)
    agent = CopilotStudioAgent(client=client)
    return str(await agent.run(prompt))
```

---

## 3. Official Reference Patterns in `microsoft/Agents-for-python`

| Sample Folder | Pattern Covered |
| :--- | :--- |
| `quickstart` | Baseline Python `AgentApplication` host |
| `auto-signin` | OAuth sign-in against Microsoft Graph |
| `obo-authorization` | On-Behalf-Of (OBO) token exchange to call Copilot Studio / Graph securely as the signed-in user |
| `azureai-streaming` | Streaming response chunks back into M365 / Teams chat to slash perceived latency |
| `copilotstudio-client` / `-skill` | Consuming or exposing skills between Python and Copilot Studio |
| `agent-framework` & `otel` | OpenTelemetry tracing & metrics dashboards (e.g., Aspire) for token/latency observability |

---

## Python Engineering Best Practices

1. **Cap state payloads:** Persist compact structured state (session IDs, active project/site, short rolling summary) in Blob/Cosmos rather than storing unbounded verbatim transcript arrays.
2. **Pair with the Retrieval API, not DIY SharePoint crawlers:** Call [`microsoft-agents-m365copilot`](../retrieval-api/) to retrieve permission-trimmed extracts directly from M365 instead of syncing SharePoint into a separate vector DB.
3. **Keep Adaptive Cards compact:** When returning rich cards to Teams/M365 Copilot, limit tables/facts to the top 5–8 items and link out for full logs.
4. **Instrument token & latency budgets via `otel`:** Use the SDK's OpenTelemetry pattern to catch prompt-length regressions early.
