# Follow-up sequence playbook

Goal: send the right follow-up at the right time to every contacted lead, and stop the moment they reply.
Skill: `.claude/skills/cold-email/` (`references/follow-up-sequences.md` and `references/reply-handling.md`).

## Cadence
5 emails total, gaps growing:

| Step | Day | Angle |
|---|---|---|
| 1 | 0 | First email (from cold-email-outbound) |
| 2 | 3 | Different angle, one new piece of value |
| 3 | 7 | Proof from a similar company. No proof yet: a one-line question about their setup |
| 4 | 14 | A useful insight or resource, worth reading even without replying |
| 5 | 21+ | Breakup, 1/2/3 numbered format |

Send Tuesday to Thursday, 9 to 11 AM or 1 to 3 PM in the lead's time zone.
Each step stands alone, adds one new thing, and never repeats a proof point. Never "just checking in".

## 1. Check replies first
Before drafting anything, search the sending Gmail account (Gmail connector) for replies from every `contacted` lead's `contact_email` since their `last_contacted`. Also take any replies the user pasted.
Classify each reply (from `reply-handling.md`): positive, information request, objection, not now, referral, out of office, unsubscribe.
- Any reply: stop the sequence. `status` = `replied` (or `do_not_contact` for unsubscribe, `not_a_fit` for a clear no).
- Positive or information request: don't auto-reply. Draft an answer (two times and a booking link only from the user's real calendar or booking page, else `[two available times]` and `[booking link]`), save it as a Gmail draft, and put it at the top of the report so the user answers fast. Goal: the discovery call. On booking: `status` = `call_booked`.
- Unsubscribe or "stop": `status` = `do_not_contact`, never email again.
- Out of office: pause, don't stop. Note the return date in `notes`.

## 2. Find who is due
```
python automations/follow-up-sequence/due_followups.py
```
Lists leads with `status` = `contacted` whose next step is due.

## 3. Draft
Write each due step from the campaign's `data/pipeline/campaigns/<campaign>/sequence.md`, personalized per lead.
Append drafts to `data/pipeline/campaigns/<campaign>/followups-YYYY-MM-DD.md`.

## 4. Send (autopilot)
If `automations/sending.md` has `status: on` and every field filled, send each due follow-up with the Gmail connector as a reply in the lead's existing thread, following that file's rules and `daily_cap_followups`. Otherwise leave the drafts and report what's missing.
After each send: `step` = the step sent, `last_contacted` = send date, and add `Sent: <date time UTC>` under the draft.
After step 5 (breakup) with no reply: `status` = `lost`. Honor the breakup: no more contact. A "check back in 3 months" reply: `status` = `replied`, add the date to `notes`.
