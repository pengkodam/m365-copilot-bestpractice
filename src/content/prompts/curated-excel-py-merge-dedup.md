---
title: "Excel =PY(): Multi-Table Deduplicated Join & Orphan Audit"
summary: "Generate vectorized pandas merge code in Excel (=PY) across two structured Excel Tables and surface unmatched orphan keys."
app: "excel-python"
focus:
  - "python-data"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "Excel Table"
prerequisites:
  - "Format both sheets' ranges as Excel Tables (`Ctrl+T`) named `[LEFT_TABLE]` and `[RIGHT_TABLE]`"
  - "Identify the shared join key `[JOIN_KEY]`"
gces:
  goal: "Join two Excel Tables cleanly in Python (=PY) and report orphan/duplicate keys."
  context: "VLOOKUP/XLOOKUP silently drops duplicate matches and hides orphan rows."
  expectations: "Vectorized pandas merge, explicit duplicate check before merge, and orphan summary table."
  source: "Excel Tables `[LEFT_TABLE]` and `[RIGHT_TABLE]`."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/copilot-in-excel-with-python-50b3f98f-6434-4a34-9747-bf2a486e88ec"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
In Excel Python (=PY()), join Excel Tables [LEFT_TABLE] and [RIGHT_TABLE] on `[JOIN_KEY]` using vectorized pandas:
1. Normalize `[JOIN_KEY]` (`str.strip().str.lower()`) and deduplicate `[RIGHT_TABLE]` keeping the latest `[UPDATED_COL]`.
2. Perform a `left` merge with `indicator=True`.
3. Output two concise results:
   - Joined DataFrame keeping ONLY columns `[KEEP_COLUMNS]`.
   - Audit counts: total left rows, matched rows, left-only orphans, and right-table duplicates dropped.

Omit intro prose; return only the `=PY()` formula code and a 3-bullet sanity check.
```
