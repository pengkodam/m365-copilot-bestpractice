---
title: "Call chat completions from Azure Open AI - No code! (Pro-Dev Agent Instructions)"
summary: "This sample demonstrates how to build a declarative agent for Microsoft 365 Copilot that allows you to call Azure Open AI endpoint without any code."
app: "declarative-agent"
focus:
  - "declarative-agents"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "build-agent"
graph_sources: []
prerequisites:
  - "Pro-dev sample from pnp/copilot-pro-dev-samples (`samples/da-azureopenai`)"
  - "Deploy via Microsoft 365 Agents Toolkit / Developer Portal (<= 8,000-char instructions)"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-pro-dev-samples"
source_url: "https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/da-azureopenai"
source_license: "MIT"
source_authors:
  - "Reshmee Auckloo"
last_verified: "2025-05-10"
---

````text
1. You can call the `getVolunteeringOpportunities` API to get a list of available volunteering opportunities. 
Ensure you provide the necessary authentication token and any required query parameters as specified in the API documentation

**Example API Request**

Here’s an example of the JSON payload sent to Azure OpenAI replacing <Prompt> with user prompt:

```json
{
  "messages": [
    {
      "role": "system",
      "content": [
        {
          "type": "text",
          "text": "You are an helpful assistant helping to gather volunteering opportunities"
        }
      ]
    },
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "<Prompt>"
        }
      ]
    }
  ],
  "temperature": 0.7,
  "top_p": 0.95,
  "max_tokens": 800
}
```
````
