---
name: onboarding
description: First-run setup of this AIOS. Interview the owner about their business, fill context/, CLAUDE.md, .claude/product-marketing.md and automations/sending.md, then walk them through SETUP.md (sending mailbox, Gmail connector, cloud environment, scheduled tasks). Use when the user says "set me up", "onboard me", "start setup", or when {{...}} placeholders are still in the repo.
---

# Onboarding

Goal: replace every `{{...}}` placeholder with the owner's real answers, then get the automations running.
Find what's left with: `grep -rn "{{" --include=*.md . | grep -v references/`

## Rules
- Ask in small batches (3 to 5 questions), plain words, one topic at a time. Offer examples so answers are quick.
- Write each file as soon as its answers are in. Keep files short: bullets, no fluff.
- Never invent facts, results, clients or numbers. "None yet" and "not sure" are fine answers; write them down as such.
- Don't ask about the owner personally beyond what the business files need (their first name for the email signature).
- Show the filled files at the end for a quick check.

## 1. Business and offer
Ask: business name, what you do and for whom (one line), how a client goes from first contact to result, price or range, any real results or case studies.
Write: `context/business/overview.md`, `context/offer/core-offer.md`, and `{{AGENCY_NAME}}` in `CLAUDE.md`.
Set `{{PROOF}}` and `{{B2B_OR_B2C}}` in `.claude/product-marketing.md`.

## 2. Ideal client
Ask: type of business you sell to (with sub-types), company size, target countries, who decides to buy.
Write: `context/icp/ideal-client.md`.

## 3. Hot signals
Ask: what makes a lead worth contacting this week rather than someday? Offer the agency examples in the file as a start.
For each signal write a slug (lowercase, underscores), what it looks like, and 2 or 3 example web search queries.
Write: `context/icp/hot-signals.md`, then delete its "Examples from an agency setup" block.
Check: `python automations/lead-listing/add_leads.py --help` runs, and the slugs load (the script refuses to run with none).

## 4. Priorities
Ask: the one goal for this quarter, as a number if possible (e.g. "close 4 paid clients").
Write: `context/priorities/Q<n>-<YYYY>.md` for the current quarter (dates in the heading).

## 5. Voice
Ask: how should Claude write and talk to you? Offer a default: "Casual but professional. Short sentences. No em dashes. Bullet points over paragraphs."
Write: `{{VOICE}}` in `CLAUDE.md`.

## 6. Sending (automations/sending.md)
Explain, then ask:
- Sending mailbox: a dedicated one, never the personal inbox. Which address? Is it connected in claude.ai as a Gmail connector? Load the Gmail tools and match each connector's account address to find the right one; write its name and tool prefix in `gmail_connector`.
- First name for the signature: `sender_name` = first name, then the business name on the next line.
- Postal address for the footer (US and Canada require one). A PO box or virtual mailbox works. If they have none, explain the trade-off and set `send_countries` to markets that only need sender identity and an opt-out (say this is not legal advice). Otherwise `send_countries` = their target markets.
- Keep caps at 2 a day while warming up.
Leave `status: off`. Switch it to `on` only when the owner says so and every needed field is filled.

## 7. Accounts and schedule (SETUP.md)
Walk through `SETUP.md` sections 2 to 4, ticking items as they're confirmed. The owner does the clicks; you give exact steps.
If this session has the scheduled-task tools, offer to create the two tasks (follow-ups daily, then leads and first emails on weekdays at least 1 hour later, both in the prospects' morning; avoid exact :00 and :30 minutes) and fill the Schedule table in `automations/README.md`. Remind them to set the repo, the cloud environment and the sending Gmail connector on each task, and suggest Sonnet.
Test with "Run now" on follow-ups first, then the lead task, and read both reports.

## 8. Finish
- Confirm no `{{` is left (outside `.claude/skills/*/references/`).
- Remove the "Not set up yet" line from `CLAUDE.md`.
- Commit: "Onboarding: business context and sending config".
- Report: what's set, what's still waiting on the owner (from SETUP.md), and the first scheduled run time.
