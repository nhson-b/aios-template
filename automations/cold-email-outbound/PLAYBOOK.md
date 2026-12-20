# Cold email outbound playbook

Goal: turn hot and warm leads into personalized first emails and send them on autopilot once drafted.
Serves the current quarter's priority in `context/priorities/`.
Skill: `.claude/skills/cold-email/` (read its SKILL.md first; context comes from `.claude/product-marketing.md`).

## Before the first send (one-time setup, user does this)
From the cold-email skill, "Before You Send":
- Send from a secondary domain, never the main business domain. SPF, DKIM and DMARC set up.
- Warm the mailbox for 3 to 4 weeks before cold sending.
- Every email has the plain-text opt-out line and the business postal address from `automations/sending.md`.
- Turn off open and click tracking. Measure replies.
- Only leads in `send_countries` (`automations/sending.md`) are sent. Draft the rest, then set their status to `hold`.
- Germany and Italy need prior consent, B2B included. UK sole traders and partnerships need consent. Skip those leads. See `.claude/skills/prospecting/references/compliance.md`.

Sending is gated by `automations/sending.md`: until its `status` is `on` and every field is filled, the automation only drafts.

## 1. Pick leads
Daily target: as many first-email drafts as `daily_cap_new` in `automations/sending.md` (follows its Ramp: 2, then 5, then 10). Long-term goal: 10 a day.
From `data/pipeline/leads.csv`: `status` = `new`, `score` = `hot` or `warm`, and a `contact_email` with an `email_source`.
Leads with no email: list them in the report as "needs contact" and leave them `new`.

## 2. One campaign per signal
Group leads by `signal_type`. Each group is one campaign, named `YYYY-MM-<signal_type>` (e.g. `2027-01-hiring`).
Per the cold-email skill ("Writing for a List"), each campaign gets its own sequence: the problem they would name, in their words. Run the swap test.

Starting angle per signal: link each signal in `context/icp/hot-signals.md` to the part of the offer (`context/offer/core-offer.md`) that solves it. The skill decides the final copy.

Play: pick the best fit from `cold-email/references/outbound-plays.md` for the offer. For services and agencies, "Value-first teardown" usually fits: offer a short teardown that leads into the first call.

## 3. Write
For each campaign, write `data/pipeline/campaigns/<campaign>/sequence.md`:
- Step 1 in the variant slots from the skill's "Run It as Experiments". Skip V3 (proof plus call ask) until there is a real proof point in `context/offer/`.
- Steps 2 to 5 follow `automations/follow-up-sequence/PLAYBOOK.md`.

Then `data/pipeline/campaigns/<campaign>/drafts.md`: one personalized step-1 email per lead, with subject, body, variant slot, and the lead's domain. The personalization must come from the lead's real `signal` and `signal_url`. Never invent facts, results or clients.

Follow the cold-email skill's Quality Check and What to Avoid, plus the CLAUDE.md Voice (no em dashes).

## 4. Send (autopilot)
- After drafting, set each lead's `status` = `drafted`, `campaign` = the campaign name, `step` = `0`. This stops the next run from drafting the same lead twice.
- Read `automations/sending.md`. If `status` is `on` and every field is filled, send each `drafted` lead's step-1 email with the Gmail connector, following that file's rules and `daily_cap_new`. The user's standing instruction is to send without waiting for approval.
- Each email ends with `sender_name`, the `opt_out_line` and the `postal_address`.
- After each send: `status` = `contacted`, `step` = `1`, `last_contacted` = send date (YYYY-MM-DD), and add `Sent: <date time UTC>` under that lead's draft.
- If sending is off or a field is missing: leave leads `drafted` and say what's missing in the report.

## 5. Report
- Drafts written per campaign, and leads skipped with why (no email, consent country, etc.).
- Emails sent, and anything blocking sends (sending config, setup checklist).
