---
title: Excel Python (=PY()) & Analyst Agent
description: Best practices for Copilot in Excel with Python (=PY) and the Microsoft 365 Copilot Analyst reasoning agent.
---

Before provisioning Azure infrastructure for data pipelines, evaluate Microsoft 365's two zero-infra Python data environments: **Copilot in Excel with Python (`=PY()`)** and the **Analyst** reasoning agent.

---

## 1. Copilot in Excel with Python (`=PY()`)

**Copilot in Excel with Python** generates and executes Python scripts (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`) inside Excel's secure Microsoft Cloud container.

### Mandatory Prerequisites (Where Most Prompts Fail)
1. **Format data as an Excel Table (`Ctrl+T`):** Copilot in Excel requires structured Excel Tables with clean single-row headers. Raw unstructured cell ranges or merged header rows cause silent mis-indexing.
2. **Switch output mode to `Excel Value` for charts:** By default, `=PY()` returns a Python object preview (`DataFrame` or `Image`). Toggle the formula bar display to **Excel Value** when rendering `matplotlib`/`seaborn` plots inline.
3. **Avoid row-by-row Python loops:** Prompt explicitly for vectorized `pandas` transformations so formulas recalculate quickly inside cloud execution limits.

### Recommended Programmer Prompt Pattern
- Specify exact column names and desired types (`pd.to_datetime(..., errors='coerce', utc=True)`)
- Ask for a summary DataFrame (`p50`, `p95`, `null_count`) rather than printing entire raw tables
- End chart prompts with `plt.tight_layout()`

See ready-to-copy templates in the Prompt Library:
- [Excel =PY(): Vectorized Telemetry Cleanup & Anomaly Flagging](../../prompts/)
- [Excel =PY(): Cohort Retention & Error-Rate Chart](../../prompts/)

---

## 2. The Analyst Reasoning Agent

**Analyst** is a dedicated M365 Copilot reasoning agent built for messy spreadsheets, multi-file joins, and iterative data science tasks. Unlike standard chat, Analyst uses chain-of-thought planning and **executes real Python code** behind the scenes.

### Best Practices & Ponytail Verification Guardrails
1. **Demand a data-quality audit first:** Ask Analyst to report row counts, duplicate keys, null counts, and min/max timestamps *before* computing final KPIs.
2. **Inspect the generated Python code:** Analyst exposes the Python script it runs. Always inspect coercions (`dropna()`, `fillna(0)`, timezone assumptions) before trusting numbers in engineering reviews.
3. **Don't over-constrain micro-formatting:** Because Analyst spends reasoning tokens planning multi-step execution, give clear **scope and verification rules** rather than piling on dozens of stylistic micro-constraints (see [Ponytail Trade-Offs](../../token-optimization/ponytail-for-m365/)).
4. **Fail closed on missing columns:** Instruct Analyst to output `MISSING_COLUMNS` and stop rather than guessing column mappings on unfamiliar exports.
