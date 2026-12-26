---
name: onboarding
description: First-run setup of this AIOS. Interview the owner about their business, fill context/ and CLAUDE.md, then hand over to the email-skill-pack skill's setup (lead generation first: hot signals, sending mailbox, interested-lead replies, Google Calendar, scheduled tasks; then the everyday inbox and inbound leads if wanted; then LinkedIn leads, DMs and posts) and walk through SETUP.md. Use when the user says "set me up", "onboard me", "start setup", or when {{...}} placeholders are still in the repo.
---

# Onboarding

Goal: replace every `{{...}}` placeholder with the owner's real answers, then get outbound running.
Find what's left with: `grep -rn "{{" --include=*.md . | grep -v .claude/skills/`

## Rules
- **Two messages from the owner, no more.**
  1. First message: their website, their first name, this quarter's one goal, and the first message from `.claude/skills/email-skill-pack/README.md` (step 2). Tell them their answers are the OK to create the scheduled tasks.
  2. Read the website and the connected tools, and fill in sections 1 to 6 yourself. Then one list to approve, marked "found" or "my suggestion", with only the questions you couldn't answer. "Say ok, or tell me what to change."
- The "Ask" lines below are what each file needs, not questions to send one by one.
- Write each file as soon as its answers are in. Keep files short: bullets, no fluff.
- Never invent facts, results, clients or numbers. "None yet" and "not sure" are fine answers; write them down as such.
- Don't ask about the owner personally beyond what the business files need (their first name for the email signature).
- Show the filled files at the end for a quick check.

## 1. Business and offer
Ask: business name, what you do and for whom (one line), how a client goes from first contact to result, price or range, any real results or case studies.
Write: `context/business/overview.md`, `context/offer/core-offer.md`, and `{{AGENCY_NAME}}` in `CLAUDE.md`.

## 2. Ideal client
Ask: type of business you sell to (with sub-types), company size, target countries, who decides to buy.
Write: `context/icp/ideal-client.md`.

## 3. Priorities
Ask: the one goal for this quarter, as a number if possible (e.g. "close 4 paid clients").
Write: `context/priorities/Q<n>-<YYYY>.md` for the current quarter (dates in the heading).

## 4. Voice
Ask: how should Claude write and talk to you? Offer a default: "Casual but professional. Short sentences. No em dashes. Bullet points over paragraphs."
Write: `{{VOICE}}` in `CLAUDE.md`.

## 5. Lead generation (email-skill-pack, outreach part)
Follow `.claude/skills/email-skill-pack/README.md`, "Setup steps for Claude", from step 3. Its details are in `outreach/references/setup.md`.
- It reads `context/` and `CLAUDE.md` first, so don't re-ask business, offer, ideal client or voice. It asks only for hot signals, the sending mailbox, interested-lead replies, and Google Calendar.
- It ends by creating the 4 scheduled tasks itself (lead finding, follow-ups, first emails, and one hourly email task). Tell the owner so before the questions; "no schedule" skips it. Onboarding isn't finished until all four exist (plus the LinkedIn task in section 7), or they said no.
- Walk through `SETUP.md` alongside it, ticking items as they're confirmed. The owner does the clicks; you give exact steps.

## 6. The rest of their email (optional)
They chose this in the first message. Do only the parts they picked.
- Inbox: `.claude/skills/email-skill-pack/references/setup.md`. Skip its step 7, leads are already covered here.
- Inbound leads: `.claude/skills/email-skill-pack/inbound/references/setup.md`. On the same mailbox as outreach: set `inbox_query: none` in `data/leads/profile.md`, so nobody gets two answers.
- No: they can say "set up my inbox" or "handle inbound leads" any time.

## 7. LinkedIn (on unless they say no)
In the first message, add one line: "I can also run your LinkedIn: daily lead list, ready DMs and posts. Say 'no LinkedIn' to skip."
Then follow `.claude/skills/linkedin-skill-pack/README.md`, "Setup steps for Claude", from step 3, inside the same two messages: its settings and sample posts go in the one list to approve. It makes one more scheduled task. `context/` answers its questions; an email lead list is imported.

## 8. Finish
- Confirm no `{{` is left (outside `.claude/skills/`).
- Remove the "Not set up yet" line from `CLAUDE.md`.
- Commit: "Onboarding: business context and outbound setup".
- Report: what's set, what's still waiting on the owner (from SETUP.md), and the first scheduled run time (from `data/leads/sending.md`).
