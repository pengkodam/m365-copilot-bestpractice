---
title: Ponytail Prompt Patterns (Before vs. After)
description: Six concrete before-and-after Microsoft 365 Copilot prompt and manifest refactorings showing 50–70% token reductions without losing safety or citations.
---

Abstract principles only stick when you can see the diff. Below are six real Microsoft 365 Copilot patterns refactored with **Ponytail minimalism**—cutting boilerplate, preventing multi-turn retries, and protecting grounding/safety checks.

---

## 1. Teams Architecture Meeting Recap

| Metric | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| Characters | `386` | `198` | **-49%** |
| Output Shape | 5-paragraph prose summary | Scannable 3-table engineering delta | 1-turn resolution |

**Before (`386` chars):**
```text
Hi Copilot, can you please carefully review the entire transcript from our Architecture Review meeting yesterday and give me a detailed summary of everything the team discussed? Please include the context of each discussion, who participated, what options were considered, what decisions were eventually made, and any action items or open questions we should follow up on next week. Thanks!
```

**After (`198` chars):**
```text
From /Architecture Review, extract ONLY technical decisions, rejected options, and owners. Omit chatter.
Tables:
1. Decisions: `Topic | Decision | Decider`
2. Rejected: `Option | Why`
3. Actions: `Task | Owner | Due` (`UNASSIGNED` if missing)
```

---

## 2. Excel `=PY()` Log Cleanup

| Metric | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| Characters | `412` | `204` | **-50%** |
| Execution Risk | May generate slow row-by-row `.iterrows()` | Enforces vectorized `pandas` + explicit null count | Safer & faster |

**Before (`412` chars):**
```text
I have a spreadsheet with lots of server log timestamps and response times in milliseconds. Some of the dates are formatted inconsistently and some latency rows are empty or huge spikes. Could you write Python code in Excel to clean up the data, fix the timestamps, remove any bad rows, find the slowest requests, and create a nice summary by service name explaining all the steps you took?
```

**After (`204` chars):**
```text
Excel Table `TelemetryTbl`, `=PY()` vectorized pandas only:
1. `ts = pd.to_datetime(ts, errors='coerce', utc=True)`; count dropped nulls.
2. Flag `is_p99 = latency_ms > latency_ms.quantile(0.99)`.
3. Group by `service`: `count, null_rows, p50, p95, p99_outliers`. Code + 3-bullet check only.
```

---

## 3. Declarative Agent `instructions` (Manifest Core)

| Metric | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| Characters | `785` | `318` | **-59%** |
| Grounding Safety | Invents policy when absent | Explicit `NO INTERNAL STANDARD FOUND` refusal | Prevents hallucination |

**Before (`785` chars):**
```text
You are an extraordinarily helpful Engineering Standards Copilot. Whenever a developer asks whether a proposed design complies with our company's security, reliability, or architectural rules, please search through our SharePoint Architecture folder thoroughly and read all relevant documents. Always greet the user politely, explain your reasoning in detail, and cover every possible angle. If you don't find a rule in SharePoint, please use your general software engineering knowledge to give helpful recommendations while reminding them to verify with the security team.
```

**After (`318` chars):**
```text
## Role
Engineering RFC Reviewer grounded strictly in `Architecture-Standards` SharePoint.

## Rules
1. Cite exact doc title + section for every finding.
2. If absent from library, reply `NO INTERNAL STANDARD FOUND` — never invent policy.
3. Omit greetings. Output <= 250 words: `Verdict`, `Findings Table`, `Open Questions (<=3)`.
```

---

## 4. Researcher Reasoning Agent Evaluation

| Metric | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| Characters | `468` | `219` | **-53%** |
| Reasoning Drift | Broad meandering web searches | Scoped internal ADR + verifiable Citation Audit Table | Lower latency |

**Before (`468` chars):**
```text
I'm thinking about using Redis vs Valkey vs Memcached for a new caching layer in our Python microservice. Can you do deep research across our company documents and the internet to tell me everything about these options, their pros and cons, licensing history, performance benchmarks, and what our company might have said about caching in the past, and then write a comprehensive report with your recommendation?
```

**After (`219` chars):**
```text
Compare `Valkey` vs `Redis` for Python caching.
Scope: internal `/Platform-Caching-ADR.docx` + official docs/licenses only.
Deliverables:
1. Internal constraints summary (<=4 bullets)
2. Matrix: `License | Python Client | Ops Risk`
3. Citation Audit Table (`Claim | Source | Date`)
```

---

## 5. Python FastAPI OpenAPI Operation Summary

| Metric | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| Schema Tokens | ~140 tokens for one route | ~32 tokens for one route | **-77%** |

**Before:**
```python
@app.get("/incidents", summary="Retrieve and filter a comprehensive list of all historical and active production incidents for a specific microservice along with full metadata")
```

**After:**
```python
@app.get("/incidents", summary="List recent incidents for a service", response_model=list[IncidentSummary])
```

---

## 6. Copilot Notebook Custom Instructions

| Metric | Before | After | Reduction |
| :--- | :--- | :--- | :--- |
| Characters | `390` | `189` | **-52%** |

**Before (`390` chars):**
```text
Please always be accurate and helpful when answering questions about this project notebook. Look through all the files and meeting notes I uploaded and try to summarize them nicely. If two files say different things, figure out which one makes more sense and explain everything clearly with a friendly introduction and helpful next steps at the end.
```

**After (`189` chars):**
```text
Answer strictly from attached Notebook sources.
If two sources conflict, print both with file dates instead of guessing.
Format: 1-sentence answer + <= 5 bullets (<= 18 words each). Omit intro/outro.
```

---

## Automated Budget Auditing (`scripts/check_agent_budget.py`)

Run the included Python 3 stdlib budget checker against your own `declarativeAgent.json`, `SKILL.md`, or `openapi.json` before packaging:

```bash
python scripts/check_agent_budget.py path/to/declarativeAgent.json path/to/SKILL.md path/to/openapi.json --strict
```

It verifies hard M365 manifest ceilings (`8,000` / `1,000` / `20,000` chars) and warns when your files cross Ponytail targets (`3,000`-char core instructions, `350`-char description, `<= 12`-word OpenAPI summaries).
