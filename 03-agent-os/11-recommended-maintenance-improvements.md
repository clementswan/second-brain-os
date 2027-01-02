---
type: guide
status: planned
created: 2027-01-01
updated: 2027-01-01
share: shareable
---

# Recommended maintenance improvements

**Status: all seven items are recommended and planned; none is included as an implemented feature of this kit.** Adapted from [brainmaxxing](https://github.com/poteto/brainmaxxing) by poteto. These complement [scheduled routines and upkeep](04-scheduled-routines-and-upkeep.md) and follow [Reference many, document once](../02-vault-architecture/02-standards.md#13-reference-many-document-once).

## 1. Vault validator

**Recommended.** Run a validator before committing or in continuous integration that blocks relative paths of 160 characters or more, names that are illegal on Windows, and tracked bytecode (.pyc files and cache folders) or other build files; ignore build files in Git as well. This enforces the [naming standard](../02-vault-architecture/02-standards.md#5-naming) and prevents sync and checkout failures across operating systems.

## 2. Index-first context loading

**Recommended.** Support the selective reading in the [agent contract](03-agent-read-and-write-contract.md#reading-the-vault) by having agents read a small index first and open only the notes they need, splitting large state files such as a daily brief's state file into an index plus detail notes. A size check on the index keeps important items visible and reduces the tokens spent on each turn.

## 3. Usage caps for historical backfills

**Recommended.** Limit low-signal historical backfills, processed through [General Intake](../04-source-pipelines/00-general-intake.md), to at most one batch a day, run them only on a local coding agent, and start one only when the week's assistant usage is under 60%. This extends [quota rationing](04-scheduled-routines-and-upkeep.md#pre-reset-token-and-quota-rationing) and leaves capacity for urgent work and new incoming content.

## 4. Small root index

**Recommended.** Generate a small root index of links to topic, project, and guide sub-indexes in place of one giant catch-all index, such as a large plays index. Readers start at the top and descend into only the relevant section, so the index stays fast to rebuild and cheap to read as the vault grows.

## 5. Script or check before note

**Recommended.** After every correction, first try to prevent the same mistake with a script, lint rule, or schema check, and write a prose rule only if that is not possible. This builds on [agent operating rules](10-agent-operating-rules.md#6-do-it-by-hand-then-make-it-a-skill-then-schedule-it) by turning lessons into enforcement instead of adding more instructions that can be overlooked.

## 6. Quality bar and early exit for monthly audits

**Recommended.** Before the [monthly audit](04-scheduled-routines-and-upkeep.md#monthly-north-star-audit), run a mechanical pre-scan against a quality bar that keeps content that is high-signal, frequently used, or high-impact. If nothing falls below the bar, stop before asking a language model to review anything, so audit effort goes only to issues that need attention.

## 7. Monthly transcript miner

**Recommended.** Once a month, run a plain-code script over recent agent chat transcripts to find repeated corrections, unkept promises, and follow-ups missing from the current state. Pass only that short digest to a language model or the monthly audit, which preserves lessons from conversations without spending model tokens on reading full transcripts.
