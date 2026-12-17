---
title: M365 Copilot vs. GitHub Copilot
description: Disambiguating Microsoft 365 Copilot from GitHub Copilot and why this playbook enforces a strict anti-contamination boundary.
---

<!-- allow-gh-copilot-disambiguation -->

If you search GitHub or technical blogs for *"Copilot prompts"* or *"Copilot best practices,"* 90%+ of results are about **GitHub Copilot** (the IDE/CLI coding assistant). Even Microsoft's own community repositories mix the two under the shared "Copilot" brand.

This site is **100% Microsoft 365 Copilot**—and **0% GitHub Copilot**.

## Side-by-Side Comparison

<!-- allow-gh-copilot-disambiguation -->
| Dimension | Microsoft 365 Copilot (This Site) | GitHub Copilot (Excluded) |
| :--- | :--- | :--- |
| **Primary Surfaces** | Teams, Outlook, Word, Excel (`=PY()`), PowerPoint, Copilot Chat (Work), Pages, Notebooks, Researcher, Analyst | VS Code, JetBrains IDEs, Visual Studio, GitHub.com, `gh` CLI |
| **Grounding Engine** | **Microsoft Graph** (SharePoint, OneDrive, Exchange, Teams transcripts, Graph Connectors) & M365 Retrieval API | Local workspace files, git diffs, PR threads, IDE AST/LSP context |
| **Instruction Files** | Declarative Agent `instructions` (`<= 8,000` chars), Custom Skills `SKILL.md` (`<= 20,000` chars), Notebook custom instructions | `.github/copilot-instructions.md`, IDE rules files |
| **Python Developer Surface** | `microsoft/Agents-for-python`, `microsoft/Agents-M365Copilot` (Retrieval API), Excel `=PY()`, FastAPI/FastMCP plugins | `github/copilot-sdk`, Python code autocomplete inside VS Code |
| **Security & Governance** | Microsoft Purview sensitivity labels, Restricted SharePoint Search, XPIA runtime classifiers | GitHub repo permissions, branch protection, secret scanning |

## Why We Enforce Strict Separation

When generic repos mix IDE coding rules with M365 Copilot workflows, three bad things happen:

1. **Broken Agent Manifests:** IDE `.github/copilot-instructions.md` files regularly exceed 15,000 characters and assume filesystem/terminal tool access that M365 Declarative Agents do not have (and will fail M365's strict `8,000`-character manifest limit).
2. **Wrong Grounding Assumptions:** M365 Copilot cannot read arbitrary local git branches unless they are surfaced via SharePoint, OneDrive, a Graph Connector, or a custom API/MCP plugin.
3. **Wasted Search & Prompt Engineering:** Developers looking for M365 Retrieval API examples, Excel `=PY()` prompts, or Teams meeting workflows get buried under VS Code autocomplete tips.

## Automated Anti-Contamination Guardrail

<!-- allow-gh-copilot-disambiguation -->
This repository runs `scripts/validate_content.py` in CI on every build. It automatically rejects any prompt or guide (outside this disambiguation page) that contains GitHub Copilot-specific artifacts or IDE-only instructions, and verifies that every `pnp/copilot-prompts` import is strictly scoped to Microsoft 365 Copilot.
