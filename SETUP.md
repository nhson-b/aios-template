# Setup checklist

The `onboarding` skill walks through this, then hands over to the `email-skill-pack` skill's setup. Tick each item when done.

## 1. Interview (Claude does this)
- [ ] `context/business/overview.md`: who you are, what you do
- [ ] `context/offer/core-offer.md`: what you sell and how you deliver it
- [ ] `context/icp/ideal-client.md`: who you target, company size, markets
- [ ] `context/priorities/Q<n>-<YYYY>.md`: this quarter's goal
- [ ] `CLAUDE.md`: agency name and voice
- [ ] `data/leads/profile.md`: hot signals, reply mode, calendar and call settings (outreach setup)


## 2. Sending mailbox (you do this)
- [ ] Pick how to send (outreach setup asks): a free Gmail (no domain needed), or a mailbox on your own secondary domain.
- [ ] A dedicated mailbox for cold email. Never your personal one: a ban could hit it.
  Own domain: Google Workspace with SPF, DKIM and DMARC, checked by the skill before sending. No domain: a new free Gmail.
- [ ] Connect it in claude.ai as a Gmail connector (Settings > Connectors). Note which connector is which account.
- [ ] Connect Google Calendar for the calendar calls go in, so interested leads get booked.
- [ ] Postal address for the email footer. CAN-SPAM (US) and CASL (Canada) require one. A PO box or virtual mailbox works.
  No address? Outreach setup limits `send_countries` to markets that don't need one (not legal advice).
- [ ] `data/leads/sending.md` filled in by outreach setup. It warms up at 2 a day, then 5, then 10. `status` is on by default: sending starts once every field is filled.

## LinkedIn (optional, you connect)
- [ ] Slack, for the daily lists.
- [ ] The Gmail that gets LinkedIn's notification emails.
- [ ] Buffer with your LinkedIn profile, so posts publish themselves.

## 3. Repo and cloud (you do this)
- [ ] Push this repo to a private GitHub repo (it will hold leads).
- [ ] Install the Claude GitHub app on it so cloud sessions can read and push.
- [ ] Create a cloud environment with web access (job sites and company websites need it) and add this repo to it.

## 4. Scheduled tasks (Claude creates these)
Setup creates 4 email tasks itself (the everyday inbox included), plus 1 for LinkedIn unless you skip it. "No schedule" creates none. Times are in your prospects' zone:
- [ ] Lead finding: daily 4:31. Finds 100 leads a day by default, sends nothing. No connectors.
- [ ] Follow-ups: daily 7:31. Connector: the sending mailbox.
- [ ] First emails: daily 10:31, on the warm-up ramp. Connector: the sending mailbox.
- [ ] Email: every hour at :01. Check, sort, act (reply, nudge, book calls), report. Runs the everyday inbox too when that part is on. Connectors: the sending mailbox, the inquiry inbox if any, Google Calendar, and Slack if you want the report there.
- [ ] On each task: repo set, cloud environment set, no personal mailbox added.
- [ ] Model: Sonnet is enough and uses less of your plan's limits.
- [ ] Prompts saved in `data/leads/scheduled-tasks.md`, times in `data/leads/sending.md` under Schedule.
- [ ] Test: "Run now" on follow-ups first (safe while the table is empty), then lead finding.

## 5. Everyday inbox and inbound leads (optional)
- [ ] Inbox: connect the Gmail you really use, answer 3 questions, and the hourly email task from step 4 runs it too. No extra task.
- [ ] Inbound leads: connect the inbox, forms or WhatsApp. Setup creates its own hourly task at :07.
