---
title: "List upcoming meeting with list of invitees along with RSVP Status"
summary: "Ask Copilot to list the upcoming meetings with the list of invitees and their RSVP status"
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
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-meeting-list-invitees-rsvp"
source_license: "MIT"
source_authors:
  - "Arjun Menon"
last_verified: "2024-05-23"
---

```text
Show me my meetings for this week in table. Table should contain following details. Date, Time, Meeting Details, Initiated by, List of invitees, RSVP Status.
If RSVP Status is NOT Responded, show 🟠. If RSVP Status is Accepted, show 🟢.

If there are conflicts in my calendar for any events, show those events in bold
```
