# automations/

The business's own automated processes. One subfolder per process, each with its own README: what it does, how to run it, what it needs.

- `lead-listing/` — find leads with hot signals
- `cold-email-outbound/` — draft and send first emails
- `follow-up-sequence/` — check replies, send follow-ups
- `sending.md` — the on/off switch and limits for all sending

## Schedule (Claude cloud scheduled tasks)
| Task | When (your time zone) | Prospects' time | What |
|---|---|---|---|
| follow-ups | {{daily, e.g. 14:31}} | {{morning}} | replies check, due follow-ups |
| leads and first emails | {{weekdays, 3 hours after follow-ups}} | {{morning}} | lead-listing, then cold-email-outbound |

- Follow-ups run first so they get the daily cap before new emails.
- Keep at least 3 hours between the two (a 30-lead run takes a while), so they never run at the same time (both count today's sends and push to the repo).

Keep secrets in a `.env` file, never in this folder's code or docs.
