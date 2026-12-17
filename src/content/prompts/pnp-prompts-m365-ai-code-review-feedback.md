---
title: "AI-Powered Code Review Feedback Generator"
summary: "This prompt helps developers receive comprehensive, constructive code review feedback on their pull requests or code snippets."
app: "copilot-chat-work"
focus:
  - "governance"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-ai-code-review-feedback"
source_license: "MIT"
source_authors:
  - "Valeras Narbutas"
last_verified: "2024-10-31"
---

```text
Review the following code and provide detailed feedback including:
- Code quality assessment (readability, maintainability, complexity)
- Security vulnerabilities or concerns
- Performance optimization opportunities
- Best practices compliance
- Suggested improvements with code examples
- Overall code rating (1-10)

Format the output with clear sections and prioritize issues by severity (Critical, High, Medium, Low).

Code to review:
{Paste_Your_Code_Here}

Programming language: {Specify_Language}
```
