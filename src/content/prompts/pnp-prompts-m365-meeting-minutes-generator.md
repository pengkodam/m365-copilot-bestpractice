---
title: "Prepare the meeting minutes in the similar and familiar format after the meeting is completed with recordings"
summary: "Ask copilot to generate the meeting mintues for the recorded teams meetings"
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
  - "Meeting to be recorded"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-meeting-minutes-generator"
source_license: "MIT"
source_authors:
  - "Swesh S"
last_verified: "2024-09-22"
---

```text
[meetingname] Prepare a meeting minutes in a tabular format with following sections 
"Meeting title" - get the title from the meeting invite , 
"Attendees" - List all the name of the attendees who participated in the call, 
"Meeting time" - Actual time of the meeting scheduled,
"Meeting duration" - calculate the time in minutes of the actual time taken for the call, 
"Discussion" - summarize the items discussed during the call and list the key insights,
"Action items" - create a sub table with the following columns "no", "action items", "assigned to", "time frame"
```
