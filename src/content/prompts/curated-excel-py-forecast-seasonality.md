---
title: "Excel =PY(): Time-Series Baseline & Rolling Anomaly Band"
summary: "Build a lightweight pandas + matplotlib rolling median/MAD anomaly detector inside Excel (=PY) for weekly engineering KPIs."
app: "excel-python"
focus:
  - "python-data"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "Excel Table"
prerequisites:
  - "Source data formatted as Excel Table `[TIME_TABLE]` with date and numeric metric columns"
  - "Set `=PY()` cell display to Excel Value when rendering the plot"
gces:
  goal: "Detect KPI anomalies robustly without fragile z-score assumptions."
  context: "Engineering incident spikes skew standard mean/std; median + MAD stays robust."
  expectations: "Rolling 4-week median, MAD threshold, flagged dates table, and compact matplotlib chart."
  source: "Excel Table `[TIME_TABLE]`."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/copilot-in-excel-with-python-50b3f98f-6434-4a34-9747-bf2a486e88ec"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Using Python in Excel (=PY()) on [TIME_TABLE]:
1. Sort by `[DATE_COL]` ascending and compute a 4-period rolling median and rolling MAD (median absolute deviation) on `[METRIC_COL]`.
2. Flag points exceeding `median + 3 * MAD` as anomalies.
3. Plot the series with shaded threshold band and red markers on flagged anomalies; call `plt.tight_layout()`.

Keep code vectorized, handle NaNs cleanly, and return only the code plus <= 3 terse bullets.
```
