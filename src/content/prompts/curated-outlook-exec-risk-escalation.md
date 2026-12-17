---
title: "Outlook: Executive Risk Escalation Brief (Bottom-Line Up Front)"
summary: "Draft a crisp BLUF escalation email in Outlook grounded in an engineering spec or thread without burying the ask."
app: "outlook"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources:
  - "/file"
  - "Outlook Thread"
prerequisites:
  - "Open Draft with Copilot in Outlook"
  - "Reference `/[RISK_SOURCE_FILE]` or active thread"
gces:
  goal: "Write a 120-word executive escalation with explicit decision needed and deadline."
  context: "Long technical emails get skimmed past the critical decision."
  expectations: "BLUF 3-part format (`Ask`, `Impact if Unresolved`, `Options`), <= 120 words."
  source: "/[RISK_SOURCE_FILE] and active thread."
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/draft-an-email-message-with-copilot-in-outlook-71d292db-fe4f-4484-b5eb-779d4e7fb8d4"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Draft a concise Bottom-Line-Up-Front (BLUF) escalation email based on /[RISK_SOURCE_FILE] and this thread for [RECIPIENT_ROLE]:

- **Subject:** `[ACTION NEEDED by DATE] <Short Risk Title>`
- **Decision / Ask (2 sentences):** Exact decision required and by `[DEADLINE_DATE]`.
- **Quantified Impact:** Max 2 bullets (SLO, cost, or delivery slip—mark missing figures `[INSERT METRIC]`).
- **Options:** 2 terse bullets (`Option A: ... | Tradeoff`, `Option B: ... | Tradeoff`).

Total body <= 120 words. Neutral, factual tone.
```
