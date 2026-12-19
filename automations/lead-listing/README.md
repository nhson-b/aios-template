# lead-listing

Finds businesses that fit `context/icp/ideal-client.md` and show a hot signal from `context/icp/hot-signals.md`, and adds them to `data/pipeline/leads.csv`.

## How to run
Ask Claude: "find leads" or "run lead-listing" (optionally: how many, which market or service type).
Claude uses the `lead-listing` skill in `.claude/skills/`, which follows `PLAYBOOK.md`.

## Files
- `PLAYBOOK.md` — search queries, verification rules, output format
- `adzuna_search.py` — optional: searches Adzuna job ads once a key is set. Python 3.12, standard library only.
- `add_leads.py` — appends leads to the CSV, dedupes by domain. Python 3.12, standard library only.

## Needs
- Claude's web search and page reading. Job sources: Workable, Greenhouse, Lever, Ashby (public, no account).
- Optional: env vars `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` (free at developer.adzuna.com), set in the cloud environment's settings, never in the repo.
