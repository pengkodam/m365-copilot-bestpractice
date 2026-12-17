---
title: "Researcher Agent: Technical Vendor & SaaS RFP Matrix"
summary: "Evaluate vendor proposals in SharePoint against internal security/compliance requirements and public SLA/pricing/API docs."
app: "researcher"
focus:
  - "governance"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "analyze"
graph_sources:
  - "SharePoint Site"
  - "/file"
  - "Web Search"
prerequisites:
  - "Microsoft 365 Copilot license with Researcher agent"
  - "Reference internal `/[RFP_SCORING_RUBRIC]` and vendor proposal docs"
gces:
  goal: "Produce an evidence-backed vendor scoring matrix combining internal proposals and public specs."
  context: "Vendor decks omit API rate limits, SSO/SCIM tiers, and SOC2/data-residency caveats."
  expectations: "Weighted comparison table, missing-evidence flags, and verifiable citation list."
  source: "/[RFP_SCORING_RUBRIC], vendor docs in SharePoint, and official vendor trust/API docs."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/topic/get-started-with-researcher-in-microsoft-365-copilot-926253e6-8287-4239-a64f-6810d5d3020d"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Evaluate [VENDOR_A] vs. [VENDOR_B] against our requirements in /[RFP_SCORING_RUBRIC] and the vendor files in [SHAREPOINT_RFP_FOLDER], verifying technical claims against official vendor documentation:

1. **Capability & Security Matrix:** `Criterion | Weight | Vendor A (Evidence) | Vendor B (Evidence)`.
2. **SSO, API & Data Residency Gaps:** Flag any missing SAML/SCIM, Python SDK, webhook, or region-lock proof as `NOT_CONFIRMED_IN_DOCS`.
3. **Top 3 Questions for Vendor Engineering Call:** Specific, falsifiable technical probes.
4. **Source Audit Table:** Separate internal SharePoint sources from public vendor URLs.
```
