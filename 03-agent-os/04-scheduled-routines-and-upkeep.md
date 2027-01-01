---
type: guide
status: active
created: 2026-12-25
updated: 2027-01-01
share: shareable
---

# Schedule routines and check results

Use cron or a local scheduler. Set the time zone, responsible role, input path, timeout and success test for each job. Test with a dry run. Only the Vault Keeper may run jobs that write to the vault.

## Suggested schedule

| When | Work | Completion test |
|---|---|---|
| Daily before the brief | Check quick captures and `/vault-inbox/`. Compare stable IDs and hashes. File routine originals and queue exceptions. | Filed, duplicate, held and failed counts add up to the input count. |
| Twice a week | Check broken links, missing tags and duplicate labels. List temporary files for cleanup. | Each proposed fix has evidence. Get owner approval before deletion, merge or rename. |
| Weekly | Sample filed items, inspect holds and compare project logs with the brief. Run filename and sharing checks. | Each error has a responsible role and a retry date. |
| Monthly | Test a restore in isolation. Audit permissions and compare bot principles with approved decisions and recent logs. | Record rule drift and request approval for corrections. |
| Monthly | Run the North Star Audit. Check the scorecard, outcomes and friction. Rank up to three upgrades. | The Vault Keeper files a dated audit note with an owner decision for each recommendation. |

Include [scheduled instruction backups and fleet refreshes](09-bot-backups-refreshes-and-designer.md) in the monthly drift check.

## Weekly Learnings Digest

> "there's no point in having a second brain if you don't have a first brain"

What did I learn from what I saved? If the takeaways that matter don't make it back into my head, I've got a write-only archive. I use the digest at the Connect step of the [closed loop](../01-philosophy/02-closed-loop.md).

I use a small script in the repo to count notes added or changed this week. That covers social bookmarks, bot inbox drops and notes. The script reads Git history. If Git history is unavailable, it uses `created` and `updated` from note front matter. I keep no separate log for the digest. I save tokens by limiting the review to those files. If nothing meaningful came in, I skip the digest.

I include Stage A of Wiki Lint in the weekly digest. This free mechanical scan checks for orphans, near-duplicate idea titles and stale active projects. If Git records 15 or more new Knowledge notes in 7 days, the digest recommends an early semantic Wiki Lint.

Keep it to a 3-minute read.

1. What are the 3 to 5 things I learned that matter to my active projects? List each one in plain words, with one sentence on why it matters.
2. What did I add to the backlog? What new project options came up?
3. What can I decide now? What do I keep and what do I skip?

## Routine staggering

I spread recurring maintenance across different days of the week instead of piling everything onto one day, like Friday. That avoids end-of-week congestion and smooths token use across the week.

## Pre-reset token and quota rationing

I reserve API reads and AI subscription tokens for my active projects and other apps first. Background intake can use what's left.

- **Daily API quota.** I run social bookmark intake 15 to 20 minutes before the daily reset. I limit it to spare reads that would expire unused.
- **Weekly subscription or inference cap.** I review larger batches of judgment calls near the end of the weekly usage window only if I have tokens to spare. If I'm in a heavy build week and need those tokens, I skip the batch.

## Monthly North Star Audit

Check whether the [closed loop](../01-philosophy/02-closed-loop.md) serves the North Star or creates busywork. A single week can give a misleading picture. A quarterly check can miss months of drift. Review the previous month on the first Monday morning after the [daily brief](05-daily-brief-and-standup.md).

Ask the Vault Keeper to file a dated note in `70 Decisions and Reviews/` with four parts.

1. **North Star scorecard.** Count days when all inboxes reached zero, successful searches out of searches tested, broken links, complete CRM records out of records reviewed and active projects with links to relevant knowledge out of all active projects. Mark missing data as unknown. Also score the second brain with the [Second Brain Scorecard](../01-philosophy/06-second-brain-scorecard.md), using the same measures as the previous month, and add the new scores to its month-over-month trend table.
2. **Decisions and outcomes.** List the saved decisions, ideas and CRM records that led to action or value this month. Link each to the result. List the records that went unused.
3. **Friction and “delete” list.** Count repeated approvals, questions the owner had to answer again and manual steps. For each, propose a script, a rule or removal of the step.
4. **Top 3 “10x” upgrades.** Rank up to three changes for next month by expected impact and effort. Record the owner's decision to approve, defer or reject each one. Also flag any bot action that departed from an approved rule and link to the log.

I run Wiki Lint as part of the monthly audit. Stage A is the mechanical scan. In Stage B, I ask the LLM to check for contradictions, superseded claims and missing connections. I limit this semantic review to notes touched in the last 30 days or linked to active projects. I ask for up to 5 high-impact items, or 0 if none qualify. I never let the script or the LLM merge or delete notes automatically.

## Separate scripts from judgment

Use scripts for hashes, routing by known type, link checks and counts. Prevent overlapping runs with a lock. Record the last successful item so a retry skips completed work. Preserve raw sources.

Batch ambiguous items for the language model. Ask for a proposed destination, evidence and an explanation of uncertainty. Hold uncertain cases for review. Clear ideas (70% certainty or higher) are promoted into `20 Knowledge/Ideas` automatically, and ideas below 70% certainty go to the owner in review batches. Merges, renames, deletions and promotions into `40 Projects` need the owner's approval. Follow the [agent contract](03-agent-read-and-write-contract.md).

## Weekly evidence checks

Following [ai-memory](https://github.com/akitaonrails/ai-memory), review expired facts and declared contradictions alongside the broken-link count and percentage. Check both notes before closing a conflict. Record who or what verified a fact and when. Run the checks locally without a model. After filing, refresh the search index incrementally and report any failed update.

## Decide when to report

Log every run in the [work log](08-work-log-template.md). Keep an unattended, successful run quiet when nothing changed. Send changes and open decisions to the [daily brief](05-daily-brief-and-standup.md). Report failures promptly.

If someone is waiting, always tell the owner when the run finishes or fails, even with zero changes. Include counts, the last successful step and the next action. For example, “Failed after 8 of 10 items. Two remain on hold. Check the input folder before retrying.”
