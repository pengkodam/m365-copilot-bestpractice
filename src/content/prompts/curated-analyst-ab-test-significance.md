---
title: "Analyst Agent: A/B Experiment Statistical Significance Audit"
summary: "Use Analyst to verify sample ratio mismatch (SRM), confidence intervals, and p-values on experiment CSV exports in Python."
app: "analyst"
focus:
  - "python-data"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "/file"
prerequisites:
  - "Microsoft 365 Copilot license with Analyst agent"
  - "Attach `/[EXPERIMENT_CSV]` containing variant, sample size, and conversion/latency columns"
gces:
  goal: "Run a trustworthy statistical significance & SRM check using Analyst's Python runtime."
  context: "Teams often ship A/B winners without checking Sample Ratio Mismatch or statistical power."
  expectations: "SRM chi-square check first, 95% CI lift table, and exposed scipy/statsmodels snippet."
  source: "/[EXPERIMENT_CSV]"
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-analyst-in-microsoft-365-copilot-3c1a2d9c-0c4d-4c88-a0c9-2c7e09f4a841"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Analyze /[EXPERIMENT_CSV] for experiment `[EXPERIMENT_NAME]` comparing `[CONTROL_COL]` vs. `[TREATMENT_COL]`:

1. **SRM Gate First:** Run a Python chi-square goodness-of-fit test against expected `[EXPECTED_SPLIT]` (e.g., 50/50). If p < 0.01, halt and report `SRM_DETECTED` prominently before interpreting lift.
2. **Effect & Uncertainty:** Compute absolute lift, relative lift (%), 95% confidence interval, and two-sided p-value on `[PRIMARY_METRIC]`.
3. **Output Table:** `Metric | Control | Treatment | Rel Lift | 95% CI | p-value`.
4. Show the Python `scipy`/`statsmodels` snippet used so I can audit the test assumptions.
```
