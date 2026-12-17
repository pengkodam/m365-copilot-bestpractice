---
title: "Excel =PY(): Cohort Retention & Error-Rate Chart"
summary: "Use Copilot in Excel with Python to render a clean matplotlib/seaborn heatmap or cohort chart directly from a structured Excel Table."
app: "excel-python"
focus:
  - "python-data"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "Excel Table"
prerequisites:
  - "Format source data as an Excel Table (Ctrl+T) with date, cohort, and outcome columns"
  - "Set formula output cell display to 'Excel Value' to render the matplotlib image inside the sheet"
gces:
  goal: "Generate a matplotlib/seaborn cohort visualization inside Excel."
  context: "Engineering weekly release cohorts need error-rate trend visibility without exporting to external notebooks."
  expectations: "Single readable figure, direct value annotations, no cluttered gridlines."
  source: "Excel Table [TABLE_NAME] in the active workbook."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/copilot-in-excel-with-python-50b3f98f-6434-4a34-9747-bf2a486e88ec"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Using Python in Excel (=PY) with `pandas`, `matplotlib`, and `seaborn` on Excel Table [TABLE_NAME]:
1. Pivot `[COHORT_COL]` (rows) by `[WEEK_OFFSET_COL]` (columns) calculating the mean of `[ERROR_RATE_COL]`.
2. Render a compact `seaborn.heatmap` with percentage annotations (`fmt='.1%'`), clear axis labels, and title `[CHART_TITLE]`.
3. Handle missing cohort cells cleanly (`NaN` left blank, not coerced to 0).

Output constraints:
- End with `plt.tight_layout()` so labels never clip in the Excel cell image.
- Keep explanation under 4 terse bullets.
```
