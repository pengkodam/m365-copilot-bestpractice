---
title: "Change Impact Analysis from Meeting Transcripts"
summary: "A contributed Copilot sample for Change Impact Analysis from Meeting Transcripts."
app: "teams"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources: []
prerequisites:
  - "Microsoft 365 Copilot license"
  - "Teams meeting transcription enabled for meeting prompts"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-change-impacts"
source_license: "MIT"
source_authors:
  - "Delia Zuniga"
last_verified: "2026-02-28"
---

```text
Identify explicit changes to the following areas:
- Processes
- Roles
- Responsibilities
- Systems
- Timelines
- Deliverables

Only include changes that are relevant to implementation.  
Do not infer or speculate. Capture only changes that are explicitly stated or clearly agreed upon.

Present the results in a table with the following columns:  
Change Impact | Type | Details | Current State | Future State

Definitions:
- Change Impact: The name or topic of the change (for example, “Role Reassignment” or “System Integration”)
- Type: One of the following categories — process, role, responsibility, system, timeline, or deliverable

Formatting rules:
- Use markdown formatting for tables only
- Do not use bullet points, headings, or any formatting outside of the table

General rules:
- Ignore irrelevant or personal discussion
- Be conservative, precise, and fact‑based
- If no change impacts are identified, return exactly:  
  “No change impacts identified.”

Run this analysis on the following information:  
[Paste meeting transcript or notes]
```
