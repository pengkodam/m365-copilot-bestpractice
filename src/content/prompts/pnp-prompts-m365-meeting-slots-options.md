---
title: "Generate meeting slot options based on calendar availability"
summary: "Proposes available meeting slots for external teams with timezone conversion"
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources: []
prerequisites:
  - "Microsoft 365 Copilot"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-meeting-slots-options"
source_license: "MIT"
source_authors:
  - "Antanina Druzhkina"
last_verified: "2025-06-15"
---

```text
I need to schedule a 45-minute meeting with an external team.

- External Team Timezone: [externalTeamTimezone]
- External Team Working Hours: [externalTeamWorkingHours] (e.g., 9:00 AM–5:00 PM)
- My Timezone: [currentUserTimezone]
- Meeting Purpose: [meetingTitle]
- Date to Analyze: [meetingDate]

Instructions:

Analyze my calendar for [meetingDate] and propose 2–3 available [meetingDuration] slots.
Avoid slots within 30 minutes of other events.
Skip focus time/tentative blocks if possible.

Generate a draft email with:
- Subject line: "Scheduling: [meetingTitle] on [meetingDate]"
- Body: Friendly tone, proposed times in their timezone, and a call to action.

Output Format:
*"Here’s your availability for [meetingDate]:
- Option 1: [Date], [X:XX AM/PM] – [externalTeamTimezone]
- Option 2: [Date], [X:XX AM/PM] – [externalTeamTimezone]
```
