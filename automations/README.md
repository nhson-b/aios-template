# automations/

The business's own automated processes, one subfolder each, with a README: what it does, how to run it, required env vars.

Outbound email (leads, first emails, follow-ups, scheduled runs) is not here: it runs from the `email-outbound` skill (`.claude/skills/email-outbound/`), with its state in `outbound/`.

Keep secrets in a `.env` file, never in this folder's code or docs.
