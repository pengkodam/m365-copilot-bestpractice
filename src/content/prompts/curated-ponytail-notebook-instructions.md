---
title: "Copilot Notebook Custom Instructions (Signal-Dense Engineering)"
summary: "Project-level custom instructions for Copilot Notebooks / Workspaces to keep multi-week engineering context terse and strictly cited."
app: "pages-notebooks"
focus:
  - "token-optimization"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "optimize-tokens"
graph_sources:
  - "Copilot Notebook Sources"
prerequisites:
  - "Create a Copilot Notebook and attach only active project specs, Loop Pages, and meeting notes"
  - "Paste into Notebook -> Custom Instructions"
gces:
  goal: "Configure persistent Notebook response behavior for an engineering project."
  context: "Long-lived project Notebooks accumulate dozens of sources; verbose replies dilute key tradeoffs."
  expectations: "Citation-first, terse tables/bullets, explicit conflict flagging between older and newer docs."
  source: "Scoped sources inside the active Copilot Notebook."
source_type: "microsoft-official"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-microsoft-365-copilot-notebooks-7b1f07e4-2c18-4d03-825a-11b40e7a280a"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
## Project Notebook Rules
- Answer strictly from sources attached to this Notebook. Never blend general web assumptions unless explicitly asked.
- When two sources conflict (e.g., an older RFC vs. a newer meeting note), surface the conflict explicitly with file dates rather than silently picking one.
- Format: lead with a 1-sentence direct answer, followed by a compact bullet list or Markdown table (max 20 words per bullet).
- Omit filler ("Based on the documents provided..."). Cite exact document titles inline.
- If the Notebook lacks sufficient evidence, output `GAP IN NOTEBOOK SOURCES: <what is missing>`.
```
