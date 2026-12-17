---
title: Python Ecosystem Overview
description: Complete decision map of Microsoft 365 Copilot offerings for Python programmers — Agents SDK, Retrieval API, Excel =PY(), Analyst, and FastAPI/FastMCP plugins.
---

Python programmers have five distinct surfaces in the **Microsoft 365 Copilot** ecosystem. Following the [Ponytail Minimum-Footprint Ladder](../../token-optimization/ponytail-for-m365/), start with the lightest surface that fits your requirements before standing up custom Azure hosting.

## Python-First Decision Matrix

| Need | Best M365 Python Surface | Official Packages / Feature | Hosting Needed |
| :--- | :--- | :--- | :--- |
| Ad-hoc pandas cleanup, anomaly detection, or charts on tabular data | **Copilot in Excel with Python** | Built-in `=PY()` (`pandas`, `matplotlib`, `seaborn`) | None (runs in Microsoft Excel cloud sandbox) |
| Multi-step exploratory analysis on CSV/XLSX with exposed Python code | **Analyst Reasoning Agent** | M365 Copilot **Analyst** agent | None (M365 Copilot license) |
| Ground your own Python app or LangGraph/Agent Framework bot in SharePoint/OneDrive | **M365 Copilot Retrieval API** | `microsoft-agents-m365copilot` / `-beta` | Your Python service + Entra ID auth |
| Expose an internal Python API or MCP tool to M365 Copilot users | **Declarative Agent + API Plugin / MCP** | `FastAPI` or `FastMCP` + OpenAPI/MCP manifest | Lightweight container / Azure Container Apps |
| Full-control custom LLM engine published to Teams, M365 Copilot & Copilot Studio | **Microsoft 365 Agents SDK for Python** | `microsoft-agents-hosting-aiohttp`, `microsoft-agents-authentication-msal`, `microsoft-agents-copilotstudio-client` | Full Python web service (aiohttp / FastAPI) |

---

## Architecture Rule of Thumb

1. **Data in a workbook or CSV?** Stay inside **Excel `=PY()`** or **Analyst**—zero API plumbing, zero Entra app registrations.
2. **Need M365 Copilot's UI, permissions, and Graph security boundary, plus one custom tool?** Build a **Declarative Agent** backed by a lean **Python FastAPI or FastMCP** endpoint rather than re-implementing chat hosting.
3. **Need custom model routing, multi-turn workflow state, or external channels?** Use **`microsoft/Agents-for-python`** paired with **`microsoft/Agents-M365Copilot`** (Retrieval API) so you keep M365 permission-trimmed grounding without indexing SharePoint yourself.

## Guides in This Section

- [M365 Agents SDK for Python](../agents-sdk/) — `AgentApplication`, `aiohttp`/`FastAPI` hosting, MSAL/OBO auth, streaming & `CopilotStudioClient`
- [M365 Copilot Retrieval API](../retrieval-api/) — Grounding external Python apps via `microsoft-agents-m365copilot`
- [M365 Copilot APIs (Chat, Retrieval & Search)](../copilot-apis-chat-search/) — Comparing GA Retrieval vs. Preview Chat & Search APIs
- [Code Interpreter & Agent Skills (`SKILL.md`)](../code-interpreter-and-skills/) — Managed Python sandbox & progressive-disclosure skills
- [Excel Python (`=PY()`) & Analyst](../excel-and-analyst/) — Vectorized data workflows and verifying Analyst-generated code
- [Python FastAPI & FastMCP Plugins](../mcp-and-api-plugins/) — Lean OpenAPI/MCP payloads, `PyJWT` OAuth, TypeSpec & MCP Apps
- [Python & Pro-Dev Samples Catalog](../samples-catalog/) — Curated map of `microsoft/Agents-for-python`, `pnp/copilot-pro-dev-samples` & `copilot-camp`
