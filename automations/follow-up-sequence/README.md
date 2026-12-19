# follow-up-sequence

Finds contacted leads whose next follow-up is due, checks Gmail for replies, sends steps 2 to 5 (day 3, 7, 14, 21+) on autopilot via `automations/sending.md`, and stops the sequence when a lead replies.

## How to run
Ask Claude: "run follow-ups" or "who's due for a follow-up".

## Files
- `PLAYBOOK.md` — cadence, reply handling, stop rules
- `due_followups.py` — lists leads due today from `data/pipeline/leads.csv`. Python 3.12, standard library only.

## Uses
Skill `.claude/skills/cold-email/` (from marketingskills, MIT).
