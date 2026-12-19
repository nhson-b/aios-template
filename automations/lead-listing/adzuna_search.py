"""Search Adzuna job ads for hiring signals and print compact results.

Usage:
    python automations/lead-listing/adzuna_search.py --country gb --what "marketing agency" --what-or "automation AI data operations"
    python automations/lead-listing/adzuna_search.py --country au --what "digital agency" --max-days 30 --pages 2

Countries: gb (UK), au (Australia), nz (New Zealand), and other Adzuna country codes.
Needs env vars ADZUNA_APP_ID and ADZUNA_APP_KEY (free key: https://developer.adzuna.com).
Keys live in the cloud environment's settings, never in this repo.

Output: one JSON object per line (company, title, location, date, url, snippet),
already filtered to drop recruitment agencies and ads with no named company.
Every result is only a lead candidate: open the ad and the company site before saving it.
"""

import argparse
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.adzuna.com/v1/api/jobs/{country}/search/{page}"
RECRUITER_WORDS = re.compile(
    r"recruit|staffing|talent (solutions|partners)|headhunt|personnel|resourcing|\bconsultancy ltd\b",
    re.I,
)
EXCLUDE_DEFAULT = "recruitment recruiter staffing"


def fetch(country: str, page: int, params: dict) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v not in ("", None)})
    url = API.format(country=country, page=page) + "?" + query
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:300]
        sys.exit(f"Adzuna HTTP {e.code}: {body}")
    except urllib.error.URLError as e:
        sys.exit(f"Adzuna unreachable: {e.reason}. Is api.adzuna.com allowed in this environment?")


def clean(text: str, limit: int = 240) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    return re.sub(r"\s+", " ", text).strip()[:limit]


def to_rows(data: dict, country: str) -> list[dict]:
    rows = []
    for job in data.get("results", []):
        company = clean((job.get("company") or {}).get("display_name", ""), 120)
        if not company or company.lower() in {"unknown", "confidential", "private"}:
            continue
        if RECRUITER_WORDS.search(company):
            continue
        rows.append(
            {
                "company": company,
                "title": clean(job.get("title", ""), 120),
                "location": clean((job.get("location") or {}).get("display_name", ""), 80),
                "country": country,
                "date": (job.get("created") or "")[:10],
                "url": job.get("redirect_url", ""),
                "category": (job.get("category") or {}).get("label", ""),
                "snippet": clean(job.get("description", "")),
            }
        )
    return rows


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--country", default="gb", help="Adzuna country code: gb, au, nz, ...")
    p.add_argument("--what", default="", help="all of these words")
    p.add_argument("--what-or", default="", help="any of these words")
    p.add_argument("--what-phrase", default="", help="this exact phrase")
    p.add_argument("--what-exclude", default=EXCLUDE_DEFAULT, help="none of these words")
    p.add_argument("--title-only", default="", help="words that must be in the job title")
    p.add_argument("--where", default="", help="location, e.g. London")
    p.add_argument("--max-days", type=int, default=30, help="only ads newer than this")
    p.add_argument("--pages", type=int, default=1, help="pages of 50 results (keep low: free tier limits)")
    p.add_argument("--from-file", help="read a saved Adzuna JSON response instead of calling the API (testing)")
    args = p.parse_args()

    if args.from_file:
        with open(args.from_file, encoding="utf-8") as f:
            pages = [json.load(f)]
    else:
        app_id, app_key = os.environ.get("ADZUNA_APP_ID"), os.environ.get("ADZUNA_APP_KEY")
        if not app_id or not app_key:
            print("ADZUNA_APP_ID / ADZUNA_APP_KEY not set. Skip Adzuna and use web search.", file=sys.stderr)
            return 2
        params = {
            "app_id": app_id,
            "app_key": app_key,
            "what": args.what,
            "what_or": args.what_or,
            "what_phrase": args.what_phrase,
            "what_exclude": args.what_exclude,
            "title_only": args.title_only,
            "where": args.where,
            "max_days_old": args.max_days,
            "results_per_page": 50,
            "sort_by": "date",
        }
        pages = []
        for page in range(1, max(1, args.pages) + 1):
            pages.append(fetch(args.country, page, params))
            if len(pages[-1].get("results", [])) < 50:
                break
            time.sleep(1)

    seen, total = set(), 0
    for data in pages:
        total += len(data.get("results", []))
        for row in to_rows(data, args.country):
            key = (row["company"].lower(), row["title"].lower())
            if key in seen:
                continue
            seen.add(key)
            print(json.dumps(row, ensure_ascii=False))
    print(f"# {len(seen)} kept of {total} ads ({args.country})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
