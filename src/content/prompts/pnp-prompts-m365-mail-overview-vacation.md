---
title: "Mail overview by sorting and categorizing after vacation"
summary: "Analyzes your week and provides insights"
app: "copilot-chat-work"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "draft"
graph_sources: []
prerequisites:
  - "Copilot for Microsoft 365"
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-mail-overview-vacation"
source_license: "MIT"
source_authors:
  - "Peter Paul Kirschner"
last_verified: "2024-09-27"
---

```text
Sort emails by priority, with top priority given to replies to messages I previously sent, grouped emails from the same person (with higher priority for more frequent senders), medium priority for regular emails from colleagues and clients or business-critical emails, and low priority for emails where I am in CC (unless flagged as urgent), newsletters, promotional emails, and automated notifications, and please output 10 emails received before September 1, 2024.


Categorize emails by action, with "Immediate Action Needed" for replies to my emails or messages with urgent keywords, "Pending Review" for non-urgent emails that require attention, and "For Reference" for newsletters, announcements, and CC’d emails, and please output 10 emails received before September 1, 2024.

### Descriptionℹ️

After four weeks of vacation, I returned to the office feeling refreshed and ready to tackle my tasks. But as soon as I opened my inbox, the sight of hundreds of unread emails wiped that feeling away. Emails from colleagues, clients, external partners, newsletters, and endless CCs flooded my inbox.

With these two prompts, I worked to get organized again. I used one, and after finishing the results (mainly the top 3 or 5 results), I started a new chat and asked again in MS Teams.


**Structure behind**

1. **Sort by Priority:**
   - **Top Priority:**
     - Emails that are replies to messages I previously sent.
     - Group emails from the same person together; the more emails from the same person, the higher the priority.
     - Prioritize emails from frequent senders who have emailed multiple times.
   - **Medium Priority:**
     - Regular emails from colleagues and clients (non-reply).
     - Business-critical emails (announcements, reports).
   - **Low Priority:**
     - Emails where I am in CC (unless flagged as urgent).
     - Newsletters, promotional emails, and automated notifications.

2. **Categorize by Action:**
   - **Immediate Action Needed:** Replies to my emails or messages with urgent keywords (e.g., “urgent,” “asap”).
   - **Pending Review:** Non-urgent emails that require attention but not immediate action.
   - **For Reference:** Newsletters, announcements, and CC’d emails.
```
