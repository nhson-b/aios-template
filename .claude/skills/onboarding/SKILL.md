---
name: onboarding
description: First-run setup of this AIOS. Interview the owner about their business, fill context/, CLAUDE.md and .claude/product-marketing.md, then hand over to the email-outbound skill's setup (hot signals, sending mailbox, scheduled tasks) and walk through SETUP.md. Use when the user says "set me up", "onboard me", "start setup", or when {{...}} placeholders are still in the repo.
---

# Onboarding

Goal: replace every `{{...}}` placeholder with the owner's real answers, then get outbound running.
Find what's left with: `grep -rn "{{" --include=*.md . | grep -v .claude/skills/`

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

## 3. Priorities
Ask: the one goal for this quarter, as a number if possible (e.g. "close 4 paid clients").
Write: `context/priorities/Q<n>-<YYYY>.md` for the current quarter (dates in the heading).

## 4. Voice
Ask: how should Claude write and talk to you? Offer a default: "Casual but professional. Short sentences. No em dashes. Bullet points over paragraphs."
Write: `{{VOICE}}` in `CLAUDE.md`.

## 5. Outbound (email-outbound skill)
Run the `email-outbound` skill's setup (`.claude/skills/email-outbound/references/setup.md`).
- It reads `context/` and `CLAUDE.md` first, so don't re-ask business, offer, ideal client or voice. It asks only for hot signals, the sending mailbox, and the schedule.
- It ends with the scheduled-task question and creates the two tasks if the owner says yes.
- Walk through `SETUP.md` alongside it, ticking items as they're confirmed. The owner does the clicks; you give exact steps.

## 6. Interested leads to booked calls (leads-onboarding skill)
Run the `leads-onboarding` skill's setup (`.claude/skills/leads-onboarding/references/setup.md`). It takes every positive reply from email-outbound (and any inbound inquiries) to a call booked in Google Calendar.
- It reuses `context/` and `outbound/`, and asks only what's new: inquiry inbox (if any), reply mode, calendar and call settings, and its own scheduled task.
- Its scheduled check runs after the outbound follow-up task, so today's positive replies get answered today.

## 7. Finish
- Confirm no `{{` is left (outside `.claude/skills/`).
- Remove the "Not set up yet" line from `CLAUDE.md`.
- Commit: "Onboarding: business context and outbound setup".
- Report: what's set, what's still waiting on the owner (from SETUP.md), and the first scheduled run time (from `outbound/sending.md`).
