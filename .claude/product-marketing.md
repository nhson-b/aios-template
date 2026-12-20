# Product marketing context

The prospecting and cold-email skills read this file first. The source of truth is `context/`; read these files instead of asking the user:

- `context/business/overview.md` — what the business is
- `context/offer/core-offer.md` — the offer
- `context/icp/ideal-client.md` — who we target, size and markets
- `leads/profile.md` — the hot signals that make a lead worth contacting now, the voice, replies and calls
- `context/priorities/` — the current quarter's file sets the goal

Defaults:
- Prospecting branch: {{B2B_OR_B2C}}, scored with the hot signals as the buying signal.
- Market: see `context/icp/ideal-client.md` and `send_countries` in `leads/sending.md`.
- Proof: {{PROOF}}. Don't invent results, clients or numbers. Use proof slots only once a real one exists in `context/offer/`.
- Voice: follow the Voice section of `CLAUDE.md`. Cold emails and follow-ups send on autopilot when drafted, gated by `leads/sending.md`. Replies to interested leads go out on autopilot too (`leads-generation`, `reply_mode: send`); pricing, complaints and anything unusual stay drafts.
