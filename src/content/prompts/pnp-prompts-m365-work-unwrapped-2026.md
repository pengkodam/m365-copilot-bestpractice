---
title: "Work Unwrapped 2026"
summary: "Turn your work year into an album-inspired video and LinkedIn carousel grounded in available Work IQ evidence."
app: "pages-notebooks"
focus:
  - "engineering-workflow"
license_tier: "m365-copilot-license"
task_type: "review-audit"
graph_sources: []
prerequisites:
  - "Microsoft 365 Copilot with the appropriate license, organizational permissions, and Work IQ access to relevant work data."
  - "Copilot Cowork, if using that experience; availability and tool access depend on your environment."
  - "Video rendering and image generation tools available in the chosen experience. Work IQ provides grounding, not a guarantee of MP4 or carousel export."
  - "An authorized visual reference and, optionally, audio you have permission to reuse."
source_type: "open-repo-pnp"
source_repo: "pnp/copilot-prompts"
source_url: "https://github.com/pnp/copilot-prompts/tree/main/samples/prompts/m365-work-unwrapped-2026"
source_license: "MIT"
source_authors:
  - "April Dunnam"
last_verified: "2026-12-02"
---

```text
Create a 60–75 second vertical year-in-review video called “WORK UNWRAPPED 2026,” starring me and powered by Work IQ. Cover January 1 through today.

Make it feel like my work year dropped an album. The tone is playful, a little sarcastic, and affectionate about the absurdity of office life. Roast the calendar and the inbox. Keep coworkers in on the joke.

Use the attached wrapped.mov as a visual reference. Bring over the near-black canvas, flowing iridescent ribbons, punchy color changes, oversized animated numbers, glossy 3D objects, and suspenseful setups followed by quick reveals. Give Work Unwrapped its own title treatment, original artwork, and color palette of electric violet, acid lime, hot coral, and cyan. Use 9:16 framing, large mobile-readable type, and one main idea per card. Hold each reveal long enough to read it. The video should work with sound off, too.

Check which metrics you can substantiate and what date range each source covers. Deduplicate records where needed. Use exact counts only when the available evidence supports them. Label partial counts and estimates on screen. If a number can’t be supported, swap in a verified highlight or skip that card. Keep source links, coverage dates, and counting rules in a short companion note.

Build the video around these cards, in this order.

1. WORK UNWRAPPED

   Opening line: “You had a busy year”

   Flash a few original visuals: a spinning calendar tile, an overflowing envelope, and a glowing Teams-style call button.

2. THE MEETING MARATHON

   Reveal the number of meetings I attended if attendance is verifiable. If only calendar entries are available, use “meetings on your calendar” and exclude canceled and declined events where possible.

   Optional second beat: “Your busiest meeting day was [date].” Use it only if the underlying coverage supports the ranking.

3. COULD’VE BEEN AN EMAIL

   Subtitle: “The unofficial office statistic.”

   Count likely candidates only if meeting summaries or notes support that judgment. Look for one-way status updates with no recorded decision or discussion. If there’s too little evidence, use a quick joke card with no count: “Somewhere, an email is wondering what could’ve been.”

   Keep individual meeting titles and organizers off this card.

4. INBOX INCOMING

   Reveal the number of emails received if the mailbox data supports an aggregate count. Add the busiest inbox day or month if you can verify it.

   Caption: “And somehow, there was still a follow-up.”

5. YOUR TOP TRACK

   Do a quick “And your #1 track was…” countdown.

   Reveal an original album cover titled “Incoming Call (Teams Remix)”. "Microsoft Teams feat. Your Calendar.” This is a scripted joke. Give it zero play-count claims.

   Drop in one short Teams incoming-call sting if I’ve supplied the audio or it’s available for use. Otherwise, make an original notification-style cue and caption it “[incoming Teams call].”

6. MOST PLAYED TOGETHER

   Reveal up to five top collaborators, using a consistent, explainable signal such as shared document activity or direct Teams interactions. Name the signal in the companion note. Use first names and their profile picture.

   Caption: “Every good album has guest artists.”

7. HEAVY ROTATION

   Reveal how many distinct files I edited or coauthored if supported. Feature up to three recurring files or projects based on observable activity. Use short, share-safe labels if filenames contain confidential details.

   Caption: “You opened it for one quick edit.”

8. YOUR AI GREATEST HIT

Set up the reveal with “Of all the things you asked Copilot, one kept coming back…”

Review my own Cowork requests and any other Copilot prompt history you can access from January 1, 2026 through today. Group requests by what I wanted Copilot to do, such as turning meeting notes into next steps, creating demos, polishing drafts, or building slides. Treat follow-ups within one task as part of that request so a long conversation doesn’t dominate the result.

Reveal the most recurring request as a punchy track title. Write a short caption that makes the habit recognizable.

9. THE ENCORE

   End with a screenshot-ready recap of three or four verified highlights, then close with “See you next year. The recurring invite is already on your calendar.”

   Keep coworker names, internal file names, and confidential project details off the recap card.

Deliver a finished 1080 × 1920 MP4 if video. Also put this in a LinkedIn Carousel format with images.
```
