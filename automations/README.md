# automations/

The business's own automated processes, one subfolder each, with a README: what it does, how to run it, required env vars.

Outbound email (leads, first emails, follow-ups, scheduled runs) is not here: it runs from the `email-leads-generation` skill (`.claude/skills/email-leads-generation/`), with its state in `leads/`.

Keep secrets in a `.env` file, never in this folder's code or docs.
