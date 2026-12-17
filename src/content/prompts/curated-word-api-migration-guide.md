---
title: "Word: Draft Breaking-Change API Migration Guide from Spec"
summary: "Generate a developer-facing v1-to-v2 API migration guide in Word grounded in an internal API change spec and meeting notes."
app: "word"
focus:
  - "engineering-workflow"
  - "token-optimization"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources:
  - "/file"
  - "/meeting"
prerequisites:
  - "Open Draft with Copilot in Word"
  - "Reference `/[API_DIFF_SPEC]` (and optional `/[RELEASE_MEETING]`)"
gces:
  goal: "Produce a clear, concise API migration guide for internal or partner developers."
  context: "Verbose release blogs hide breaking schema changes and sunset dates."
  expectations: "Summary table of breaking changes, before/after request examples, sunset dates, <= 600 words."
  source: "/[API_DIFF_SPEC]"
source_type: "original-curated"
source_url: "https://support.microsoft.com/en-us/office/draft-and-add-content-with-copilot-in-word-3b4d0f3a-53a4-4f6a-9870-d83148a3597a"
source_license: "CC-BY-4.0 (Playbook Original)"
source_authors:
  - "M365 Copilot Dev Playbook"
last_verified: "2026-12-17"
---

```text
Draft a developer migration guide for [API_VERSION_CHANGE] grounded strictly in /[API_DIFF_SPEC] and /[RELEASE_MEETING].

Structure using Word Heading 2 sections (<= 600 words total):
1. **Sunset Timeline:** Deprecation date, hard cutover date, and support contact (`TBD` if absent).
2. **Breaking Changes Table:** `Endpoint / Field | Old Behavior | New Behavior | Action Required`.
3. **Minimal Before / After Example:** Show the smallest valid request/response diff.
4. **Rollout Checklist:** max 4 verification steps for consumers before cutover.
```
