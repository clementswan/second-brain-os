# Second Brain OS

I built this because I want to find what I saved when it's time to make a decision. I use Obsidian and a team of agents to keep the evidence with the work and track what I do next.

## Why a Second Brain Exists

> "there's no point in having a second brain if you don't have a first brain"

I can remember that I read something about a problem. Which link was it? Did I agree with it? Did I already discuss it with someone?

I don't want to keep hundreds of links, conversations, lessons and open questions in my head. I still make the call. My judgment, taste, priorities and relationships are mine.

Here's what I want from the second brain.

- I want one place to put whatever comes in so I can get back to work.
- I want a short version I can check against the original evidence and links.
- I want to see how it fits with what I know, who I know and what I'm working on.
- When I'm ready to decide, I want that context in front of me so I can act on it sooner.

## The Vault Keeper's North Star

If I save something and nobody sees it again, what did I get out of filing it? I give the Vault Keeper three jobs.

1. **Protect my attention.** I use One Inbox and Inbox Zero. I set a confidence threshold for routine filing. I review unclear items, merges and promotions.
2. **Keep the evidence.** I use one vault. I keep the originals intact and require an exact quote for each extracted claim. I keep private material out of the public files.
3. **Close the loop.** I want the Vault Keeper to bring what I learned back to me and the other agents on a project when it affects the next decision. I'm still working on this.

## Start here

I'd read each folder in number order and follow one saved item through to a decision. I set the priorities and approve promotions. The Vault Keeper is the only agent I let edit the vault. Other agents send private notes through `/vault-inbox/`.

1. From the kit root, I run `python 02-vault-architecture/create-vault.py ../my-vault` with a new directory as the destination. The [generator](02-vault-architecture/create-vault.py) creates the empty layout and a private Start Here note in each folder. I keep ideas in `20 Knowledge/Ideas`.
2. I pick the blank templates I need from `02-vault-architecture/templates/` separately. I edit the [example configuration](02-vault-architecture/config.example.json) and [sharing exclusions](02-vault-architecture/share-deny-list.example.md) in private.
3. I'd try the offline example in the X quickstart first. For live capture, you'll need your own fetcher, OCR and speech recognition. I've put plans for the other pipelines in `04-source-pipelines/roadmap/`.

## Maturity map

- **Available here.** I've included the folder generator, templates, intake and verification scripts, agent instructions and a Voice DNA playbook. I keep my voice samples private.
- **In progress.** I'm working on how to get evidence back into decisions through the daily brief and reviews. I've described the routines here. You'll need to set up scheduling and approvals.
- **Planned.** I still have video, newsletters, web pages and PDFs on the roadmap.

### Planned for v2

I have five steps on the [closed-loop roadmap](01-philosophy/02-closed-loop.md). I want to build an AI operating system around my own judgment and the context I share with my agents. These are plans.

1. **Continuous learning.** I want to compare what I expected with what happened after 30, 60 and 90 days. I'd use the results to update knowledge and agent rules.
2. **Outcome and value tracking.** I want to segment revenue, savings, time freed, deals won or milestones reached by project, with an aggregate view as a fallback when individual projects don't have clean numbers or one role spans many projects.
3. **Automated agent evaluations.** I'd run the same tests before and after a prompt or model change. I'd compare accuracy on filing decisions, voice edits and rule drift.
4. **Proactive resurfacing.** I want agents to bring up CRM notes before meetings and relevant knowledge or ideas when a project starts or stalls.
5. **Quarterly "Delete and Redesign" process mining.** I'd check my calendar, inbox and agent logs for work I keep doing by hand. I'd either script the process or drop the step.

## Credits

I adapted David Allen's Getting Things Done (GTD), Tiago Forte's PARA and Building a Second Brain, Niklas Luhmann's Zettelkasten and Dan Martell's approach to personal and professional CRM for use with agents.

This is an independent, unofficial open-source project and is not affiliated with or endorsed by any of the authors or companies mentioned.

## Reading order

Here's the order I'd use.

### `01-philosophy/`

- [01-north-star.md](01-philosophy/01-north-star.md)
- [02-closed-loop.md](01-philosophy/02-closed-loop.md)
- [03-frameworks-and-tradeoffs.md](01-philosophy/03-frameworks-and-tradeoffs.md)
- [04-personal-vs-company-brains.md](01-philosophy/04-personal-vs-company-brains.md)

### `02-vault-architecture/`

- [01-vault-framework.md](02-vault-architecture/01-vault-framework.md)
- [02-standards.md](02-vault-architecture/02-standards.md)
- [03-automation-and-paths.md](02-vault-architecture/03-automation-and-paths.md)
- [04-infrastructure-and-sync.md](02-vault-architecture/04-infrastructure-and-sync.md)
- [05-project-to-company-graduation.md](02-vault-architecture/05-project-to-company-graduation.md)

### `03-agent-os/`

- [01-vault-keeper-prompt.md](03-agent-os/01-vault-keeper-prompt.md)
- [02-new-bot-onboarding.md](03-agent-os/02-new-bot-onboarding.md)
- [03-agent-read-and-write-contract.md](03-agent-os/03-agent-read-and-write-contract.md)
- [04-scheduled-routines-and-upkeep.md](03-agent-os/04-scheduled-routines-and-upkeep.md)
- [05-daily-brief-and-standup.md](03-agent-os/05-daily-brief-and-standup.md)
- [06-operational-handoff.md](03-agent-os/06-operational-handoff.md)
- [07-calendar-integration-rules.md](03-agent-os/07-calendar-integration-rules.md)
- [08-work-log-template.md](03-agent-os/08-work-log-template.md)
- [09-bot-backups-refreshes-and-designer.md](03-agent-os/09-bot-backups-refreshes-and-designer.md)

### `03-agent-os/voice-dna/`

- [01-playbook.md](03-agent-os/voice-dna/01-playbook.md)
- [02-prompt-kit.md](03-agent-os/voice-dna/02-prompt-kit.md)

### `04-source-pipelines/`

- [01-x-pipeline-quickstart.md](04-source-pipelines/01-x-pipeline-quickstart.md)
- [02-x-stage-2-judgment.md](04-source-pipelines/02-x-stage-2-judgment.md)
