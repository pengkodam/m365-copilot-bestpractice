---
title: M365 Copilot APIs (Chat, Retrieval & Search)
description: Complete Python comparison and implementation guide for Microsoft 365 Copilot Retrieval API (GA), Chat API (Preview), and Search API (Preview) via microsoft-agents-m365copilot.
---

Beyond hosting a custom bot, Microsoft exposes three native **Microsoft 365 Copilot APIs** so Python backends can consume M365 enterprise grounding without building or syncing external vector databases.

All three share the official Python client repository [`microsoft/Agents-M365Copilot`](https://github.com/microsoft/Agents-M365Copilot):

```bash
# Stable v1.0 endpoint (Retrieval API)
pip install microsoft-agents-m365copilot azure-identity

# Beta endpoint (Chat API & Search API previews)
pip install microsoft-agents-m365copilot-beta azure-identity
```

---

## Choosing the Right M365 Copilot API

| API | Status | What It Returns | Best Programmer Use Case | Important Limits / Scope |
| :--- | :--- | :--- | :--- | :--- |
| **Retrieval API** | **GA** | Permission-trimmed text extracts, tables & metadata from SharePoint, OneDrive & Graph Connectors | Grounding your own Python LLM / LangGraph / Agent Framework pipeline | Read-only RAG retrieval; honors delegated user permissions |
| **Chat API** | **Preview** | Full multi-turn Copilot conversational answers grounded in enterprise Graph + optional Web | Embedding M365 Copilot Q&A directly inside internal Python portals or workflows | **Q&A only** — does not execute side-effect actions (sending mail, creating files) |
| **Search API** | **Preview** | Ranked hybrid search results (semantic + lexical) across OneDrive for work or school | Fast natural-language document discovery without running full answer generation | Scoped to OneDrive for work or school content |

---

## 1. Retrieval API (GA) — Minimal RAG Grounding

Use the Retrieval API when *you* own the prompt, model choice, and Ponytail token shaping—and only want Microsoft 365 to supply permission-trimmed grounding chunks. See our dedicated [Retrieval API Guide](../retrieval-api/) for KQL `filter_expression` tuning and field projection.

---

## 2. Chat API (Preview) — Managed Multi-Turn Q&A

When you want M365 Copilot's built-in enterprise search + web synthesis without managing your own LLM prompt loop or chunk ranker, use the **Chat API** (`microsoft-agents-m365copilot-beta`):

- **Zero Data Egress:** Grounded content remains inside the Microsoft 365 trust boundary.
- **No Vector DB Ops:** Automatically leverages Microsoft Graph permissions and semantic indexing.
- **Boundary Awareness:** Because the Chat API is strictly conversational/analytical (no write/action side effects), pair it with a Declarative Agent + API Plugin or Python workflow if your app needs to mutate external systems.

---

## 3. Search API (Preview) — Hybrid OneDrive Lookup

When an internal Python CLI or dashboard simply needs ranked links and snippets from a user's OneDrive without paying LLM generation latency:

- Combines **lexical matching** (exact error codes, RFC numbers, function names) with **semantic similarity**.
- **Ponytail rule:** Use the Search API instead of Chat API whenever users just need *which document contains X*—faster response, zero synthesis bloat.

---

## Client Hygiene & Token Discipline

1. **Pin stable vs. beta cleanly:** Keep production Retrieval calls on `microsoft-agents-m365copilot` (`v1.0`) and isolate Chat/Search previews behind a thin adapter module using `microsoft-agents-m365copilot-beta` so preview schema changes don't ripple through your codebase.
2. **Reuse `CopilotClient` & `TokenCredential`:** Instantiate once per FastAPI/aiohttp app lifecycle rather than re-authenticating on every request.
3. **Log request latency and extract counts:** Track how many `extracts` your Retrieval calls actually pass downstream—capping `maximum_number_of_results=5` regularly cuts downstream LLM input tokens by 50–70% with higher citation precision.
