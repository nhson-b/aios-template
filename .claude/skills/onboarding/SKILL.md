---
name: onboarding
description: First-run setup of this AIOS. Learns the business - reads what exists, interviews the owner about the rest, and fills context/ and CLAUDE.md. Use when the user says "set me up", "onboard me", "start setup", or when {{...}} placeholders are still in the repo.
---

# Onboarding

Goal: replace every `{{...}}` placeholder with real answers, so any skill added later needs no basics asked again.
Find what's left with: `grep -rn "{{" --include=*.md . | grep -v .claude/skills/`

## Steps
1. **Ask for the website** (or a few lines on the business). Nothing else yet.
2. **Read** it, plus any files here and connected tools. Fill in what you can.
3. **Interview for the gaps.** Rounds of up to 5 questions, plain words, each with a suggested answer. Skip what you already know. Accept "don't know" and write it down as such.
4. **Write** each file as soon as its answers are in. Keep them short.
5. **Finish:** remove the "Not set up yet" line, commit and push. Show what you wrote for corrections. Then say what's slow in their work, which skill would fix it first, and how to add it.

## What each file needs
| File | Needs |
|---|---|
| `context/business/overview.md` | name, what they do, for whom, team size |
| `context/business/operations.md` | how a customer goes from first contact to paid; what takes the most time; tools used; who does what; the number they want to move and today's value |
| `context/offer/core-offer.md` | what they sell, how it's delivered, price or "not set", real proof or "none yet" |
| `context/icp/ideal-client.md` | who buys, company size, countries, who decides |
| `context/priorities/Q<n>-<YYYY>.md` | this quarter's one goal, as a number if possible |
| `CLAUDE.md` | business name, voice (offer: "Casual but professional. Short sentences. Bullet points over paragraphs.") |

## Rules
- Never invent a fact, result, client, number or price.
- Don't ask about the owner personally beyond what the files need.
- No passwords or API keys in any file.
