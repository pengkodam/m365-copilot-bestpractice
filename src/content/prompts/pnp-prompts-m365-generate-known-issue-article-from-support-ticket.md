---
title: "Generate a known issues article from a closed support ticket"
summary: "Generate a known issues article from a closed support ticket attached in PDF."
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
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-generate-known-issue-article-from-support-ticket"
source_license: "MIT"
source_authors:
  - "Guillermo Bas"
last_verified: "2024-10-25"
---

```text
I'm creating a new known issue article for our support knowledge management system that offers solutions to issues that already happened to our customers and have been solved sucessfully providing instructions. 
Use the attached conversation between the customer and our customer success team to write the article about the issue solved in the attached ticket. The article content must not mention any individuals or company names and should remain fully anonymized. 
The article structure should contain at least the following sections: 
- Brief description of the issue and context where relevant. 
- Solution provided, very brief without adding any verbose added to what was actually provided. Please double check there aren't any names or references to company names included in the resulting article.
Attachment: Support ticket print to PDF.pdf

### Descriptionℹ️

Generate a known issues article from a closed support ticket attached in PDF.
```
