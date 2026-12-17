---
title: "Excel =PY(): Vectorized Telemetry Cleanup & Anomaly Flagging"
summary: "Generate clean Python-in-Excel (=PY) pandas code to normalize messy telemetry timestamps, coerce numerics, and flag p99 latency outliers."
app: "excel-python"
focus:
  - "python-data"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "Excel Table"
prerequisites:
  - "Format the raw data range as an Excel Table (Ctrl+T) named [TABLE_NAME]"
  - "Ensure Python in Excel (=PY) and Copilot in Excel are enabled in your workbook"
gces:
  goal: "Produce vectorized pandas code inside Excel (=PY) to clean and flag outliers."
  context: "Raw service telemetry exports contain mixed ISO/local timestamps, blank latencies, and spike anomalies."
  expectations: "Use vectorized pandas operations only (no row loops); add two clean summary columns and return a DataFrame."
  source: "Excel Table [TABLE_NAME] in the active workbook."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/copilot-in-excel-with-python-50b3f98f-6434-4a34-9747-bf2a486e88ec"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Using Python in Excel (=PY) on the Excel Table [TABLE_NAME], generate a single clean pandas snippet that:
1. Parses `[TIMESTAMP_COL]` with `pd.to_datetime(..., errors='coerce', utc=True)` and drops/flags unparseable rows.
2. Coerces `[LATENCY_COL]` to float and flags rows above the 99th percentile (`quantile(0.99)`) in a boolean column `is_p99_outlier`.
3. Groups by `[SERVICE_COL]` and outputs a concise summary DataFrame with `count`, `null_rows`, `p50_ms`, `p95_ms`, and `p99_outlier_count`.

Constraints:
- Use vectorized pandas operations only (no Python `for` loops).
- Omit introductory prose; return only the `=PY()` code and a 3-bullet validation checklist.
```
