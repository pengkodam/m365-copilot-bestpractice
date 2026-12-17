---
title: "Multilanguage Quiz in Microsoft Forms"
summary: "Create multilingual quizzes using Microsoft Forms and Microsoft 365 Copilot"
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "A Microsoft 365 license with access to Microsoft Forms"
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-multilanguage-quiz"
source_license: "MIT"
source_authors:
  - "Michał Ziemba"
last_verified: "2025-04-17"
---

```text
Create a multilingual quiz in Microsoft Forms based on the parameters below:

- **Title**: Include all language versions separated by [separator].  
- **Description**: Use [separator] as a language divider.  
- **Questions**: Write the main question in the first language; provide translations in the subtitle, separated by [separator].  
- **Answers**: Provide each answer option in all selected languages, separated by [separator]. If an answer is universal (e.g., numbers, mathematical or scientific formulas, units of measurement, symbols and special characters, proper nouns, chemical elements or symbols, common acronyms or initialisms, dates or years), include it only once without translation.  
- **Explanations**: For each correct answer, include a short explanation in all languages, separated by [separator].

**Parameters:**

- **Topic**:  
- **Languages**: English, Polish  
- **Number of questions**: 3  
- **Difficulty**: simple  
- **Quiz type**: Choose what suits you best for this topic  
- **Separator**: 🌐
```
