# automations/

The business's own automated processes. One subfolder per process, each with its own README: what it does, how to run it, what it needs.

- `lead-listing/` — find leads with hot signals
- `cold-email-outbound/` — draft and send first emails
- `follow-up-sequence/` — check replies, send follow-ups
- `sending.md` — the on/off switch and limits for all sending

Keep secrets in a `.env` file, never in this folder's code or docs.
