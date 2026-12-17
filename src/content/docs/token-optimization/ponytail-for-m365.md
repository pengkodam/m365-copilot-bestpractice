---
title: Ponytail for M365 Copilot
description: Adapting Dietrich Gebert's Ponytail minimal-footprint decision ladder and terse-output discipline to Microsoft 365 Copilot, Declarative Agents, and Python workflows.
---

**[Ponytail](https://github.com/DietrichGebert/ponytail)** (created by Dietrich Gebert) popularized a simple rule for AI-assisted engineering: *"The best code is the code you never wrote."* Instead of lossy statistical text compression, Ponytail injects a **"Lazy Senior Dev" decision ladder** that forces the model to exhaust zero-code and native options before generating abstractions—cutting output bloat while explicitly preserving security, error handling, and trust-boundary checks.

In **Microsoft 365 Copilot**, bloat hurts even more than in an IDE:
- **Hard 8,000-character manifest ceiling** on Declarative Agent `instructions`
- **Orchestrator attention decay ("lost in the middle")** when instructions or SharePoint grounding snippets get noisy
- **Metered PAYG / Azure token cost** on Copilot Chat metered agents and `Agents-for-python` custom engines
- **Latency amplification** in multi-step reasoning agents (**Researcher** and **Analyst**)

---

## The M365 Minimum-Footprint Decision Ladder

Before building a custom Python agent or writing a 7,500-character system prompt, climb this ladder in order and **stop at the lowest rung that solves the job**:

| Rung | M365 Copilot Native Option | When to Stop Here | Token / Complexity Footprint |
| :--- | :--- | :--- | :--- |
| **1. YAGNI** | Does this need an agent or prompt at all? | A built-in SharePoint search, Excel PivotTable, or Teams Recap already answers it. | **0 custom tokens** |
| **2. Native Graph Prompt** | Standard M365 Copilot Chat with `/file` + `/meeting` + GCES | One-off or weekly synthesis across existing docs, chats, and meetings. | **~150–400 input tokens** |
| **3. Native Python / App Tool** | Copilot in Excel (`=PY()`), Analyst, or Notebook Custom Instructions | Data cleaning, pandas analytics, or ongoing project workspaces. | **Zero external infra** |
| **4. Declarative Agent** | Scoped SharePoint knowledge + `< 2,500`-char instructions | Team-wide repeatable workflow with strict formatting and refusal rules. | **Low (`< 8,000` chars hard cap)** |
| **5. Progressive Custom Skill** | Modular `SKILL.md` package (loaded only on demand, up to `20,000` chars) | Multi-step procedures that would bloat the base agent instructions. | **Pay-per-use context** |
| **6. Thin Python Plugin / MCP** | FastAPI / FastMCP returning minimal JSON projections | Live internal APIs or DB queries Graph Connectors don't index. | **Controlled payload tokens** |
| **7. Custom Engine Agent** | `microsoft/Agents-for-python` + Retrieval API | Custom LLM routing, multi-channel state, or bespoke orchestration. | **Full Azure / compute cost** |

---

## Three Token-Saving Levers Specific to M365

### 1. Input & Instruction Discipline (Stay Under ~2,500 Chars Core)
Even though M365 Declarative Agents allow `8,000` characters in `instructions` (~1,500–2,000 tokens), filling the budget degrades tool selection. Keep your core instruction block tight:
- **Role + Scope** (2–3 lines)
- **Tool/Knowledge Routing** (when to search SharePoint vs. refuse)
- **Hard Guardrails** (never fabricate, cite source filename, honor negative cases)
- **Output Schema** (compact Markdown table or bullet cap)

Move multi-step playbooks out of the base `instructions` into **Custom Skills (`SKILL.md`)** so the orchestrator uses **progressive disclosure** and only pays the token cost when that skill triggers.

### 2. Grounding & Payload Pruning
- **Narrow SharePoint knowledge:** Point a Declarative Agent at a specific library or folder, not an entire root site. Broad grounding injects irrelevant chunks into context.
- **Gate capabilities:** Disable `WebSearch`, `CodeInterpreter`, or `GraphConnectors` unless the agent strictly requires them—every enabled tool schema consumes orchestrator tokens and invites wasted tool calls.
- **Prune Python API / MCP responses:** If your Python FastAPI or FastMCP tool returns 40 raw database columns, the M365 orchestrator wastes thousands of context tokens reading fields the user never asked for. Project to the 4–6 fields needed.

### 3. Terse Output Shaping (Ponytail + Caveman Style)
Pair structural minimalism with terse output formatting (inspired by Ponytail and companion terse-prose patterns like *caveman*):
- Cap bullet counts (`Max 5 bullets; <= 18 words each`)
- Forbid conversational preambles (`Omit greetings, apologies, and "Here is a summary"`)
- Demand `UNKNOWN — not in provided sources` instead of speculative filler

---

## Copy-Paste: Compact Ponytail Guardrail Block (`< 750` chars)

Drop this directly into an M365 Declarative Agent `instructions` field or a Copilot Notebook's custom instructions:

```text
## Execution & Token Rules (Minimal Footprint)
- Prefer the simplest valid answer. Never add unrequested sections, boilerplate, or speculative advice.
- Omit greetings, sign-offs, and meta-commentary ("Here is...", "Let me know if...").
- Output format: terse bullets (max 18 words each) or compact Markdown tables unless told otherwise.
- Grounding strictness: cite exact source file/meeting names. If evidence is missing, reply `NOT FOUND IN SOURCES` and stop.
- Never drop safety checks, error handling, permission boundaries, or citation verification for brevity.
```

---

## Honest Trade-Off: Reasoning Overhead in `Researcher` & `Analyst`

Independent evaluations of Ponytail-style rule injection note an important nuance: **output tokens drop sharply, but reasoning/thinking tokens can rise** if you load a model with dozens of rigid micro-rules on simple queries.

- **Do use** compact Ponytail rules on **Declarative Agents**, **Copilot Chat (Work)**, and **Copilot Notebooks** where output brevity and schema adherence directly cut latency and token spend.
- **Be careful** piling heavy negative-constraint checklists onto **Researcher** and **Analyst** reasoning agents—they already spend chain-of-thought tokens planning multi-step retrieval and Python execution. For those agents, focus your rules on **scope boundaries** (which files/tables to inspect) and **verification outputs** (show the Python code / citation table) rather than word-level micro-constraints.
