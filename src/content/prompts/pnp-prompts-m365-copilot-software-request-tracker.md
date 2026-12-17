---
title: "Microsoft 365 Copilot as software request tracker and vendor security validator"
summary: "This prompt tracks all software requests sent via email or teams chat by providing email address of the requestor(s), generates an executive summary, table along with status and security posture of each software."
app: "copilot-chat-work"
focus:
  - "governance"
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-copilot-software-request-tracker"
source_license: "MIT"
source_authors:
  - "Andrew Burns"
last_verified: "2024-09-12"
---

```text
Generate a comprehensive software request report for <span style="color: red;">[Your Company Name Here]</span> covering the past 12 months with these steps:

1. Search Outlook emails and Teams chats for all software requests involving any of these addresses: <span style="color: red;">[mrprocurement@yourcompany.com]</span> or <span style="color: red;">[vendorchecklist@yourcompany.com]</span>.
2. Validate completeness: include every software mentioned in those communications.
3. For each software:
   - First request date
   - Current approval status (latest email thread)
   - Outstanding tasks or concerns
   - Security posture: SOC report status, AI usage, vendor assurances
   - Assign security maturity rating with justification
   - Assign security maturity rating based on available web search
4. Summarize:
   - Top risks and mitigation plans
   - Progress against milestones
   - Resource utilization (people and tools)
   - Upcoming deadlines (next 30 days)
   - Check for tone for urgency or hostility
5. Generate a professional report with:
   - Executive Summary
   - Detailed Analysis (tables and charts)
   - Action Items with owners and due dates
   - Recommendations
   - Table of Contents
6. Format for email delivery and Teams message.

Complete the requests without asking for additional steps.  Validate your answers and provide any last thoughts based on the output.
```
