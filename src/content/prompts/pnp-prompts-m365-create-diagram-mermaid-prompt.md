---
title: "Convert text to diagram with mermaid.js"
summary: "This prompt will ask Copilot to convert text to diagram using mermaid.js."
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Microsoft 365 Copilot license (Work tab)"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-create-diagram-mermaid-prompt"
source_license: "MIT"
source_authors:
  - "Andrew Jolly"
last_verified: "2024-06-20"
---

```text
### first prompt
You're Working with the business to define a business process or a workflow for a content review and approval process, The type of content is what's considered controlled content which needs. You and high degree of scrutiny so that when people are using it they're not using incorrect information which could cause problems downstream the broadly the process is described as the following. Content has a next review date and a last review date and a review. The review. When the next review date is to be set following the previous review an approval at the time of the next review date the process sends a review notification to the person within the department that owns the content or is considered the custodian of the content this person conducts their review and approval if they reject it the flow Updates the items status as review incomplete and leaves the next review date as its was, And the flow ends if it's approved A second review notification is sent to the head of the business area to get their review and approval if they reject then the person who did the first review and approval is sent a notification with the comments from the 2nd review approver, if the second person approves the content then the item is marked as approved the next review date is recalculated based on the review. And updated and a notification is sent to the quality assurance contact with the department.

Using the above information organize this into A set of steps that can be used to describe the content review and approval process.

### second prompt

Using the steps to find in the previous response prepare the process using the syntax for our mermaid.js diagram
```
