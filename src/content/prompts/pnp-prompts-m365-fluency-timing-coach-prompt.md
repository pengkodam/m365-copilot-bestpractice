---
title: "Improve Presentation Fluency and Timing for Non-Native English Speakers"
summary: "Ask Copilot to optimize your speaking notes for fluency and add estimated speaking times to help non-native English speakers deliver presentations more effectively"
app: "powerpoint"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "optimize-tokens"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-fluency-timing-coach-prompt"
source_license: "MIT"
source_authors:
  - "Nello D'Andrea"
last_verified: "2024-09-07"
---

```text
**Scenario:**  

I am presenting at a Microsoft Community Call. Below is my presentation script.

**Instructions:**

 
1. **Sentence Optimization:**  

   Simplify and adjust the English sentences for easier articulation. Since [mylanguage] is my mother tongue, optimize the script for smooth pronunciation, taking phonetics into account to enhance fluency.

2. **Speaking Time Indicators:**  

   For each heading (in capital letters), include:

   - Estimated speaking time for the section following the heading (mm:ss).

   - Cumulative "Total Time" from the start of the presentation to that point (mm:ss).  

Do not add additional time for explanations. Use [speed] words per minutes as a speaking rate

3. **Summary of Changes:**  

   Provide a table listing all changes, explaining:

   - Why each change was made.

   - How it improves the script's ease of speaking for a native French speaker.  

   This will allow me to review and learn from the adjustments.


### Description ℹ️

This prompt serves the following purposes:

- **Improves fluency**: Optimizes the speaker's notes for non-native English speakers, making it easier to present with confidence.
- **Adds speaking time**: Provides helpful timing information to guide the speaker through the presentation.
- **Summarizes changes**: Highlights adjustments made to the script, offering learning opportunities for improved speaking skills.
```
