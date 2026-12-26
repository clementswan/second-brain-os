# Second Brain OS

An Obsidian-based second brain and multi-agent operating system built to turn scattered inputs into **decisions and execution**, not just a bigger archive.

## Why a Second Brain Exists

**There's no point in having a second brain if you don't have a first brain.**

A second brain is not a replacement for your own thinking. Your first brain owns judgment, taste, priorities, relationships, and the final call. The problem is that your first brain is terrible at holding hundreds of half-remembered links, conversations, lessons, and open loops at once—and every unresolved input taxes your attention.

The second brain exists to **clear that noise and accelerate the first brain**:
- It catches every input in one place so you don't burn energy remembering it.
- It strips away raw clutter while preserving verified evidence and links.
- It connects new information to what you already know, who you know, and what you're actively building.
- Most importantly, it puts the right context in front of you at the moment you need to decide what to do next—moving from *understanding what happened* to *deciding and executing faster*.

## The Vault Keeper's North Star

The Vault Keeper is not a passive archivist filing notes into a cabinet you never open, and it is not an autonomous agent making decisions for you.

Its North Star is to **compound your first brain's leverage**:
1. **Protect your attention:** Maintain One Inbox and Inbox Zero, filter noise with a certainty gate, and ask for your judgment only on real decisions (merges, promotions, ambiguous calls).
2. **Guarantee trust:** Keep one clean source of truth where raw originals stay intact, every extracted claim is backed by verbatim evidence, and nothing leaks across personal and public boundaries.
3. **Close the loop:** Ensure that what gets captured actually surfaces—both to you and to every other agent working on your projects—so lessons learned once improve every decision after.

## Start here

Read each folder in number order. Follow one saved item from capture to a decision. The owner sets priorities and approves promotions. The Vault Keeper is the only agent that edits the vault. Other agents send private intake notes through `/vault-inbox/`.

1. Run `python 02-vault-architecture/create-vault.py ../my-vault` from the kit root. Choose a new directory. The [generator](02-vault-architecture/create-vault.py) creates the empty folder layout with a private Start Here note in each folder. Ideas go in `20 Knowledge/Ideas`.
2. Select blank templates separately from `02-vault-architecture/templates/`. Adapt the [example configuration](02-vault-architecture/config.example.json) and [sharing exclusions](02-vault-architecture/share-deny-list.example.md) in private.
3. Try the offline example in the X quickstart. Supply your own fetcher, OCR and speech recognition for live capture. The other pipelines in `04-source-pipelines/roadmap/` are plans.

## Maturity map

- **Available here.** The kit includes the folder generator, templates, intake and verification scripts, agent instructions and a Voice DNA playbook. Keep personal voice samples private.
- **In progress.** The daily brief and review routines describe how to bring evidence back to active decisions. You supply the scheduler and approval process.
- **Planned.** The roadmap covers video, newsletters, web pages and PDFs.

### Planned for v2

The [closed-loop roadmap](01-philosophy/02-closed-loop.md) describes five steps from a strong first brain and shared context to a full AI operating system.

1. **Continuous learning.** Compare expected and actual decision outcomes at 30, 60 and 90 days. Use results to improve knowledge and agent rules.
2. **Outcome and value tracking.** Record revenue, savings, time freed, deals or milestones in project notes and reviews.
3. **Automated agent evaluations.** Compare accuracy on fixed tests for categorization, voice edits and rule drift before and after prompt or model changes.
4. **Proactive resurfacing.** Automatically show CRM context before meetings and relevant knowledge or ideas when projects start or stall.
5. **Quarterly “Delete and Redesign” process mining.** Use calendar, inbox and agent logs to find repeated manual steps. Script the full process or remove the step.

## Credits

This agent-assisted adaptation draws on David Allen's Getting Things Done (GTD), Tiago Forte's PARA and Building a Second Brain, Niklas Luhmann's Zettelkasten and Dan Martell's approach to personal and professional CRM.

This is an independent, unofficial open-source project and is not affiliated with or endorsed by any of the authors or companies mentioned.

## Reading order

### `01-philosophy/`

- [01-north-star.md](01-philosophy/01-north-star.md)
- [02-closed-loop.md](01-philosophy/02-closed-loop.md)
- [03-frameworks-and-tradeoffs.md](01-philosophy/03-frameworks-and-tradeoffs.md)

### `02-vault-architecture/`

- [01-vault-framework.md](02-vault-architecture/01-vault-framework.md)
- [02-standards.md](02-vault-architecture/02-standards.md)
- [03-automation-and-paths.md](02-vault-architecture/03-automation-and-paths.md)
- [04-infrastructure-and-sync.md](02-vault-architecture/04-infrastructure-and-sync.md)

### `03-agent-os/`

- [01-vault-keeper-prompt.md](03-agent-os/01-vault-keeper-prompt.md)
- [02-new-bot-onboarding.md](03-agent-os/02-new-bot-onboarding.md)
- [03-agent-read-and-write-contract.md](03-agent-os/03-agent-read-and-write-contract.md)
- [04-scheduled-routines-and-upkeep.md](03-agent-os/04-scheduled-routines-and-upkeep.md)
- [05-daily-brief-and-standup.md](03-agent-os/05-daily-brief-and-standup.md)
- [06-operational-handoff.md](03-agent-os/06-operational-handoff.md)
- [07-calendar-integration-rules.md](03-agent-os/07-calendar-integration-rules.md)
- [08-work-log-template.md](03-agent-os/08-work-log-template.md)

### `03-agent-os/voice-dna/`

- [01-playbook.md](03-agent-os/voice-dna/01-playbook.md)
- [02-prompt-kit.md](03-agent-os/voice-dna/02-prompt-kit.md)

### `04-source-pipelines/`

- [01-x-pipeline-quickstart.md](04-source-pipelines/01-x-pipeline-quickstart.md)
- [02-x-stage-2-judgment.md](04-source-pipelines/02-x-stage-2-judgment.md)
