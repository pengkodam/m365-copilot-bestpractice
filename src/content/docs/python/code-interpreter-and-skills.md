---
title: Code Interpreter & Modular Agent Skills (SKILL.md)
description: Using Declarative Agent Code Interpreter (managed Python sandbox) and portable SKILL.md progressive-disclosure packages in Microsoft 365 Copilot.
---

Two features give Microsoft 365 Declarative Agents real engineering leverage without writing custom hosting code: **Code Interpreter** (sandboxed Python execution) and **Modular Agent Skills (`SKILL.md`)** (on-demand procedural knowledge).

---

## 1. Code Interpreter (Managed Python Sandbox)

Enabling `CodeInterpreter` in a Declarative Agent manifest lets M365 Copilot write and run **Python** inside an isolated Microsoft sandbox to solve math, clean CSV/JSON payloads, run regressions, and render charts:

```json
{
  "capabilities": [
    { "name": "CodeInterpreter" }
  ]
}
```

### Programmer Best Practices
1. **Gate it off when unnecessary:** Every enabled capability injects tool schema and planning overhead into the orchestrator. Enable `CodeInterpreter` *only* on agents that actually perform calculations, data transformations, or chart rendering.
2. **Combine with lean data plugins:** Fetch compact JSON/CSV rows from a Python FastAPI/FastMCP plugin or Fabric Data Agent, then let `CodeInterpreter` run `pandas`/`matplotlib` on the retrieved slice.
3. **Require code + assumptions summary:** Instruct the agent to state dropped/coerced rows and expose key calculation logic so engineers can audit results.

---

## 2. Modular Agent Skills (`SKILL.md`)

Instead of cramming complex multi-step runbooks into your Declarative Agent's `8,000`-character `instructions` field (or dangerously offloading rules into SharePoint docs), package procedures as portable **Agent Skills** following the open `agentskills.io` specification.

### Standard Directory Layout

```text
my-python-audit-skill/
├── SKILL.md              # Required YAML frontmatter + <= 20,000-char markdown instructions
├── scripts/              # Optional helper scripts
├── references/           # Optional compact lookup tables / schemas
└── assets/               # Optional output templates
```

### Example `SKILL.md` Frontmatter & Body

```markdown
---
name: telemetry-anomaly-audit
description: Clean exported latency CSVs and compute p50/p95/p99 anomaly tables using vectorized pandas.
compatibility: Requires python3
---

## Workflow
1. Inspect column headers; fail closed with `MISSING_COLUMNS` if timestamp or latency is absent.
2. Parse timestamps as UTC with `errors='coerce'` and report dropped row count.
3. Output a compact Markdown summary table (`service | count | p50_ms | p95_ms | p99_outliers`) in <= 120 words.
```

### Why `SKILL.md` Solves the Token Budget Problem

- **Progressive Disclosure:** M365 Copilot reads only the concise `name` and `description` (~100 tokens) during routing and loads the full `SKILL.md` body (up to `20,000` characters) **only when that skill matches the user's request**.
- **High-Level Referencing:** In your main Declarative Agent `instructions`, reference configured skills in one short bullet (*"Use `telemetry-anomaly-audit` for latency CSV analysis"*)—never duplicate the skill body inside the manifest.
- **Portability:** The same `SKILL.md` package structure works across **M365 Copilot Cowork** (`Documents/Cowork/skills/` in OneDrive) and Declarative Agent skill bundles.
