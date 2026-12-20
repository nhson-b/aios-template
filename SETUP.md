# Setup checklist

The `onboarding` skill walks through this. Tick each item when done.

## 1. Interview (Claude does this)
- [ ] `context/business/overview.md`: who you are, what you do
- [ ] `context/offer/core-offer.md`: what you sell and how you deliver it
- [ ] `context/icp/ideal-client.md`: who you target, company size, markets
- [ ] `context/icp/hot-signals.md`: the signals that make a lead worth contacting now
- [ ] `context/priorities/Q<n>-<YYYY>.md`: this quarter's goal
- [ ] `CLAUDE.md`: agency name and voice
- [ ] `.claude/product-marketing.md`: proof you can honestly claim (or "none yet")

## 2. Sending mailbox (you do this)
- [ ] A dedicated mailbox for cold email. Never your personal one: a ban could hit it.
  Best: Google Workspace on a secondary domain with SPF, DKIM and DMARC. Cheapest: a new free Gmail at 2 emails a day.
- [ ] Warm it up before scaling. Start `daily_cap_total` at 2.
- [ ] Connect it in claude.ai as a Gmail connector (Settings > Connectors). Note which connector is which account.
- [ ] Postal address for the email footer. CAN-SPAM (US) and CASL (Canada) require one. A PO box or virtual mailbox works.
  No address? Limit `send_countries` to markets that only need sender identity and an opt-out (the interview covers this; not legal advice).
- [ ] Fill `automations/sending.md`, then set `status: on`.

## 3. Repo and cloud (you do this)
- [ ] Push this repo to a private GitHub repo.
- [ ] Install the Claude GitHub app on it so cloud sessions can read and push.
- [ ] Create a cloud environment with web access (job sites and company websites need it) and add this repo to it.
- [ ] Optional: free Adzuna API key as env vars `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` in that environment, for more job-ad leads.

## 4. Scheduled tasks
- [ ] Follow-ups: daily, before the lead task, so follow-ups get the daily cap first.
- [ ] Leads and first emails: weekdays, timed for your prospects' morning, at least 1 hour after follow-ups so the two never run at once.
- [ ] Write both times in the Schedule table in `automations/README.md`.
- [ ] On each task: repo set, cloud environment set, the sending Gmail connector added (only that one).
- [ ] Model: Sonnet is enough and uses less of your plan's limits.
- [ ] Test: "Run now" on follow-ups first (safe while the pipeline is empty), then the lead task.
