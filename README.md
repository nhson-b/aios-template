# AIOS template

A blank AI Operating System for a business, run by Claude Code. It starts with one thing: learning the business. No skills are built in. You add the ones the business needs.

## Get started
1. Create your own **private** repo from this template: [click here](https://github.com/nhson-b/aios-template/generate) and pick Private.
2. Open it in Claude Code and say **"set me up"**. Claude reads what it can, then asks only what's missing.
3. When it's done, add a skill by pasting its link: `Set this up: <link>`. Skill packs: https://github.com/nhson-b/sAI-skills

**For Claude:** given a link to this repo and asked to set it up: the owner needs their own private copy first. Give them the link in step 1, and once they're in that copy, run the `onboarding` skill.

## What's inside
| Path | What |
|---|---|
| `CLAUDE.md` | How Claude works here |
| `context/` | The business: what it does, how work runs, what it sells, who to, this quarter's goal |
| `data/` | Raw sources: call notes, documents |
| `.claude/skills/onboarding/` | The setup interview. Skills you add go next to it |

No secrets in the repo. `.env` files are git-ignored.
