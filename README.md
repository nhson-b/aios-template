# AIOS template

An AI Operating System for a small agency or B2B service business, run by Claude Code.
It holds your business context, finds leads with hot buying signals, writes and sends cold emails, runs follow-ups, and takes interested leads to a call booked in your calendar. Locally or on a schedule in Claude's cloud.

Everything is built. What's missing is you: the interview, your accounts, and your schedule.

## Get started
1. Create your own private repo from this template (GitHub: "Use this template").
2. Open it in Claude Code and say **"set me up"**. The `onboarding` skill interviews you and fills `context/` and `CLAUDE.md`. Then the `email-skill-pack` skill sets up lead generation: hot signals, sending mailbox, interested-lead replies, Google Calendar and the scheduled tasks. It can also run your everyday inbox and answer inbound leads, if you want that.
3. Finish the account steps in `SETUP.md` (sending mailbox, Gmail connector, private repo, cloud environment).

## What's inside
| Path | What |
|---|---|
| `CLAUDE.md` | How Claude works with you. Voice, rules, map of the repo |
| `context/` | Business, offer, ideal client, quarterly priorities |
| `data/leads/` | Created at setup: profile (signals, voice, replies, calls), sending settings, `leads.csv` (one table, signal to booked call), campaigns, reply drafts |
| `inbound/` | Only if you turn on inbound leads: profile, switch, one leads table |
| `data/` | Call notes and other raw sources, plus `email/` if you turn on the inbox |
| `.claude/skills/` | onboarding, business-audit, and email-skill-pack (inbox, outreach, inbound leads) from [sAI-skills](https://github.com/nhson-b/sAI-skills) (with the cold-email and prospecting guides from [marketingskills](https://github.com/coreyhaines31/marketingskills) built in, MIT) |

## Safety defaults
- Sending is **on** by default, but nothing goes out until `data/leads/sending.md` is filled in and the mailbox is connected. `status: off` pauses it.
- Send from a dedicated mailbox, never your personal one. It warms up at 2 a day, then 5, then 10.
- Replies to interested leads and call bookings go out on their own (`reply_mode: send` in `data/leads/profile.md`). Objections, referrals, "not now" and price questions are drafts until you set `other_replies: send`. Complaints and anything unusual always stay drafts. Set `reply_mode: draft` to check every reply first.
- The inbox part is new and not yet tested on a live inbox. It answers on its own once you set it up; say "drafts only" to check replies first. It never pays, signs, or shares passwords or bank details.
- No secrets in the repo. `.env` files are git-ignored.
