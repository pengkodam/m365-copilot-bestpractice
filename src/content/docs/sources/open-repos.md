---
title: Open-Repo & Official Source Index
description: Transparent catalog of open-source GitHub repositories and official Microsoft portals curated in the M365 Copilot Dev Playbook.
---

Every external prompt and best practice in this playbook is either imported from a permissive open-source repository with full attribution, or synthesized in original prose with canonical links to official Microsoft documentation.

## Open-Source GitHub Repositories

| Repository | License | Role in This Playbook | Curation / Filter Policy |
| :--- | :--- | :--- | :--- |
| [pnp/copilot-prompts](https://github.com/pnp/copilot-prompts) | MIT | Primary community prompt, agent-instruction & Cowork skill seed (`114` M365 samples imported from commit `98526bf`) | Strictly filtered by `scripts/import_pnp_prompts.py` to exclude all GitHub Copilot / IDE samples and >8,000-char Declarative Agent overflows <!-- allow-gh-copilot-disambiguation --> |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT | Inspiration for the M365 Minimum-Footprint Decision Ladder & terse-output guardrails | Adapted specifically to M365 Copilot manifests, `SKILL.md` progressive disclosure, and reasoning-agent trade-offs |
| [microsoft/Agents-for-python](https://github.com/microsoft/Agents-for-python) | MIT | Official Microsoft 365 Agents SDK for Python | Referenced in [M365 Agents SDK for Python](../../python/agents-sdk/) |
| [microsoft/Agents-M365Copilot](https://github.com/microsoft/Agents-M365Copilot) | MIT | Official Python client library for the M365 Copilot Retrieval API (`microsoft-agents-m365copilot`) | Referenced in [M365 Copilot Retrieval API](../../python/retrieval-api/) |
| [pnp/copilot-pro-dev-samples](https://github.com/pnp/copilot-pro-dev-samples) | MIT | `98` M365 pro-dev samples cataloged (`10` Python, `4` MCP) & `47` deduplicated Declarative Agent instructions imported (commit `4a96495`) | Filtered by `scripts/import_pnp_prodev_samples.py`; prefers Python variants when C#/JS/Python share identical instructions |
| [microsoft/microsoft-copilot-agents-playbook](https://github.com/microsoft/microsoft-copilot-agents-playbook) | MIT | Official Microsoft agent building, grounding & evaluation playbook | Synthesized into Declarative Agent & governance guides |
| [microsoft/agent-resources](https://github.com/microsoft/agent-resources) | MIT | Microsoft Copilot Acceleration Team (CAT) blueprints & rollout guides | Referenced for enterprise governance & deployment architecture |
| [microsoft/copilot-camp](https://github.com/microsoft/copilot-camp) | MIT | Self-paced hands-on labs for Declarative & Custom Engine agents | Linked for step-by-step developer labs |
| [microsoft/CopilotStudioSamples](https://github.com/microsoft/CopilotStudioSamples) | MIT | Low-code and pro-code Copilot Studio & M365 Agents SDK samples | Referenced for graduating from Declarative Agents to Copilot Studio |
| [MicrosoftDocs/m365copilot-docs](https://github.com/MicrosoftDocs/m365copilot-docs) & [MicrosoftDocs/microsoft-365-docs](https://github.com/MicrosoftDocs/microsoft-365-docs) | CC-BY-4.0 / MIT | Upstream Markdown sources for Microsoft Learn M365 Copilot extensibility & admin docs | Used to verify hard manifest limits (`8,000` / `20,000` chars) and XPIA guidance |

---

## Official Microsoft Portals

- **Microsoft Learn — M365 Copilot Extensibility:** [learn.microsoft.com/m365copilot](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/)
- **Microsoft Adoption — Copilot Success Kit, Prompt Gallery & Scenario Library:** [adoption.microsoft.com](https://adoption.microsoft.com/)
- **Microsoft Support — Word, Excel Python (`=PY()`), PowerPoint, Teams, Outlook, Notebooks, Pages, Researcher & Analyst:** [support.microsoft.com](https://support.microsoft.com/)

---

## Explicitly Excluded Sources

<!-- allow-gh-copilot-disambiguation -->
To prevent namespace contamination, IDE-only coding repositories (such as `github/awesome-copilot` and VS Code `.github/copilot-instructions.md` collections) are **excluded** from this site. See [M365 Copilot vs. GitHub Copilot](../../start-here/m365-vs-github-copilot/).
