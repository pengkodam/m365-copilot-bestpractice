---
title: M365 Copilot Retrieval API (Python)
description: Grounding Python applications in permission-trimmed SharePoint, OneDrive, and Graph Connector extracts using microsoft-agents-m365copilot.
---

The **[Microsoft 365 Copilot Retrieval API](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/ai-services/retrieval/copilotroot-retrieval)** lets Python developers pull semantic, permission-trimmed text extracts from SharePoint, OneDrive, and Microsoft 365 Copilot connectors—without building or maintaining a separate RAG ingestion pipeline.

Official Python client packages live in [`microsoft/Agents-M365Copilot`](https://github.com/microsoft/Agents-M365Copilot).

## Installation

```bash
# Stable v1.0 endpoint
pip install microsoft-agents-m365copilot azure-identity

# Optional beta endpoint
pip install microsoft-agents-m365copilot-beta
```

*(Both depend on `microsoft-agents-m365copilot-core` for authentication and payload handling.)*

---

## Token-Disciplined Retrieval Pattern

Unscoped retrieval queries return noisy chunks from unrelated SharePoint sites and inflate downstream LLM costs. Apply three rules on every call:

1. **Always set a `filter_expression`:** Scope by `Path:"https://contoso.sharepoint.com/sites/engineering"` or `FileType:docx` / `Author:...` using KQL.
2. **Keep `maximum_number_of_results` tight:** Start at `5`–`8` instead of requesting `25` by default.
3. **Project only `webUrl`, `title`, and `extracts`:** Strip unused transport fields before passing context to your LLM prompt.

```python
import asyncio
from azure.identity.aio import ClientSecretCredential  # or InteractiveBrowserCredential / DeviceCodeCredential
from kiota_authentication_azure.azure_identity_authentication_provider import (
    AzureIdentityAuthenticationProvider,
)
from microsoft_agents_m365copilot.copilot_client import CopilotClient
from microsoft_agents_m365copilot.copilot.retrieval.retrieval_post_request_body import (
    RetrievalPostRequestBody,
)
from microsoft_agents_m365copilot.models.retrieval_data_source import RetrievalDataSource


async def retrieve_engineering_extracts(
    client: CopilotClient,
    query_text: str,
    site_url: str,
    max_results: int = 5,
) -> list[dict]:
    body = RetrievalPostRequestBody(
        query_string=query_text,
        data_source=RetrievalDataSource.SharePoint,
        filter_expression=f'Path:"{site_url}"',
        maximum_number_of_results=max_results,
    )
    resp = await client.copilot.retrieval.post(body=body)
    hits = resp.retrieval_hits or []

    # Ponytail rule: return only minimal fields needed by downstream prompt
    return [
        {
            "title": (h.resource_metadata or {}).get("title", "Untitled"),
            "url": h.web_url,
            "extracts": [e.text for e in (h.extracts or []) if e.text],
        }
        for h in hits
    ]
```

:::note
The Retrieval API enforces **delegated user permissions**—a user only receives extracts from documents they are authorized to read in Microsoft 365. Verify your Entra ID app registration has the required `Files.Read.All` / `Sites.Read.All` delegated scopes as documented in Microsoft Learn.
:::
