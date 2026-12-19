# Sending config (autopilot)

The cold-email-outbound and follow-up-sequence automations send email on their own when a draft is done.
They only send when `status` is `on` and every field below is filled in (`postal_address` may stay empty, see `send_countries`). Otherwise they draft and report what's missing.

status: off
from_account:
gmail_connector:
sender_name:
postal_address:
send_countries:
opt_out_line: Not relevant? Reply "unsubscribe" and I won't email again.
daily_cap_total: 2
daily_cap_new: 2
daily_cap_followups: 2

## Warm-up
Keep `daily_cap_total` at 2 while a new sending account warms up.
Raise it slowly (for example +2 a week) only while bounces stay under 2% and nothing lands in spam. Long-term target: 10 new a day.

## Field notes
- `from_account`: the address the Gmail connector sends from. Use a dedicated sending account, never the user's personal Gmail, so a ban can't hit it.
- `gmail_connector`: the claude.ai Gmail connector for that account (its name and tool prefix, e.g. `Gmail 1a2b3c4d`, tools `mcp__Gmail_1a2b3c4d__*`). Never send from any other connected Gmail account.
- `sender_name`: the signature. A person's first name, then the business name on the next line. Never only the business name.
- `postal_address`: a real postal address where the business gets mail. CAN-SPAM (US) and CASL (Canada) require it in every commercial email. A PO box or a paid virtual mailbox works. Never a home address the user hasn't approved.
- `send_countries`: the only countries emailed. If `postal_address` is empty, list only countries that don't require one. Leads in any other country get status `hold` (not sent, not dropped) until they can be sent.
- `opt_out_line`: goes at the bottom of every email, plain text.
- `daily_cap_total`: the most emails sent per day across all runs. Count today's sends (`last_contacted` = today in `data/pipeline/leads.csv`) before sending. Follow-ups go first, new emails fill what's left.
- `daily_cap_new` / `daily_cap_followups`: per-type limits inside the total.

## Rules every send follows
- Send with the Gmail connector for `from_account`, plain text, no links or images, open/click tracking off.
- Space sends at least 2 minutes apart.
- Never send to: a lead whose `country` isn't in `send_countries`; a lead with status `hold`, `replied`, `do_not_contact`, `not_a_fit`, `lost` or `call_booked`; a country that needs prior consent (Germany, Italy); a UK sole trader or partnership.
- One contact per company. Never send the same step twice.
- If Gmail returns an error or a bounce rate above 2% shows up, stop sending, set `status: off`, and report.
- After each send: update the lead in `data/pipeline/leads.csv` (`status`, `step`, `last_contacted`) and log the send time under the draft.
