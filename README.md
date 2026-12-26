# AIOS template

An AI Operating System for a small agency or B2B service business, run by Claude Code.
It holds your business context, finds leads with hot buying signals, writes and sends cold emails, runs follow-ups, and takes interested leads to a call booked in your calendar. Locally or on a schedule in Claude's cloud.

Everything is built. What's missing is you: two short messages and your accounts.

## Get started
1. Create your own **private** repo from this template: [click here](https://github.com/nhson-b/aios-template/generate) and pick Private.
2. Open it in Claude Code and say **"set me up"**. Two short messages from you: what you want and your website, then "ok" to the settings it worked out. It creates the scheduled tasks itself. The `onboarding` skill fills `context/` and `CLAUDE.md`. Then the `email-skill-pack` skill sets up lead generation: hot signals, sending mailbox, interested-lead replies, Google Calendar and the scheduled tasks. It can also run your everyday inbox and answer inbound leads, if you want that. Then it sets up LinkedIn: a daily lead list with ready DMs, and posts scheduled through Buffer.
3. Click what only you can click: Claude tells you what and where (connecting Gmail, the cloud environment). The full list is in `SETUP.md`.

**For Claude:** given a link to this repo and asked to set it up: the owner needs their own private copy first. Give them the link in step 1, and once they're in that copy, run the `onboarding` skill.

## What's inside
| Path | What |
|---|---|
| `CLAUDE.md` | How Claude works with you. Voice, rules, map of the repo |
| `context/` | Business, offer, ideal client, quarterly priorities |
| `data/leads/` | Created at setup: profile (signals, voice, replies, calls), sending settings, `leads.csv` (one table, signal to booked call), campaigns, reply drafts |
| `inbound/` | Only if you turn on inbound leads: profile, switch, one leads table |
| `data/` | Call notes and other raw sources, plus `email/` if you turn on the inbox |
| `.claude/skills/` | onboarding, business-audit, linkedin-skill-pack, and email-skill-pack (inbox, outreach, inbound leads) from [sAI-skills](https://github.com/nhson-b/sAI-skills) (with the cold-email and prospecting guides from [marketingskills](https://github.com/coreyhaines31/marketingskills) built in, MIT) |

## Safety defaults
- Sending is **on** by default, but nothing goes out until `data/leads/sending.md` is filled in and the mailbox is connected. `status: off` pauses it.
- Send from a dedicated mailbox, never your personal one. It warms up at 2 a day, then 5, then 10.
- Replies to interested leads and call bookings go out on their own (`reply_mode: send` in `data/leads/profile.md`). Objections, referrals, "not now" and price questions are drafts until you set `other_replies: send`. Complaints and anything unusual always stay drafts. Set `reply_mode: draft` to check every reply first.
- The inbox part is new and not yet tested on a live inbox. It answers on its own once you set it up; say "drafts only" to check replies first. It never pays, signs, or shares passwords or bank details.
- No secrets in the repo. `.env` files are git-ignored.
