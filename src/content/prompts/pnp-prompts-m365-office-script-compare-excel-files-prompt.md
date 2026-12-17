---
title: "Office Script to Compare Excel Files"
summary: "Prompt to generate an Office Script Prompt to compare two Excel files and generate a comparison report."
app: "excel-python"
focus:
  - "python-data"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-office-script-compare-excel-files-prompt"
source_license: "MIT"
source_authors:
  - "Arcee Gomes"
last_verified: "2024-10-31"
---

```text
Help me with the Office Script to compare the current Excel file uploaded with the previous Excel file in a SharePoint Document Library and generate a tabular report of the differences both the Excel.<br/>
The report should contain Status "Added, Updated or Deleted" depending on the type of change.<br/>
The office script should be able to process Excel file with more than 10,000 rows.<br/> 
The office script will be called by a Power Automate trigger based Flow on the SharePoint Library.<br/>

### Description ℹ️

Compare two Excel Files using Office Script and generate a comparison report using Copilot.
```
