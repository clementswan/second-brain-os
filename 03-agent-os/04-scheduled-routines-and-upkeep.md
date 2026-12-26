---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-26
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

## Monthly North Star Audit

Check whether the [closed loop](../01-philosophy/02-closed-loop.md) serves the North Star or creates busywork. A single week can give a misleading picture. A quarterly check can miss months of drift. Review the previous month on the first Monday morning after the [daily brief](05-daily-brief-and-standup.md).

Ask the Vault Keeper to file a dated note in `70 Decisions and Reviews/` with four parts.

1. **North Star scorecard.** Count days when all inboxes reached zero, successful searches out of searches tested, broken links, complete CRM records out of records reviewed and active projects with links to relevant knowledge out of all active projects. Mark missing data as unknown.
2. **Decisions and outcomes.** List the saved decisions, ideas and CRM records that led to action or value this month. Link each to the result. List the records that went unused.
3. **Friction and “delete” list.** Count repeated approvals, questions the owner had to answer again and manual steps. For each, propose a script, a rule or removal of the step.
4. **Top 3 “10x” upgrades.** Rank up to three changes for next month by expected impact and effort. Record the owner's decision to approve, defer or reject each one. Also flag any bot action that departed from an approved rule and link to the log.

## Separate scripts from judgment

Use scripts for hashes, routing by known type, link checks and counts. Prevent overlapping runs with a lock. Record the last successful item so a retry skips completed work. Preserve raw sources.

Batch ambiguous items for the language model. Ask for a proposed destination, evidence and an explanation of uncertainty. Hold uncertain cases for review. The owner approves promotions. Follow the [agent contract](03-agent-read-and-write-contract.md).

## Decide when to report

Log every run in the [work log](08-work-log-template.md). Keep an unattended, successful run quiet when nothing changed. Send changes and open decisions to the [daily brief](05-daily-brief-and-standup.md). Report failures promptly.

If someone is waiting, always tell the owner when the run finishes or fails, even with zero changes. Include counts, the last successful step and the next action. For example, “Failed after 8 of 10 items. Two remain on hold. Check the input folder before retrying.”
