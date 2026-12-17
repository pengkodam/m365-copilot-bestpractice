---
title: Overview & Mental Models
description: How Microsoft 365 Copilot actually works for programmers — Microsoft Graph grounding, Work vs. Web toggle, GCES prompting, and license boundaries.
---

<!-- allow-gh-copilot-disambiguation -->
Most "Copilot prompt guides" fail programmers because they either describe **GitHub Copilot** (IDE coding completions) or recycle generic ChatGPT one-liners.

**Microsoft 365 Copilot** is a different architecture: it is an enterprise orchestrator grounded in **Microsoft Graph** (your emails, Teams chats, meeting transcripts, SharePoint sites, OneDrive files, and Graph Connectors) operating inside your tenant's security and compliance boundary.

## The M365 Copilot Mental Model

```
User Prompt (GCES)
   │
   ▼
M365 Copilot Orchestrator
   ├──► Microsoft Graph Grounding (Files, Meetings, Emails, Teams, SharePoint)
   ├──► Capabilities (Web Search, Code Interpreter / Python, Image Gen)
   ├──► Declarative Agents / Custom Skills (8k instruction cap / 20k skill cap)
   └──► External Tools (API Plugins, FastMCP / MCP Servers, Copilot Studio)
```

Every effective M365 Copilot workflow depends on four rules:

1. **Ground explicitly, don't guess:** Reference exact files (`/spec.docx`), meetings (`/Architecture Sync`), or people rather than saying *"summarize that doc."*
2. **Mind the Work vs. Web toggle:** **Work** grounds in Microsoft Graph + optional web; **Web** (standard Copilot Chat) does not automatically pull tenant SharePoint/Teams artifacts unless you attach them or hold an M365 Copilot license with Graph grounding enabled.
3. **Respect app-specific prerequisites:** Excel Copilot requires structured **Excel Tables** (`Ctrl+T`); Teams meeting prompts require **transcription** enabled; PowerPoint deck generation works best from a structured Word doc with `Heading 1`/`Heading 2` styles.
4. **Optimize tokens & instructions:** Bloated prompts and oversized Declarative Agent system instructions degrade orchestration quality ("lost in the middle") and inflate reasoning latency. Use the [Ponytail for M365 Copilot](../token-optimization/ponytail-for-m365/) approach.

## The GCES Prompting Framework

Microsoft's official *Art of the Prompt* structure maps cleanly to engineering tasks:

| Component | Meaning | Programmer Example |
| :--- | :--- | :--- |
| **G — Goal** | Exact action and deliverable | *"Extract architectural decisions and open blockers..."* |
| **C — Context** | Why it matters and audience | *"...for the platform reliability review with SRE leads."* |
| **E — Expectations** | Format, tone, length cap, safety rules | *"Output a 5-row Markdown table. Omit status chatter. Mark unknowns as `UNVERIFIED`."* |
| **S — Source** | Explicit Graph artifacts to ground in | *"...from `/Architecture Sync` and `/rfc-rate-limiter.docx`."* |

## License & Surface Matrix

| Surface | License Tier | Primary Programmer Use Case |
| :--- | :--- | :--- |
| **Microsoft 365 Copilot (Work)** | Paid M365 Copilot add-on | Cross-app Graph grounding across Word, Excel, PowerPoint, Outlook, Teams, Researcher, Analyst, Pages, Notebooks |
| **Copilot Chat (Web / Metered)** | Included in eligible M365 plans (metered PAYG for SharePoint-grounded agents) | Ad-hoc drafting, web-grounded lookups, pay-as-you-go Declarative Agents |
| **Copilot in Excel with Python (`=PY()`)** | Eligible M365 / Copilot license | Vectorized `pandas` cleanup, anomaly detection, and `matplotlib`/`seaborn` charts inside workbooks |
| **Custom Engine / SDK (`Agents-for-python`)** | Azure / custom hosting + M365 channel | Full-code multi-channel Python bots, Retrieval API grounding, custom LLM routing |

## Next Steps

<!-- allow-gh-copilot-disambiguation -->
- **Verify you're in the right ecosystem:** [M365 Copilot vs. GitHub Copilot](../m365-vs-github-copilot/)
- **Cut prompt & agent bloat:** [Ponytail for M365 Copilot](../../token-optimization/ponytail-for-m365/)
- **Explore Python SDKs & APIs:** [Python Ecosystem Overview](../../python/overview/)
- **Browse ready-to-copy prompts:** [Interactive Prompt Explorer](../../prompts/)
