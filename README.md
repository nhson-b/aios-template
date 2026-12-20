# AIOS template

An AI Operating System for a small agency or B2B service business, run by Claude Code.
It holds your business context, finds leads with hot buying signals, writes and sends cold emails, runs follow-ups, and takes interested leads to a call booked in your calendar. Locally or on a schedule in Claude's cloud.

Everything is built. What's missing is you: the interview, your accounts, and your schedule.

## Get started
1. Create your own private repo from this template (GitHub: "Use this template").
2. Open it in Claude Code and say **"set me up"**. The `onboarding` skill interviews you and fills `context/` and `CLAUDE.md`. Then the `email-leads-generation` skill sets up lead generation: hot signals, sending mailbox, interested-lead replies, Google Calendar and the scheduled tasks.
3. Finish the account steps in `SETUP.md` (sending mailbox, Gmail connector, private repo, cloud environment).

## What's inside
| Path | What |
|---|---|
| `CLAUDE.md` | How Claude works with you. Voice, rules, map of the repo |
| `context/` | Business, offer, ideal client, quarterly priorities |
| `leads/` | Created at setup: profile (signals, voice, replies, calls), sending settings, `leads.csv` (one table, signal to booked call), campaigns, reply drafts |
| `data/` | Call notes and other raw sources |
| `automations/` | Room for your other automated processes |
| `.claude/skills/` | onboarding, and email-leads-generation from [sAI-skills](https://github.com/nhson-b/sAI-skills) (with the cold-email and prospecting guides from [marketingskills](https://github.com/coreyhaines31/marketingskills) built in, MIT) |

## Safety defaults
- Sending is **on** by default, but nothing goes out until `leads/sending.md` is filled in and the mailbox is connected. `status: off` pauses it.
- Send from a dedicated mailbox, never your personal one. It warms up at 2 a day, then 5, then 10.
- Replies to interested leads and call bookings go out on their own (`reply_mode: send` in `leads/profile.md`). Pricing, complaints and anything unusual stay drafts. Set `reply_mode: draft` to check every reply first.
- No secrets in the repo. `.env` files are git-ignored.
