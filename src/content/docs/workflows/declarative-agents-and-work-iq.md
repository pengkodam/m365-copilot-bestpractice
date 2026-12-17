---
title: Declarative Agents & Work IQ Blueprint
description: Practical blueprint for shipping production Microsoft 365 Declarative Agents — minimal manifest skeleton, Work IQ organizational context, and Agent Builder vs. Agents Toolkit.
---

A **Declarative Agent** runs natively inside Microsoft 365 Copilot's orchestrator, model hosting, and Entra/Purview trust boundary. For 80% of engineering team assistants, it eliminates the cost and security overhead of deploying a custom Python web service.

---

## Agent Builder vs. Microsoft 365 Agents Toolkit

| Decision Factor | Copilot Studio / Agent Builder (Low-Code) | Microsoft 365 Agents Toolkit (Pro-Code) |
| :--- | :--- | :--- |
| **Authoring Surface** | Web UI inside M365 Copilot / Copilot Studio | Git-tracked JSON, TypeSpec, `SKILL.md`, and CI/CD in your repo |
| **Name Limit** | `30` chars | `100` chars |
| **CI/CD & Testing** | Manual UI edits | Automated budget audits (`check_agent_budget.py`), PR reviews, systematic eval suites |
| **Best Fit** | Rapid single-team Q&A over a SharePoint library | Versioned engineering agents with API plugins, FastMCP tools, `SKILL.md` bundles, and strict negative-case evals |

---

## Minimal `declarativeAgent.json` Skeleton (Ponytail Style)

Keep the manifest lean—enable *only* the capabilities and scoped knowledge sources your workflow requires:

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/copilot/declarative-agent/v1.4/schema.json",
  "version": "v1.4",
  "name": "Engineering RFC Reviewer",
  "description": "Reviews technical RFCs strictly against the Architecture Standards SharePoint library.",
  "instructions": "## Role\nEvaluate proposed RFCs strictly against `Architecture-Standards`.\n\n## Rules\n1. Cite exact document title + section for every finding.\n2. If no standard exists, reply `NO INTERNAL STANDARD FOUND` and stop.\n3. Omit greetings. Output <= 250 words: Verdict, Findings Table, Open Questions (<=3).",
  "capabilities": [
    {
      "name": "OneDriveAndSharePoint",
      "items_by_url": [
        { "url": "https://contoso.sharepoint.com/sites/architecture/Standards" }
      ]
    }
  ]
}
```

Notice what is **intentionally omitted**:
- No `WebSearch` (prevents leaking internal RFC context or blending public blog opinions with internal policy)
- No `CodeInterpreter` (unnecessary for text-based policy review)
- Core `instructions` is `288` chars out of `8,000`—leaving maximum headroom for retrieved SharePoint chunks and user RFC attachments

---

## Grounding with Work IQ

In Microsoft 365 Copilot, **Work IQ** provides deeper organizational context beyond flat document keyword search—connecting signals across emails, Teams meetings, documents, projects, and working relationships:

- **When Work IQ helps:** Cross-referencing *who owns a system* across recent Teams chats, meeting recaps, and project specs (e.g., Chief-of-Staff or Incident Triage agents).
- **When to narrow scope instead:** Compliance, security policy, and RFC review agents should lock `OneDriveAndSharePoint` to vetted libraries (`items_by_url`) so casual chat hypotheses never override approved ADRs.
