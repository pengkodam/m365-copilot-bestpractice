---
title: Python & Pro-Dev Samples Catalog
description: Curated directory of verified Microsoft 365 Copilot Python, MCP, and Declarative Agent codebases from microsoft/Agents-for-python, pnp/copilot-pro-dev-samples, and microsoft/copilot-camp.
---

This catalog maps directly to open-source MIT-licensed repositories you can clone and run locally. Every entry targets **Microsoft 365 Copilot** extensibility (Declarative Agents, API Plugins, MCP Servers, or Custom Engine Agents)—not IDE coding assistants.

---

## 1. Python Samples in `pnp/copilot-pro-dev-samples` (`10` Verified Samples)

We indexed `98` pro-dev samples from [`pnp/copilot-pro-dev-samples`](https://github.com/pnp/copilot-pro-dev-samples) (commit `4a96495`, MIT License) and imported `47` deduplicated Declarative Agent instruction sets into our [Interactive Prompt Explorer](../../prompts/). Below are all `10` Python implementations in that catalog:

| Sample Slug | Architecture | Key Python / M365 Pattern |
| :--- | :--- | :--- |
| [`cea-techpulse-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/cea-techpulse-python) | Custom Engine Agent + **MCP** | Python M365 Agents SDK + Model Context Protocol real-time tech news tools |
| [`da-adaptive-card-dialog-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-adaptive-card-dialog-python) | Declarative Agent + API Plugin | Python backend driving interactive Adaptive Card dialogs |
| [`da-adaptive-card-inline-edit-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-adaptive-card-inline-edit-python) | Declarative Agent + API Plugin | Adaptive Cards v1.5 `Action.Execute` stateful inline record editing via Python Azure Functions |
| [`da-repairs-oauth-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-repairs-oauth-python) | Declarative Agent + OAuth Plugin | OAuth-secured Python API backend |
| [`da-repairs-oauth-validated-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-repairs-oauth-validated-python) | Declarative Agent + `PyJWT` OAuth | Custom bearer token validation in Python with `PyJWT` instead of relying only on Easy Auth |
| [`da-ristorante-api-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-ristorante-api-python) | Declarative Agent + API Plugin | Multi-step ordering workflow backed by Python Azure Functions |
| [`da-snowwizard-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-snowwizard-python) | Declarative Agent + API Plugin | Python-backed snow/domain lookup agent |
| [`da-trey-research-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-trey-research-python) | Declarative Agent + API Plugin | Classic enterprise consulting/project lookup sample in Python |
| [`da-trey-research-auth-python`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-trey-research-auth-python) | Declarative Agent + Entra Auth | Authenticated Python Trey Research backend |
| [`mcs-finance-statement-agent`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/mcs-finance-statement-agent) | Copilot Studio + Python | Financial statement analysis workflow integrating Python |

*(Plus MCP reference samples in the same repo such as [`da-sharepoint-data-manager`](https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-sharepoint-data-manager) for SharePoint/OneDrive management with MCP.)*

---

## 2. Official Python SDK Samples (`microsoft/Agents-for-python`)

| Sample Path | Pattern Demonstrated |
| :--- | :--- |
| `samples/python/quickstart` | Minimal `AgentApplication` + hosting skeleton |
| `samples/python/auto-signin` | OAuth sign-in flow against Microsoft Graph |
| `samples/python/obo-authorization` | On-Behalf-Of (OBO) flow calling Copilot Studio / Graph as the signed-in user |
| `samples/python/azureai-streaming` | Streaming response chunks back to M365 Copilot / Teams |
| `samples/python/copilotstudio-client` | Console / service client invoking a Copilot Studio agent via `CopilotClient` |
| `samples/python/copilotstudio-skill` | Exposing/consuming Python skills from Copilot Studio |
| `samples/python/semantic-kernel-multiturn` | Multi-turn orchestration using Semantic Kernel |
| `samples/python/agent-framework` & `otel` | Multi-agent orchestration + OpenTelemetry tracing & metrics |

---

## 3. Guided Hands-On Labs (`microsoft/copilot-camp`)

Use **[microsoft/copilot-camp](https://github.com/microsoft/copilot-camp)** for structured labs on Declarative Agents, TypeSpec API plugins, OAuth/API-key auth, MCP servers, MCP Apps (interactive UI widgets inside Copilot chat), and Custom Engine Agents.
