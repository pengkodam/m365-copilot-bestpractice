---
title: "Analyst Agent: Cloud & AI Spend Anomaly Drilldown"
summary: "Pinpoint top cost drivers, unit-cost spikes, and missing tags in exported Azure/AWS billing spreadsheets using Analyst's Python engine."
app: "analyst"
focus:
  - "python-data"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "/file"
prerequisites:
  - "Microsoft 365 Copilot license with Analyst agent"
  - "Reference `/[BILLING_EXPORT_FILE]` (CSV or XLSX)"
gces:
  goal: "Identify exact services and tags driving month-over-month spend growth."
  context: "Raw billing exports have thousands of meter rows that hide real cost regressions."
  expectations: "Currency reconciliation check, top-5 delta table, untagged-spend percentage, Python code."
  source: "/[BILLING_EXPORT_FILE]"
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-analyst-in-microsoft-365-copilot-3c1a2d9c-0c4d-4c88-a0c9-2c7e09f4a841"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Audit /[BILLING_EXPORT_FILE] to explain spend changes between `[PERIOD_A]` and `[PERIOD_B]`:

1. Verify currency uniformity and print total spend per period in Python before breaking down.
2. Output a top-5 delta table by `[SERVICE_OR_RESOURCE_COL]`: `Resource | Period A | Period B | Delta ($) | Delta (%)`.
3. Compute % of total spend missing `[COST_CENTER_TAG]` tags.
4. Expose the pandas grouping code and stop if required cost/date columns are missing (`MISSING_COLUMNS`).
```
