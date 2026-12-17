---
title: "Generate Release Notes from DevOps email query"
summary: "Generates well formatted Release Notes from a DevOps email query."
app: "outlook"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
  - "Azure DevOps"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-releasenotes-from-devops-email-markdown"
source_license: "MIT"
source_authors:
  - "Guillermo Bas"
last_verified: "2024-06-11"
---

```text
Please generate release notes in Markdown format by using the following email content as source /REFERENCE YOUR EMAIL HERE. You should list Features as H2 in markdown format just using the content of the Title column, then the items that follow to each Feature that are Product Backlog Items should be listed just using the content from the Title, without any modification, one in each line. Items after a Feature that are of the type Bug should be listed just using the ID followed by a space and the Title without any modification to the source content (that is including symbols like : or - and capitalized words). Ignore items with a repeated title even if different type. Ignore data in the columns Assigned To, State and Tags.

### Descriptionℹ️

The English prompt is included above.
```
