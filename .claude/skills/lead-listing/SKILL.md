---
name: lead-listing
description: Find new hot leads (ideal clients from context/icp showing hot signals) with web search and add them to data/pipeline/leads.csv. Use when the user asks to find leads, build a lead list, run lead-listing, or fill the pipeline.
---

# Lead listing

Follow `automations/lead-listing/PLAYBOOK.md` step by step. Short version:

1. Read `context/icp/ideal-client.md` and `context/icp/hot-signals.md`.
2. Ask nothing unless the user gave no target; default to 10 leads (scheduled runs top up to 2 days of sending, see the playbook), in the markets from `context/icp/ideal-client.md` (sendable `send_countries` first).
3. Search the web for hot signals (queries and rules in the PLAYBOOK).
4. Verify each lead: real business that fits the ICP, signal is real and recent, website works.
5. Write the leads as a JSON array to a scratch file, then run:
   `python automations/lead-listing/add_leads.py <file.json>`
6. Report the script's summary and the top 3 leads by signal strength.
