---
type: guide
status: active
created: 2026-12-26
updated: 2026-12-26
share: shareable
---

# Back up bot instructions and keep the team in sync

## Back up the live setup

Take a snapshot of each bot's live prompt, profile, skills and scheduled routines on a [set schedule](04-scheduled-routines-and-upkeep.md) and before each major edit. Include a copy of the approved principles so you can check which rules applied at the time.

Have the [Vault Keeper](01-vault-keeper-prompt.md) date each snapshot and file it in the private vault. Keep the files in Git history so you can compare versions and recover a working setup.

Test a restore in isolation. Disable outbound actions and automatic runs. Restore a dated snapshot, check the routine times and repeat a sample task. Compare the result with the original run.

## Refresh instructions across the fleet

When a vault rule, voice guide or decision changes, check each affected bot.

1. Compare the live instructions with the principles in the backup. Flag drift and any rule that contradicts the new guidance.
2. Group the proposed edits by rule. Show the owner the old and new wording for each bot and the reason for the change.
3. Get the owner's approval for each edit before you overwrite any live instruction. Test one approved change on a sample task. If it passes, apply the rest of the approved batch and check each bot. Stop on a failed test.
4. Record what changed, who approved it, the date and the test results in the [work log](08-work-log-template.md). Send the approved principles to the Vault Keeper for filing.

## Share the Bot Roster

Keep one Bot Roster in the vault where every bot can read it. For each bot, list its single job, anti-jobs (work it must decline), when to hand off a task and who takes it next. Add lessons from real runs as the team learns them.

Check the roster before starting work. For example, if two bots receive the same review request, the assigned reviewer handles it. The other bot sends any new evidence to the reviewer. This avoids duplicate work and conflicting recommendations.

## Give the Bot Designer a starting point

Give a dedicated Bot Designer read access to the vault standards, voice guide, Bot Roster and recent drift logs. Before [adding a bot](02-new-bot-onboarding.md) or revising one, trace a recent task through the team.

If two bots each waited for the other to act, propose a handoff rule and use that task as the test. If the roster shows a gap, draft a role with one job and explicit limits. The Bot Designer proposes the setup. The owner approves changes before they go live.
