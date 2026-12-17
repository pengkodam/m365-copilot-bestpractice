---
title: "List meeting invitees for a meeting distinguishing internal and external invitees"
summary: "Ask copilot to list the invitees for a meeting and distinguish between internal and external invitees"
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-meeting-details-invitee-list"
source_license: "MIT"
source_authors:
  - "Arjun Menon"
last_verified: "2024-05-02"
---

```text
Show me the list of attendees for the meeting [meetingname]. Show me the list in a table with Name, Organization Name from the email domain, Is External
If the user is External, show it as 🌍. If the user is internal, show as 🏠.
Following should be the name of the columns.
Name, Organization, User Type
```
