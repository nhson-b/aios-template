# Lead listing playbook

Goal: find businesses that fit the ICP and show a hot signal right now, and add them to `data/pipeline/leads.csv`.
Serves the current quarter's priority in `context/priorities/`.

## Inputs
- ICP: `context/icp/ideal-client.md`
- Hot signals: `context/icp/hot-signals.md`
- Company size and markets: from `ideal-client.md`.
- Run size: top up, don't stockpile. Hot signals go stale in weeks, so find only what sending can use.
  - Count ready leads in `data/pipeline/leads.csv`: status `new` or `drafted`, score `hot` or `warm`, a `contact_email`, country in `send_countries`.
  - Target: 2 days of sending, so 2 x today's cap from `automations/sending.md` (Ramp). Find enough to reach it, at most 20 per run.
  - Already at the target: skip the search and say so in the report.
  - Run by hand with no target given: 10.
- Market: countries in `send_countries` (`automations/sending.md`) first, since only those get emailed. Other ICP markets only to fill the run.

## 1. Search
Never log in to LinkedIn or scrape it, and don't get around job boards that block bots. Read only public pages and official APIs.

### 1a. Public job boards first (for hiring signals, no account needed)
If `context/icp/hot-signals.md` has a hiring signal, start here. Fetch the pages directly; they're public and don't need a login.

1. **Workable job search**: `https://jobs.workable.com/search?query=<role or business type>&location=<country>`.
   Use countries from `send_countries` only. Build queries from the roles in `hot-signals.md` and the business types in `ideal-client.md`.
2. **Greenhouse, Lever, Ashby**: find company job pages with web search, then read them.
   - Search: `site:job-boards.greenhouse.io <business type> <role>`, `site:jobs.lever.co <business type> <role>`, `site:jobs.ashbyhq.com <business type> <role>`. Add a country or city.
   - Once you know a company's board, its public API gives every open role with dates:
     - Greenhouse: `https://boards-api.greenhouse.io/v1/boards/<company>/jobs`
     - Lever: `https://api.lever.co/v0/postings/<company>?mode=json`
     - Ashby: `https://api.ashbyhq.com/posting-api/job-board/<company>`
   - Use these to confirm the signal (role, posting date, location) and to spot several roles at once, which is a stronger signal.

Rules for all of them:
- Skip recruitment agencies and ads "on behalf of a client". The company must be named and fit the ICP.
- Each result is a candidate only. Open the ad and the company's own site, then verify it in step 2. Use the ad URL as `signal_url`.
- If a site blocks access, note it in the report and move on. Don't try to get around it.

### 1b. Web search
Take the signal types, what they look like and the example queries from `context/icp/hot-signals.md`. Swap in each sub-type from `context/icp/ideal-client.md` and each target market.
Other good sources: public LinkedIn posts that are indexed, news, directories, company careers pages.

Prefer signals from the last 30 days. Older than 90 days: drop.

### 1c. Adzuna (optional)
Only if `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` are set in the environment (free key at developer.adzuna.com; exit code 2 means they're not set: skip silently).
```
python automations/lead-listing/adzuna_search.py --country gb --what "<business type>" --what-or "<roles from hot-signals.md>" --max-days 30
```
Run per country in `send_countries` (Adzuna codes: gb, au, nz, us, ca, ...), about 10 calls per run. Same rules as 1a.

## 2. Verify each lead
Keep a lead only if all are true:
- It fits the ICP in `ideal-client.md` (type, size, market).
- The signal is real: you opened the source page and it says what you claim.
- The company website exists.
- Company size fits the ICP. Check the LinkedIn company page size band, the team page, or job posts. Note the source in `notes`. If size can't be found, keep the lead and write `unknown`.

Then try to find the decision maker (founder, CEO, managing director) from the company site or public search. Leave contact fields empty if not found; never guess names or emails.
Only record an email that is published on the company's own site (founder/owner address, or hello@/info@ as fallback), and put that page in `email_source`.

### Score and confidence
Use the `prospecting` skill's rubric (`.claude/skills/prospecting/SKILL.md`, Phase 3 and 4):
- `hot`: ICP fit + hot signal from the last 30 days + decision maker found.
- `warm`: ICP fit + older or softer signal, or no decision maker yet.
- `cold`: loose fit or weak signal. Save only if the run is short on leads.
- Skip (don't save): outside the ICP, closed, or the signal can't be confirmed.

`confidence`: `high` = two independent sources, `medium` = one credible source, `low` = unclear. Follow the prospecting skill's Compliance Guardrails.

## 3. Save
Write a JSON array to a scratch file. One object per lead:

```json
{
  "score": "hot",
  "confidence": "medium",
  "company": "Example Digital",
  "website": "https://exampledigital.com",
  "service_type": "SEO",
  "company_size": "11-50",
  "country": "UK",
  "signal_type": "hiring",
  "signal": "Hiring an AI automation specialist to streamline client reporting",
  "signal_url": "https://...",
  "signal_date": "2026-12-10",
  "contact_name": "",
  "contact_title": "",
  "contact_linkedin": "",
  "contact_email": "",
  "email_source": "",
  "notes": ""
}
```

Required: `score`, `company`, `website`, `signal_type`, `signal`, `signal_url`.
`score`: `hot`, `warm` or `cold`. `confidence`: `high`, `medium` or `low`.
`signal_type` must be one of the slugs in `context/icp/hot-signals.md`.

Run:
```
python automations/lead-listing/add_leads.py <file.json>
```
The script dedupes by website domain, sets `date_found` and `status: new`, and appends to the CSV.

## 4. Report
- The script's summary line.
- Top 3 hot leads, one line each with why to contact them first.
- Any signal type that returned nothing, so the queries can be improved.

## Next step
Hot and warm leads go to `automations/cold-email-outbound/`.

## Status values
`new` > `drafted` > `contacted` > `replied` > `call_booked` > `won` / `lost` / `not_a_fit` / `do_not_contact`

`hold`: drafted but not sendable yet (country not in `send_countries`). Kept for later.
