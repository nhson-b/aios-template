# Setup checklist

The `onboarding` skill walks through this, then hands over to the `email-leads-generation` skill's setup. Tick each item when done.

## 1. Interview (Claude does this)
- [ ] `context/business/overview.md`: who you are, what you do
- [ ] `context/offer/core-offer.md`: what you sell and how you deliver it
- [ ] `context/icp/ideal-client.md`: who you target, company size, markets
- [ ] `context/priorities/Q<n>-<YYYY>.md`: this quarter's goal
- [ ] `CLAUDE.md`: agency name and voice
- [ ] `leads/profile.md`: hot signals, reply mode, calendar and call settings (email-leads-generation setup)


## 2. Sending mailbox (you do this)
- [ ] Pick how to send (email-leads-generation setup asks): a free Gmail (no domain needed), or a mailbox on your own secondary domain.
- [ ] A dedicated mailbox for cold email. Never your personal one: a ban could hit it.
  Own domain: Google Workspace with SPF, DKIM and DMARC, checked by the skill before sending. No domain: a new free Gmail.
- [ ] Connect it in claude.ai as a Gmail connector (Settings > Connectors). Note which connector is which account.
- [ ] Connect Google Calendar for the calendar calls go in, so interested leads get booked.
- [ ] Postal address for the email footer. CAN-SPAM (US) and CASL (Canada) require one. A PO box or virtual mailbox works.
  No address? email-leads-generation setup limits `send_countries` to markets that don't need one (not legal advice).
- [ ] `leads/sending.md` filled in by email-leads-generation setup. It warms up at 2 a day, then 5, then 10. `status` is on by default: sending starts once every field is filled.

## 3. Repo and cloud (you do this)
- [ ] Push this repo to a private GitHub repo (it will hold leads).
- [ ] Install the Claude GitHub app on it so cloud sessions can read and push.
- [ ] Create a cloud environment with web access (job sites and company websites need it) and add this repo to it.

## 4. Scheduled tasks (email-leads-generation setup does this)
- [ ] Setup asks "Do you want this to run on its own every day?" Yes creates the tasks: find leads daily (100 a day by default, sends nothing), follow-ups daily, then first emails daily at least 3 hours later on the warm-up ramp, in your prospects' morning.
- [ ] Interested leads: daily, 1 hour after follow-ups (or every 1 to 2 hours). Connectors: the sending mailbox, the inquiry inbox if any, and Google Calendar.
- [ ] On each outbound task: repo set, cloud environment set, only the sending Gmail connector added.
- [ ] Model: Sonnet is enough and uses less of your plan's limits.
- [ ] Times written in `leads/sending.md` under Schedule.
- [ ] Test: "Run now" on follow-ups first (safe while the pipeline is empty), then the lead task.
