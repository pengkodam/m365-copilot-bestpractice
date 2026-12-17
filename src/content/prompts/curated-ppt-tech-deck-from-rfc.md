---
title: "PowerPoint: Build Engineering Review Deck from Word RFC"
summary: "Generate a concise architecture or quarterly tech-review PowerPoint deck from a Word RFC while keeping slides sparse and scannable."
app: "powerpoint"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources:
  - "/file"
prerequisites:
  - "Start from an approved company-branded `.pptx` template in PowerPoint"
  - "Structure `/[RFC_WORD_DOC]` with clear Heading 1 / Heading 2 sections first for clean slide mapping"
gces:
  goal: "Create an 8-slide engineering review deck from a Word RFC."
  context: "Raw RFCs make walls-of-text slides unless bullet density is strictly capped."
  expectations: "Max 8 slides, <= 35 words per slide body, move technical depth into Speaker Notes."
  source: "/[RFC_WORD_DOC]"
source_type: "microsoft-official"
source_url: "https://support.microsoft.com/en-us/office/create-a-presentation-from-a-file-with-copilot-in-powerpoint-bc8786d5-9c12-43ba-b40d-ebaa338181f4"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Create a presentation from /[RFC_WORD_DOC] using this slide template.

Strict slide-density rules:
- Generate at most 8 slides: Title, Problem & SLOs, Architecture Overview, Key Tradeoffs, Security/Governance, Rollout Plan, Cost/Token Impact, Open Decisions.
- Max 4 bullets per slide, <= 10 words per bullet—zero full paragraphs on slides.
- Place technical nuance, metrics, and edge cases into the **Speaker Notes** for each slide.
```
