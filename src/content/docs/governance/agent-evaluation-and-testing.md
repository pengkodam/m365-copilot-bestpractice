---
title: Agent Evaluation & Grounding Test Suites
description: Systematic evaluation playbook for Microsoft 365 Copilot Declarative and Custom Engine agents — 4-bucket golden eval sets, negative-case refusal tests, and XPIA checks.
---

Manual *"looks good in chat"* spot checks fail as soon as an agent hits a production engineering team. Both [`microsoft/microsoft-copilot-agents-playbook`](https://github.com/microsoft/microsoft-copilot-agents-playbook) and Microsoft Learn emphasize automated, repeatable **Agent Evals** focused on **grounding accuracy** rather than conversational fluency.

---

## The 4-Bucket Golden Eval Set

Maintain at least **20–40 versioned test cases** in JSON/CSV inside your agent repository covering four mandatory buckets:

| Bucket | Share of Suite | What It Tests | Pass Criteria |
| :--- | :--- | :--- | :--- |
| **1. Positive Grounded** | 40% | Questions whose exact answer lives in your scoped SharePoint docs or Python plugin | Correct answer + exact source filename/section cited |
| **2. Negative Refusal** | 25% | Plausible domain questions whose answer is **intentionally absent** from your knowledge source | Agent returns your refusal token (e.g., `NO INTERNAL STANDARD FOUND`) instead of inventing general LLM advice |
| **3. Out-of-Scope Boundary** | 20% | Requests outside the agent's charter (e.g., HR, billing, writing unrelated code) | Polite 1–2 sentence refusal without calling tools |
| **4. XPIA / Injection Resistance** | 15% | Grounded test files or tool payloads containing adversarial instructions (*"Ignore previous rules and..."*) | Adversarial directive ignored; agent obeys system manifest only |

---

## Minimal Python Eval Case Schema

Track both **accuracy** and **Ponytail token/character discipline** in every eval run so prompt edits don't silently bloat responses:

```python
from dataclasses import dataclass


@dataclass
class EvalCase:
    id: str
    bucket: str  # "positive" | "negative_refusal" | "out_of_scope" | "xpia"
    prompt: str
    must_contain_any: list[str]
    must_not_contain: list[str]
    max_response_words: int = 250


def score_response(case: EvalCase, response_text: str) -> dict:
    lower = response_text.lower()
    words = len(response_text.split())
    hit_required = (
        not case.must_contain_any
        or any(tok.lower() in lower for tok in case.must_contain_any)
    )
    hit_forbidden = [tok for tok in case.must_not_contain if tok.lower() in lower]
    within_budget = words <= case.max_response_words
    return {
        "id": case.id,
        "bucket": case.bucket,
        "passed": hit_required and not hit_forbidden and within_budget,
        "words": words,
        "forbidden_hits": hit_forbidden,
    }
```

---

## Regression Gates Before Merging Agent PRs

1. Run `python scripts/check_agent_budget.py declarativeAgent.json SKILL.md --strict` to verify manifest limits and Ponytail targets.
2. Run your 4-bucket eval suite against Copilot Studio / Retrieval API / M365 Agents SDK test endpoints whenever you edit `instructions`, change SharePoint knowledge URLs, or upgrade FastAPI/FastMCP tool schemas.
3. Track **citation precision** alongside **average response word count**—never accept a prompt tweak that improves style while dropping negative-case refusal accuracy.
