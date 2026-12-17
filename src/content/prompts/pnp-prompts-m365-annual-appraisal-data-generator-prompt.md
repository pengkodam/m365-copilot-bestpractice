---
title: "Annual Appraisal Data Extractor Prompt"
summary: "Generates appraisal-ready employee remarks by summarizing key activities and value adds across defined work categories."
app: "copilot-chat-work"
focus:
  - "token-optimization"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "summarize"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-annual-appraisal-data-generator-prompt"
source_license: "MIT"
source_authors:
  - "Saurabh Agrawal"
last_verified: "2025-08-27"
---

```text
I need to prepare inputs for my [annual] performance appraisal. Please analyze my emails, Teams chats, and files from [Start Date] to [End date].

From this data, identify and summarize the key activities, contributions, and value additions I have made that align with the goals/objectives of the categories below.

Present the output in a tabular format with the following columns:

Work Category, Description (Goals/Objectives), Employee Remarks (Summarized activities & value adds in first-person, concise and impact-oriented)

Here are the work categories:

Sample Work Category 1: [Strategic Project Delivery], 
Description: [Insert goals/objectives details], 
Employee Remarks: [To be generated]

Sample Work Category 2: [Growth], 
Description: [Insert goals/objectives details], 
Employee Remarks: [To be generated]

Sample Work Category 3: [People], 
Description: [Insert goals/objectives details], 
Employee Remarks: [To be generated].
```
