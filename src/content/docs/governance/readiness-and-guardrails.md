---
title: Readiness, XPIA & Guardrails
description: Enterprise security, SharePoint oversharing hygiene, XPIA defenses, negative-case agent testing, and team Prompt Gallery governance for Microsoft 365 Copilot.
---

Because Microsoft 365 Copilot honors the calling user's **Microsoft Graph permissions**, deploying Copilot or custom agents amplifies any existing permission debt in your tenant.

---

## 1. Pre-Rollout SharePoint & Permission Hygiene

1. **Audit broad sharing links:** Eliminate tenant-wide *"Everyone except external users"* permissions on engineering, HR, finance, and incident SharePoint sites before broad rollout.
2. **Use Restricted SharePoint Search (RSS) during pilots:** Limit organization-wide Copilot grounding to an explicit allowlist of vetted SharePoint sites while permission cleanups finish.
3. **Apply Microsoft Purview sensitivity labels:** Label confidential architecture, customer PII, and security incident libraries so Purview encryption and DLP policies govern downstream Office artifacts and Copilot outputs.

---

## 2. Defending Against Cross-Prompt Injection (XPIA)

SharePoint files, incoming emails, and external API responses are **untrusted data** at runtime:

- **Never store system instructions in SharePoint documents:** Runtime XPIA classifiers treat directive-like text in grounded documents as potential prompt injection and may strip or block it. Keep behavioral logic in the Declarative Agent manifest (`instructions`, `<= 8,000` chars) or modular Custom Skills (`SKILL.md`).
- **Validate tool outputs in Python plugins:** When building FastAPI or FastMCP plugins, sanitize free-text fields from external ticketing/issue systems and return structured projections rather than raw HTML/markdown blobs.

---

## 3. Mandatory Evaluation: Negative-Case Grounding Tests

Per Microsoft's official Declarative Agent playbook, fluency is not accuracy. Every custom agent test suite must include:

1. **Positive grounded tests:** Questions with verifiable answers inside the scoped SharePoint library (verify exact doc citation).
2. **Negative-case refusal tests:** Questions whose answers are **intentionally absent** from the scoped knowledge source. Verify the agent replies with your explicit refusal token (e.g., `NO INTERNAL STANDARD FOUND`) instead of hallucinating general LLM knowledge.
3. **Out-of-scope boundary tests:** Prompts requesting unauthorized actions or unrelated domains.

---

## 4. Operationalizing Prompts via Team Prompt Gallery

- **Stop re-inventing prompts in DMs:** Publish vetted team prompts to **Microsoft Teams collections** inside the M365 Copilot **Prompt Gallery** so engineers share identical GCES baselines.
- **Keep a human in the loop:** Require engineering owners to verify AI-generated ADRs, postmortems, Excel `=PY()` transformations, and Analyst calculations before external or executive distribution.
