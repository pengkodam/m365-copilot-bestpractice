---
title: "Prune Python FastAPI / FastMCP Tool Schemas for M365 Orchestrator"
summary: "Trim verbose OpenAPI docstrings, nested Pydantic response objects, and unbounded lists so M365 Copilot plugins consume minimal context tokens."
app: "copilot-studio-sdk"
focus:
  - "python-data"
  - "token-optimization"
  - "declarative-agents"
license_tier: "m365-copilot-license"
task_type: "optimize-tokens"
graph_sources: []
prerequisites:
  - "Paste your Python FastAPI route / Pydantic response model or FastMCP `@mcp.tool()` definition"
gces:
  goal: "Minimize OpenAPI/MCP schema and JSON payload token overhead for M365 Copilot plugins."
  context: "Verbose tool descriptions and 30-field ORM dumps bloat orchestrator context and hurt tool selection."
  expectations: "Lean Pydantic response projection, <= 12-word summaries, default `limit` cap, and before/after field count."
  source: "User-supplied `[FASTAPI_OR_FASTMCP_CODE]`."
source_type: "original-curated"
source_url: "https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/overview-api-plugins"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Optimize the Python FastAPI / FastMCP tool definition below for an M365 Copilot Declarative Agent plugin:

1. Shorten tool/endpoint `summary` and `description` strings to <= 12 words while keeping disambiguation cues clear for the orchestrator.
2. Replace raw/nested response models with a flat Pydantic projection containing only the 4–6 fields an LLM actually needs.
3. Add explicit `limit: int = Field(default=10, ge=1, le=25)` pagination bounds on list endpoints so oversized payloads never flood context.
4. Keep auth/validation error handling intact (`HTTPException` / `ToolError`).

Return ONLY the refactored Python snippet and a 3-line summary of estimated token savings.

Code:
[PASTE_FASTAPI_OR_FASTMCP_CODE]
```
