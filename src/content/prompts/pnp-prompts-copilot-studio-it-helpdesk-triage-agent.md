---
title: "IT Helpdesk Triage Agent"
summary: "Copilot Studio agent that guides employees through self-service IT troubleshooting by device type and issue, escalating with a ticket summary if unresolved."
app: "copilot-studio-sdk"
focus:
  - "engineering-workflow"
license_tier: "copilot-chat-metered"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Access to Microsoft Copilot Studio with licensing appropriate for your deployment"
  - "Approved troubleshooting guidance and an agreed IT support service-level target"
  - "ServiceNow, Dataverse, or a SharePoint list for ticket storage"
  - "Permission to publish the agent to Microsoft Teams"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/copilot-studio-it-helpdesk-triage-agent"
source_license: "MIT"
source_authors:
  - "OwnOptic"
last_verified: "2026-10-26"
---

```text
Create an agent that helps employees troubleshoot common IT issues. Start by asking what type of device they are using, choosing from: Laptop, Desktop, Mobile Phone, or Tablet. Then ask them to select their issue from a list: Cannot connect to WiFi, VPN not working, Password reset needed, Printer not found, Software installation request, or Other. Based on their selection, guide them through three troubleshooting steps specific to that issue and device combination. After each step, ask if the issue is resolved. If resolved, end the conversation with a satisfaction confirmation. If not resolved after all three steps, collect the employee's full name and employee ID, create a support ticket summary, and confirm that the IT team will follow up within 4 business hours.
```
