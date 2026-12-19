# cold-email-outbound

Writes personalized first cold emails for hot and warm leads in `data/pipeline/leads.csv`, one campaign per hot signal. Sends on autopilot once drafted, gated by `automations/sending.md` (Gmail connector).

## How to run
Ask Claude: "write cold emails for new leads" or "run cold-email-outbound".

## Files
- `PLAYBOOK.md` — setup checklist, campaign rules, draft format
- Output: `data/pipeline/campaigns/<campaign>/sequence.md` and `drafts.md`

## Uses
- Skill `.claude/skills/cold-email/` (from marketingskills, MIT)
- Context `.claude/product-marketing.md`

## Needs
A secondary sending domain with SPF/DKIM/DMARC, warmed 3 to 4 weeks. No API keys yet.
