---
title: "This prompt ensures that permissions are dynamically adjusted based on the content's nature"
summary: "Ask copilot to recommend permissions based on the content's nature"
app: "teams"
focus:
  - "governance"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
  - "Meeting to be recorded"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-content-based-permission-recommendations"
source_license: "MIT"
source_authors:
  - "Valeras Narbutas"
last_verified: "2024-09-30"
---

```text
For the document library [Library name] in sharepoint site [site url], analyze document sensitivity and propose permission levels for different groups such as 'Marketing', 'Sales', 'Executives' and 'human resources'. Highlight sensitive documents that need restricted access.
```
