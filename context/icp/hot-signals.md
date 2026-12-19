# Hot signals

A lead is hot when it shows one or more of these. Each signal has a slug (used as `signal_type` in `data/pipeline/leads.csv`), what it looks like, and example search queries.
`automations/lead-listing/add_leads.py` only accepts the slugs listed here, one per line in the format "- `slug`: ...".

- `{{signal_slug_1}}`: {{what it looks like}}. Queries: {{example queries}}
- `{{signal_slug_2}}`: {{what it looks like}}. Queries: {{example queries}}

Examples from an agency setup (delete or adapt):
- `hiring`: job post for an AI, automation, data, ops or other role the offer can cover.
- `overloaded`: owner or staff posting about being at capacity, a waitlist, burnout.
- `lead_overflow`: can't keep up with inbound leads.
- `lead_shortage`: struggling to find clients.
