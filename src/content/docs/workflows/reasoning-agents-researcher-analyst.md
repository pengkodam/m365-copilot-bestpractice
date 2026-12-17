---
title: Reasoning Agents (Researcher & Analyst)
description: Engineering playbook for when to choose Work Copilot Chat vs. Researcher vs. Analyst, scoping multi-step retrieval, and promoting verified outputs to Pages and Notebooks.
---

Standard **Microsoft 365 Copilot Chat (Work)** optimizes for low-latency single-turn synthesis. When an engineering task requires multi-step planning, cross-referencing dozens of artifacts, or iterative Python data analysis, switch to Microsoft's two built-in reasoning agents: **Researcher** and **Analyst**.

---

## Choosing the Right Surface

| Surface | Reasoning Model Behavior | Best Programmer Use Cases | Avoid Using When |
| :--- | :--- | :--- | :--- |
| **Copilot Chat (Work)** | Fast single-pass Graph + Web retrieval | Quick `/meeting` recaps, drafting 1 ADR, rewriting an Outlook thread | Deep cross-repo/multi-doc investigations or messy CSV analysis |
| **Researcher** | Multi-step search planner across **Microsoft Graph + Web** | Build-vs-adopt tech evaluations, CVE/dependency impact across internal ADRs, vendor RFP matrices | Simple single-file summaries (wastes time and reasoning tokens) |
| **Analyst** | Chain-of-thought planner that writes & executes **Python** iteratively | Auditing dirty CSV/XLSX telemetry, A/B significance tests, cloud spend anomaly drilldowns | Qualitative document reviews or non-tabular text synthesis |

---

## 1. Researcher Best Practices for Engineers

1. **Bound both halves of the search:** Name the exact internal SharePoint site/files *and* the external official source types (*"Cross-reference `/Platform-Standards.docx` with official Python 3.12 / PyPI docs"*).
2. **Require a Citation Audit Table:** Force Researcher to list every internal file and external URL with its modified/publication date so you can spot stale 2022 blog posts before acting on them.
3. **Promote via `Edit in Pages` → `Copilot Notebooks`:** Don't leave verified architecture research trapped in chat history. Click **Edit in Pages** to turn the output into a live collaborative Loop page, then pin that Page into your project's **Copilot Notebook** as ground truth.

---

## 2. Analyst Best Practices for Engineers

1. **Demand a schema & null audit before KPIs:** Require Analyst to print row count, duplicate keys, null counts, and date min/max first.
2. **Inspect the generated Python code:** Analyst reveals the Python code it executes. Always verify `dropna()`, `fillna()`, regex parsing, and timezone conversions before sharing metrics with leadership.
3. **Fail closed on missing fields:** Include *"If required columns are missing, output `MISSING_COLUMNS` and stop"* so Analyst never silently substitutes a wrong column.

---

## 3. Token & Latency Discipline on Reasoning Agents

Because **Researcher** and **Analyst** allocate internal chain-of-thought tokens to plan multi-step tool calls:
- Give **clear scope boundaries and verification contracts** (which docs, which columns, what audit table).
- Avoid overloading them with dozens of micro-formatting rules (*"never use the word 'furthermore', count syllables..."*), which increases reasoning-loop overhead without improving technical accuracy.
