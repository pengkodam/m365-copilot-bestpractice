---
title: "ASP.Net Core MVC Programming"
summary: "Prompt to generate the desired HTML and apply CSS classes conditionally"
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-asp-dot-net-core-mvc-prompt"
source_license: "MIT"
source_authors:
  - "Arcee Gomes"
last_verified: "2024-09-22"
---

```text
Help me with the syntax for repeating the below HTML in .Net Core MVC. 
Each input radio button control should have a unique ID. Use the first letter of each word in the option to generate the ID.
The label control should be associated with the corresponding input radio button control.
The css classes for the parent div should be one of these "col-md-1", "col-md-2" and "col-md-3" depending on the size of the label text.
If the parent div has css class "col-md-1", the innermost div should have class "mb-1" and so on.
The values for each label should come from this list 
N/A
Strongly Agree
Agree
Neither Agree nor Disagree
Disagree
Strongly Disagree

![Prompt query html](./assets/prompt-query-html.jpg)

### Description ℹ️

Create a desired HTML with CSS classes in ASP.Net Core MVC using Copilot.
```
