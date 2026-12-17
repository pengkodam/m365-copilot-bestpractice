---
title: "Researcher Agent: Internal Graph vs. External Tech Evaluation"
summary: "Use M365 Copilot's Researcher reasoning agent to benchmark a technology choice across internal past ADRs and current external docs with a citation audit table."
app: "researcher"
focus:
  - "engineering-workflow"
  - "governance"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "SharePoint Site"
  - "/file"
  - "Web Search"
prerequisites:
  - "Microsoft 365 Copilot license with Researcher agent"
  - "Specify target internal folder/files AND evaluation criteria upfront to bound multi-step search"
gces:
  goal: "Produce a grounded build-vs-adopt evaluation combining internal history and current external benchmarks."
  context: "Researcher performs multi-step Graph + Web synthesis; scoping prevents meandering searches."
  expectations: "Comparison matrix, compatibility risks with internal stack, and auditable source citation table."
  source: "Internal `/[INTERNAL_ARCHITECTURE_DOC]` + external official docs for `[CANDIDATE_TECH]`."
source_type: "microsoft-official"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-researcher-in-microsoft-365-copilot-926253e6-8287-4239-a64f-6810d5d3020d"
source_license: "Reference Synthesis (CC-BY-4.0)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Evaluate adopting [CANDIDATE_TECH_OR_LIBRARY] for [TARGET_WORKLOAD] by cross-referencing our internal constraints in /[INTERNAL_ARCHITECTURE_DOC] (and related SharePoint ADRs) with current official external documentation.

Scope & Deliverables:
1. **Internal Alignment:** Summarize any existing internal standards, past rejections, or security constraints that apply.
2. **Comparison Matrix:** Compare `[CANDIDATE_TECH_OR_LIBRARY]` vs. `[CURRENT_BASELINE]` across: Python/SDK maturity, license compatibility, operational complexity, and lock-in risk.
3. **Top 3 Migration Risks:** Concrete failure modes only—no generic advice.
4. **Source Audit Table:** List every internal file and external URL cited, with publication/modified date and whether each claim was directly verified.

Export tip: Follow up with "Edit in Pages" once verified.
```
