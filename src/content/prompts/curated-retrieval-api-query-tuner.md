---
title: "Retrieval API (Python): Design Tight SharePoint Filter Expressions"
summary: "Craft scoped KQL filterExpression and maximumNumberOfResults payloads for microsoft-agents-m365copilot Retrieval API calls."
app: "copilot-studio-sdk"
focus:
  - "python-data"
  - "token-optimization"
license_tier: "custom-engine-azure"
task_type: "build-agent"
graph_sources:
  - "SharePoint Site"
prerequisites:
  - "Python project using `microsoft-agents-m365copilot` (`RetrievalPostRequestBody`)"
  - "Target SharePoint site URL or path and Entra ID delegated permissions"
gces:
  goal: "Generate minimal, high-precision Retrieval API query parameters in Python."
  context: "Unfiltered Retrieval API calls pull noisy chunks across all accessible SharePoint sites, bloating downstream LLM context."
  expectations: "Exact Python `RetrievalPostRequestBody` snippet with KQL path filter, `maximumNumberOfResults`, and field projection."
  source: "Target SharePoint URL `[SHAREPOINT_SITE_URL]` and query goal `[QUERY_TOPIC]`."
source_type: "microsoft-official"
source_url: "https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/ai-services/retrieval/copilotroot-retrieval"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Write a minimal Python function using `microsoft-agents-m365copilot` to query the M365 Copilot Retrieval API for `[QUERY_TOPIC]`.

Requirements:
1. Target `data_source="sharePoint"` and scope `filter_expression` tightly to `Path:"[SHAREPOINT_SITE_URL]"` plus `[OPTIONAL_FILETYPE_OR_KQL]`.
2. Cap `maximum_number_of_results` at `[MAX_RESULTS_1_TO_25]` (default 5) to minimize downstream LLM context tokens.
3. Project only `webUrl`, `title`, and `extracts` text into a compact list of dicts—drop verbose metadata.
4. Keep code under 35 lines using standard `async/await` and explicit error handling on empty extracts.

Omit setup boilerplate already handled by `CopilotClient` initialization.
```
