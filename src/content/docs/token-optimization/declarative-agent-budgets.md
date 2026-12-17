---
title: Declarative Agent Token Budgets
description: Working within Microsoft 365 Copilot's 8,000-character instruction limit, progressive-disclosure SKILL.md modules, XPIA safety, and OpenAPI/MCP schema pruning.
---

Microsoft 365 Copilot enforces strict schema envelopes on Declarative Agents. Treating these limits as targets to fill—rather than ceilings to stay well under—is the #1 cause of flaky tool routing and hallucinated answers.

## Official M365 Declarative Agent Envelopes

| Manifest Field | Hard Limit | Recommended Target | Purpose |
| :--- | :--- | :--- | :--- |
| `name` | 30 chars (Agent Builder) / 100 chars (JSON) | `< 30` chars | User-facing agent title |
| `description` | `1,000` chars | `150–350` chars | Used by the M365 orchestrator to decide *when* to route to your agent |
| `instructions` | `8,000` chars (~1,500–2,000 tokens) | `1,200–3,000` chars | Core system role, routing rules, guardrails, and output template |
| Custom Skill `SKILL.md` | `20,000` chars per skill | `2,000–6,000` chars | Loaded **on demand** via progressive disclosure when a workflow matches |

---

## Critical Security Rule: Never Offload Instructions to SharePoint

A common anti-pattern when hitting the `8,000`-character limit is writing *"Follow the detailed rules in `/Shared Documents/agent-prompt.docx`"* inside `instructions`.

**Why Microsoft explicitly warns against this:**
1. **Untrusted Data & XPIA Risk:** Files in SharePoint/OneDrive are classified as untrusted data at runtime and scanned by **Cross-Prompt Injection Attack (XPIA)** defenses. Directive-like text inside grounded documents may be stripped, flagged, or sanitized—causing erratic behavior.
2. **Wasted Retrieval Tokens:** Every turn wastes retrieval chunks fetching your own rules instead of actual domain facts.

**The right fix:** Refactor long procedures into modular **Custom Skills** (`SKILL.md` + optional reference files packaged as `.zip`), or shorten your core `instructions` using Ponytail-style pruning.

---

## Before & After: Compressing a Bloated Instruction Block

### Before (`1,180` chars for one section — verbose, ambiguous)
```text
You are a super helpful and friendly Architecture Review Assistant for our engineering organization. Whenever an engineer asks you to review an RFC or design document, please carefully read through the entire document and also check our SharePoint Architecture Library to make sure it aligns with our existing standards. Always greet the user warmly, explain your thought process step by step, and then provide a comprehensive multi-paragraph analysis covering scalability, security, cost, and maintainability. If you cannot find a standard in SharePoint, please use your best judgment and general industry knowledge to suggest one, while reminding them to double-check with an architect.
```

### After (`420` chars — Ponytail-compressed, stricter grounding, 64% smaller)
```text
## Role
Engineering RFC Reviewer grounded strictly in `Architecture-Standards` SharePoint library.

## Workflow
1. Check RFC against `Architecture-Standards`. Cite exact doc titles for every finding.
2. If no standard exists for a topic, output `NO INTERNAL STANDARD FOUND` (do NOT invent policy).

## Output (Max 250 words, no greeting)
- **Blockers:** bullet list (`[Severity] Finding — Citation`)
- **Open Questions:** max 3 bullets
```

What improved besides saving **760 characters** per turn?
- Eliminated greeting/meta-prose waste
- Replaced dangerous fallback (*"use your best judgment"*) with an explicit **negative-case refusal** (`NO INTERNAL STANDARD FOUND`)
- Made the output machine-scannable for engineers

---

## Pruning Python OpenAPI & FastMCP Schemas

When you attach a Python FastAPI or FastMCP plugin to a Declarative Agent, **the tool definitions and JSON responses live inside the same orchestrator context window**:

1. **Trim OpenAPI descriptions:** Keep `summary` under 12 words and remove redundant FastAPI examples from schema components.
2. **Flatten nested response models:** Return `{ "id", "status", "owner", "updated_at" }` rather than raw ORM objects with 30 metadata keys.
3. **Cap list endpoints by default:** Enforce `limit: int = Field(default=10, le=25)` in Pydantic query models so an accidental broad query cannot blow up the orchestrator's context window.

Audit your `declarativeAgent.json`, `SKILL.md`, and `openapi.json` locally with our stdlib budget checker:

```bash
python scripts/check_agent_budget.py declarativeAgent.json SKILL.md openapi.json --strict
```

See [Python FastAPI & FastMCP Plugins](../../python/mcp-and-api-plugins/) for concrete Python examples and [Ponytail Prompt Patterns](../ponytail-prompt-patterns/) for 6 before-and-after diffs.
