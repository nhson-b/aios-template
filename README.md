# AIOS template

An AI Operating System for a small agency or B2B service business, run by Claude Code.
It holds your business context, finds leads with hot buying signals, writes and sends cold emails, and runs follow-ups. Locally or on a schedule in Claude's cloud.

Everything is built. What's missing is you: the interview, your accounts, and your schedule.

## Get started
1. Create your own private repo from this template (GitHub: "Use this template").
2. Open it in Claude Code and say **"set me up"**. The `onboarding` skill interviews you, fills `context/`, `CLAUDE.md` and `automations/sending.md`, then walks you through `SETUP.md`.
3. Finish the account steps in `SETUP.md` (sending mailbox, Gmail connector, cloud environment, scheduled tasks).

## What's inside
| Path | What |
|---|---|
| `CLAUDE.md` | How Claude works with you. Voice, rules, map of the repo |
| `context/` | Business, offer, ideal client, hot signals, quarterly priorities |
| `data/pipeline/` | `leads.csv` and one folder per email campaign |
| `automations/` | lead-listing, cold-email-outbound, follow-up-sequence, and the `sending.md` switch |
| `.claude/skills/` | onboarding, lead-listing, plus prospecting and cold-email from [marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT) |

## Safety defaults
- Sending is **off** until `automations/sending.md` is filled in and switched on.
- Send from a dedicated mailbox, never your personal one. Start at 2 emails a day.
- Replies to prospects are drafted, never sent automatically.
- No secrets in the repo. `.env` files are git-ignored.
