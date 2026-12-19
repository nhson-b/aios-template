# lead-listing

Finds businesses that fit `context/icp/ideal-client.md` and show a hot signal from `context/icp/hot-signals.md`, and adds them to `data/pipeline/leads.csv`.

## How to run
Ask Claude: "find leads" or "run lead-listing" (optionally: how many, which market or service type).
Claude uses the `lead-listing` skill in `.claude/skills/`, which follows `PLAYBOOK.md`.

## Files
- `PLAYBOOK.md` — search queries, verification rules, output format
- `add_leads.py` — appends leads to the CSV, dedupes by domain. Python 3.12, standard library only.

## Needs
No API keys. Uses Claude's web search.
