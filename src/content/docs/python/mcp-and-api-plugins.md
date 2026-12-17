---
title: Python FastAPI & FastMCP Plugins
description: Building token-efficient Python API plugins, FastMCP servers, PyJWT OAuth validation, TypeSpec specs, and federated MCP Graph Connectors for Microsoft 365 Copilot.
---

If your data lives in a live database, telemetry backend, or internal microservice (rather than SharePoint), connect a **Declarative Agent** to a thin **Python FastAPI** (OpenAPI API plugin) or **FastMCP** (Model Context Protocol) server.

Following the [Ponytail principle](../../token-optimization/ponytail-for-m365/), your API layer is where **most hidden token waste occurs**—not in the user prompt, but in bloated OpenAPI/MCP descriptions and unfiltered JSON responses.

---

## Three Rules for Token-Light Python Plugins

1. **Keep tool & operation summaries `<= 12` words:** The M365 Copilot orchestrator loads every enabled action's summary, description, and parameter schema into its planning context.
2. **Project responses to 4–6 flat fields:** Never return raw SQLAlchemy/ORM models with 35 internal keys (`created_by_guid`, `raw_blob`, `audit_history`).
3. **Enforce default pagination caps (`le=25`):** Prevent runaway list responses from flooding orchestrator context or triggering truncation retries.

---

## Pattern A: Lean FastAPI Endpoint (OpenAPI Plugin)

```python
from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="Incident Lookup Plugin", version="1.0.0")


class IncidentSummary(BaseModel):
    id: str
    service: str
    severity: str
    status: str
    owner: str
    updated_utc: str


@app.get(
    "/incidents",
    summary="List recent incidents for a service",
    response_model=list[IncidentSummary],
)
async def list_incidents(
    service: str = Query(..., description="Exact service slug, e.g. auth-api"),
    limit: int = Query(10, ge=1, le=25, description="Max rows returned (default 10)"),
) -> list[IncidentSummary]:
    # Query backend and map strictly to IncidentSummary fields
    return []
```

---

## Pattern B: Lean FastMCP Tool (MCP Server)

When exposing tools via **Model Context Protocol (MCP)** for M365 Declarative Agents or Copilot Studio, apply the exact same projection and bound discipline:

```python
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

mcp = FastMCP("incident-tools")


class IncidentRow(BaseModel):
    id: str
    severity: str
    status: str
    owner: str


@mcp.tool()
def get_open_incidents(service: str, limit: int = 10) -> list[dict]:
    """Return up to 25 open P0-P2 incidents for a service."""
    capped = max(1, min(limit, 25))
    # Fetch from backend and project strictly to IncidentRow fields
    rows: list[IncidentRow] = []
    return [r.model_dump() for r in rows[:capped]]
```

---

## OAuth Security, TypeSpec & MCP Apps

- **Custom OAuth Validation with `PyJWT`:** When hosting Python API plugins (for example on Azure Functions or Container Apps) without relying solely on Easy Auth, validate Entra ID / OAuth bearer tokens directly in Python using `PyJWT` (demonstrated in `pnp/copilot-pro-dev-samples`).
- **TypeSpec for Microsoft 365 Copilot:** For teams maintaining multiple plugins, **TypeSpec** lets you author strongly typed API + Declarative Agent definitions in one place and emit pruned OpenAPI specs automatically.
- **MCP Apps:** M365 Copilot also supports **MCP Apps**, allowing MCP tools to render interactive sandboxed HTML/UI widgets (such as React / Fluent UI views) inline in Copilot chat instead of dumping massive Markdown tables.

---

## Synced vs. Federated (MCP) Graph Connectors

| Connector Model | How Data Is Accessed | Best Fit |
| :--- | :--- | :--- |
| **Synced Graph Connector** | Periodically ingests external docs/records into Microsoft Graph | Static knowledge bases, runbooks, wikis |
| **Federated Connector (MCP-based)** | Queries external system dynamically in real time via MCP with zero Graph duplication | Rapidly changing ticket queues, telemetry, or tightly regulated data that cannot leave its source store |

---

## Related Guides & Samples

- Audit your OpenAPI schema automatically: `python scripts/check_agent_budget.py openapi.json --strict`
- Browse real Python & MCP implementations: [Python & Pro-Dev Samples Catalog](../samples-catalog/)
- Prompt helper: [Prune Python FastAPI / FastMCP Tool Schemas](../../prompts/)
