---
type: guide
status: active
created: 2026-12-28
updated: 2026-12-28
share: shareable
---

# Agent Operating Rules

How the assistant team runs its bots. Each rule gives the principle, what it means in practice, and where it comes from. Rule 1 of the source article, "Write the principle, delete the story", is about how notes and rules are written, so it lives with the core principles in [Second Brain North Star (Generic)](../01-philosophy/01-north-star.md).

The source article's five rules are:

1. Write the principle, delete the story.
2. Reproduce it, run it, prove it.
3. Name the source of truth and the library.
4. Set autonomy from blast radius. Keep a human on prod, money and secrets.
5. Frequency and group chats are where the tokens go.

## 1. Reproduce it, run it, prove it

**A job is not done until the bot has reproduced the problem, run the real thing, and attached proof.**

- Before fixing, reproduce the problem and report what is going on. When asked to investigate, investigate; do not start changing things.
- Run the actual work, not only a checker: the real app, the real reply, the real report.
- Attach proof matched to the work: a screenshot or recording for visual work, before-and-after numbers for a measured change, and the failing steps followed by the same steps passing for a fix.
- Give the bot one fixed check it reruns every time, such as a verify command or a pass/fail checklist, instead of scripts rewritten on each run.
- Before handing over a job, name a signal a machine can read that says it worked or failed. If there is none, invent one first.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), rule 2 and section 2.

## 2. Name the source of truth and the library

**Tell the bot which source is authoritative and which established tool to use, so it does not guess or rebuild what already exists.**

- Name the source of truth for the task, such as the vault, a repo or a system of record, and have the bot answer from it.
- Name the library, connector or tool to use, rather than letting the bot hand-roll a worse version.
- When sources disagree, the bot reports the conflict instead of picking one silently.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), rule 3; the "name the library" wording is from the [AGENTS.md in the author's repo](https://github.com/unicodef1wn/grokbot-field-notes/blob/main/AGENTS.md).

## 3. Set autonomy from blast radius

**Give a bot more freedom where a mistake is cheap, and keep a human close where a mistake is costly. A human stays on production, money and secrets.**

- Name the rung for each task: investigate, draft, act within limits, or full autonomy. Full autonomy is for throwaway work only, and the bot steps back a rung as soon as something is live.
- Keep a human on migrations, deploys, money, permissions and anything sent outside the team, however well the loop works.
- For customer-facing work, ramp up in steps: the bot drafts for a person, then drafts land where a person sees them first, then it replies and acts. Shared knowledge stays human-approved even then.
- Keep approval rules narrow, because broad rules misfire. When rules conflict, "ask first" wins.
- Gates that fit a test project do not fit live data.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), rule 4 and section 7.

## 4. Frequency and group chats are where the tokens go

**Most wasted usage comes from routines that run too often and from group chats where every bot answers every message.**

- Prefer an event trigger over a schedule. Run reports once or twice a day, not every few minutes.
- Keep recurring routines out of long chats; a fresh bot or a separate run costs less.
- Use a group chat for a decision, not routine work, and ask the bots to disagree.
- Make routines silent when nothing changed, and have a failed step reported by name.
- Give each bot a precise input, such as a ticket ID, so it does not read everything.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), rule 5 and section 4. See also [Scheduled routines and upkeep](04-scheduled-routines-and-upkeep.md).

## 5. Put rules where the bots read them

**A rule that lives only in people's heads will be broken, so write it where the bots read it, at the moment it is adopted.**

- Put standing rules in the bot's description or its rules file, not in memory. A duplicated bot copies its instructions but starts with empty memory.
- Write rules as principles that still make sense to someone who was not there.
- When a team grows, let one bot own the shared playbook; the others read it and do not edit it.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), sections 1 and 6.

## 6. Do it by hand, then make it a skill, then schedule it

**A skill is how something gets done, and a routine is when it happens. Always in that order.**

- Do the job by hand with the bot until the result is reliable.
- Save the working run as a skill. A correction is the best source for a new skill.
- Only then give the skill a routine, and check its first runs.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), section 4.

## 7. Keep the team small

**One bot, one job, one name. Add a bot only when an existing bot cannot do the job.**

- Every bot adds a context, a thread and a token bill.
- Before creating a bot, ask why an existing bot cannot do it, and whether it should be a skill instead.
- Build new bots through one chief bot, so one bot knows the roster.
- Teach bots to say no with reasons, because bots tend to say yes to everything.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), section 6.

## 8. Connectors before browsers, and secrets out of chat

**Use a connector before a browser, and never put secrets in chat.**

- Connectors are faster, cheaper per task and easier to allow. Name the connector in the prompt.
- Check that each connector is authorized before the day it is needed.
- Enter secrets through a secure form or a password manager, never in chat, files or logs.
- A site logged into by one bot is reachable by every bot on the account, so treat logins as shared.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), section 5.

## 9. Make the bot show its understanding before it acts

**Ask the bot to show what it understood before it spends time or money.**

- Ask it to restate the task in its own words before it starts.
- For long or rambling input, have it list the key facts first, then reason over that list.
- Open with the finished result and how you will know it is correct.
- Redirecting a bot mid-run is normal.

Credit: [unicode, Set Up Your Grok Bot Like the Team Does](https://x.com/unicodef1wn/status/2112574886421901822), section 3.

## Credits

- [unicode, Set Up Your Grok Bot Like the Team Does: 72 Hours of Their Livestreams + My Own Notes](https://x.com/unicodef1wn/status/2112574886421901822) — the five rules and the operating practices above, distilled from the Grok Bot team's 72-hour livestream.
- [unicode, grokbot-field-notes](https://github.com/unicodef1wn/grokbot-field-notes) — the author's companion repo (MIT license), including AGENTS.md and the failure log.

Related guides: [Second Brain North Star (Generic)](../01-philosophy/01-north-star.md), [New Bot Onboarding (Generic)](02-new-bot-onboarding.md), [Agent read and write contract](03-agent-read-and-write-contract.md), and [Scheduled routines and upkeep](04-scheduled-routines-and-upkeep.md).
