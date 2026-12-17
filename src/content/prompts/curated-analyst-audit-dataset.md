---
title: "Analyst Agent: Audit Messy Dataset & Show Python Verification"
summary: "Force Microsoft 365 Copilot's Analyst reasoning agent to surface data-quality assumptions and expose its Python verification code."
app: "analyst"
focus:
  - "python-data"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources:
  - "/file"
prerequisites:
  - "Microsoft 365 Copilot license with Analyst reasoning agent"
  - "Attach or reference `/[DATA_FILENAME]` (CSV or XLSX)"
gces:
  goal: "Audit dataset quality and answer an analytical question with verifiable Python logic."
  context: "Analyst runs multi-step chain-of-thought and Python execution; unverified coercions can silently skew metrics."
  expectations: "Compact audit table (nulls, duplicates, date range), key findings, and exact Python logic summary."
  source: "/[DATA_FILENAME]"
source_type: "microsoft-official"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-analyst-in-microsoft-365-copilot-3c1a2d9c-0c4d-4c88-a0c9-2c7e09f4a841"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Analyze /[DATA_FILENAME] to answer: [BUSINESS_OR_ENGINEERING_QUESTION].

Mandatory verification workflow:
1. Run an initial Python data-quality check and print a compact Markdown table reporting: row count, duplicate key count on `[KEY_COL]`, null count per column, and min/max of `[DATE_COL]`.
2. Explicitly list any rows dropped, imputed, or type-coerced before computing the answer.
3. Answer the question in <= 5 bullets with exact numbers and units.
4. Expose the core pandas aggregation snippet you ran so I can audit the calculation.

If required columns are missing, stop and report `MISSING_COLUMNS` instead of guessing.
```
