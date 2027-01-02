# Second Brain OS

An Obsidian vault and multi-agent operating system built to turn what you save into better decisions.

## Why It Exists

> "there's no point in having a second brain if you don't have a first brain"

I built this because I kept remembering *that* I read something without finding *what* it said, where it came from, or how it connected to my work.

My head is for judgment, taste, priorities, and relationships. The vault holds everything else:

- **One inbox** for everything coming in so I can get back to work.
- **Evidence attached** to every summary, with links and exact quotes back to the source.
- **Connected context** linking knowledge, people, and active projects.
- **Fast retrieval** when it is time to decide.

## The Vault Keeper's Three Jobs

1. **Protect attention.** Run One Inbox and Inbox Zero. Auto-file high-confidence items, and promote clear ideas (70% certainty or higher) into 20 Knowledge/Ideas. Batch unclear items and ideas below 70% certainty for human review. Merges, renames, deletions, and promotions into 40 Projects still need human approval.
2. **Keep the evidence.** Keep raw sources intact, require exact quotes for extracted claims, and separate private notes from public files.
3. **Close the loop.** Surface what was learned back to me and project agents before the next decision.

## Quick Start

One agent (the Vault Keeper) edits the vault. Every other agent drops notes into `/vault-inbox/`. The human sets priorities. Clear ideas (70% certainty or higher) are promoted into 20 Knowledge/Ideas automatically, and ideas below 70% certainty go to the human in review batches. Merges, renames, deletions, and promotions into 40 Projects still need human approval.

1. **Generate the vault:** Run `python 02-vault-architecture/create-vault.py ../my-vault` from the repo root. The [generator](02-vault-architecture/create-vault.py) creates the folder layout and starter notes. Ideas live in `20 Knowledge/Ideas`.
2. **Configure privately:** Copy the templates you need from `02-vault-architecture/templates/`, and customize [config.example.json](02-vault-architecture/config.example.json) and [share-deny-list.example.md](02-vault-architecture/share-deny-list.example.md) locally.
3. **Test a pipeline:** Start with the offline [X pipeline](04-source-pipelines/01-x-pipeline.md) in `04-source-pipelines/`. Live capture requires your own fetcher, OCR, and speech-to-text setup. For Gmail, Google Calendar and Google Drive, see the [Google account pipeline](04-source-pipelines/02-google-account-pipeline.md). Other source pipelines are described in [03-other-pipelines-roadmap.md](04-source-pipelines/03-other-pipelines-roadmap.md).

## Status

- **Shipped:** Vault generator, templates, intake and verification scripts, agent instructions, and the Voice DNA playbook (personal samples stay private). Documented rules for cited answers with gap flags and for personal, business and shareable access tiers.
- **In progress:** Surfacing evidence back into daily briefs, weekly digests, and project reviews. Proactive resurfacing, through the 5-field Actionable Plays schema, the deterministic indexes (`Actionable Plays.md` and `Recent High-Signal Sources.md`), and the selective-read and conflict-check contract.
- **In progress:** [Google account pipeline](04-source-pipelines/02-google-account-pipeline.md): mail extraction and archiving are live; Calendar and Drive are planned.
- **Active:** Manual newsletters and newsletter drops, using [General Intake](04-source-pipelines/00-general-intake.md).
- **Planned:** Automated YouTube and fully automated newsletter pipelines. Ad-hoc PDF filing with `.raw-source.md` sidecars, and ad-hoc web page filing, already work.

### Roadmap (v2)

Five milestones on the [closed-loop roadmap](01-philosophy/02-closed-loop.md):

1. **Continuous learning:** Compare expected vs. actual outcomes at 30, 60, and 90 days, then update vault knowledge and agent rules.
2. **Outcome and value tracking:** Track revenue, savings, time freed, deals won, and milestones by project, with an aggregate fallback when project-level numbers are noisy.
3. **Automated agent evals:** Test filing accuracy, voice edits, and rule drift before and after every prompt or model change.
4. **Proactive resurfacing (in progress):** Pull CRM context before meetings and relevant ideas when a project starts or stalls. Shipping now: the 5-field Actionable Plays schema (`domain`, `play_type`, `best_for`, `readiness`, `autonomy`), the deterministic indexes `Actionable Plays.md` and `Recent High-Signal Sources.md`, and the selective-read and conflict-check contract.
5. **Quarterly "Delete and Redesign":** Audit calendars, inboxes, and agent logs to script or drop repeated manual work.

## Credits

Adapted for AI agents from David Allen's Getting Things Done (GTD), Tiago Forte's PARA and Building a Second Brain, Niklas Luhmann's Zettelkasten, Dan Martell's approach to personal and professional CRM, and [Andrej Karpathy's LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

[GBrain](https://github.com/garrytan/gbrain), Garry Tan's open-source knowledge system for AI agents, inspired the cited answers with explicit gap reporting and the scoped access tiers for personal, business and shareable notes.

[ai-memory](https://github.com/akitaonrails/ai-memory), Fabio Akita's local memory tool for coding agents, served as a design reference for the optional freshness and provenance fields (`stale_after`, `verified`), declared `contradicts` links, and deterministic stale-fact, broken-link, and conflict checks.

Independent, unofficial open-source project. Not affiliated with or endorsed by any of the authors or companies mentioned.

## Reading Order

Read the folders in numbered order, then follow one saved item from capture to decision.

### `01-philosophy/`

- [01-north-star.md](01-philosophy/01-north-star.md)
- [02-closed-loop.md](01-philosophy/02-closed-loop.md)
- [03-frameworks-and-tradeoffs.md](01-philosophy/03-frameworks-and-tradeoffs.md)
- [04-personal-vs-company-brains.md](01-philosophy/04-personal-vs-company-brains.md)
- [05-company-vault-ongoing-operating-loops.md](01-philosophy/05-company-vault-ongoing-operating-loops.md)
- [06-second-brain-scorecard.md](01-philosophy/06-second-brain-scorecard.md)
- [07-scorecards-for-every-system.md](01-philosophy/07-scorecards-for-every-system.md): give every system a scorecard and rescore it in its review loop
- [08-methods.md](01-philosophy/08-methods.md)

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
- [10-agent-operating-rules.md](03-agent-os/10-agent-operating-rules.md)
- [11-recommended-maintenance-improvements.md](03-agent-os/11-recommended-maintenance-improvements.md): planned maintenance and efficiency improvements

### `03-agent-os/voice-dna/`

- [01-playbook.md](03-agent-os/voice-dna/01-playbook.md)
- [02-prompt-kit.md](03-agent-os/voice-dna/02-prompt-kit.md)

### `04-source-pipelines/`

- [00-general-intake.md](04-source-pipelines/00-general-intake.md)
- [01-x-pipeline.md](04-source-pipelines/01-x-pipeline.md)
- [02-google-account-pipeline.md](04-source-pipelines/02-google-account-pipeline.md)
- [03-other-pipelines-roadmap.md](04-source-pipelines/03-other-pipelines-roadmap.md)
- [04-newsletters-pipeline.md](04-source-pipelines/04-newsletters-pipeline.md)
