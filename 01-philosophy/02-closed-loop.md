---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-28
share: shareable
---

# From capture to execution

One Inbox means one review process. Where does each item go? What's next? Name each blocker and count blocked items separately.

## 1. Capture

I choose the channels. Scripts collect text, media and hashes. The AI flags missing context. I send the original and list of gaps to the Vault Keeper for filing.

## 2. File

Give each item one home. The inbox script checks for duplicates and files routine sources. The AI distinguishes work with a finish line from ongoing duties. I resolve unclear destinations. Pass the stable ID and location to the next step.

## 3. Connect

Frame a question I can answer at the weekly review. Scripts check links and exact passages behind each claim. The AI suggests one idea, a related person or a contradiction. Clear ideas (70% certainty or higher) are promoted into `20 Knowledge/Ideas` automatically, and ideas below 70% certainty come to me in review batches. I approve merges and promotions into projects. Include the question and source links in the review.

A short [weekly learnings digest](../03-agent-os/04-scheduled-routines-and-upkeep.md) brings me the week's takeaways.

A compiled, compounding wiki keeps answers in linked notes instead of rebuilding them from raw chunks with RAG, and reusable query syntheses that pass the mechanical evidence gate go to `70 Decisions and Reviews` or an active project in `40 Projects`, so questions compound alongside raw sources.

## 4. Decide - In Progress

Scripts check citations. The AI compares options, costs and unknowns. I decide to proceed, wait or pass. Record what triggers a review of my decision, who owns the work and how to test completion.

## 5. Execute - In Progress

I authorize the work. Schedule it and follow up. Scripts log the work. The AI checks the result against the completion test. I accept the result or reopen the decision. I send the evidence back through intake.

For a saved claim about shorter meetings, propose one trial. How long did it take? Which decisions did we miss? Bring both answers to the next review.

## v2 roadmap for closing the loop

Five milestones move v2 toward a full AI operating system built around my judgment and shared context. The first two extend Decide and Execute, both in progress.

1. **Decisions → Outcomes → Continuous Learning.** Record expected outcomes at decision time. Compare them with actual results after 30, 60 and 90 days. I review and approve proposed changes to knowledge notes and agent rules based on the evidence.
2. **Outcome and value tracking.** How much time did I get back? Track revenue, savings, time freed, deals won and milestones reached by project. Keep an aggregate view. Project figures can be unclear and harder to separate when one person or role spans projects. Task and filing counts alone miss the value of the work.
3. **Automated agent evaluations.** Keep small test sets with approved answers for past filing decisions, voice edits and rule drift. Run identical tests before and after each prompt or model change. Compare accuracy by category.
4. **Proactive resurfacing.** Have the agent bring me relevant CRM notes before meetings. Send related knowledge and ideas directly to the project lead agent when a project starts or stalls.
5. **Quarterly "Delete and Redesign" process mining.** Each quarter, check my calendar entries, inbox history and agent logs for repeated manual work. With my approval, the agent scripts the whole process or removes the step.

**Documented now:** [Cited answers with gap flags](../03-agent-os/03-agent-read-and-write-contract.md#cited-answers-with-gap-flags) and [access tiers](../02-vault-architecture/01-vault-framework.md#access-tiers), adapted from [GBrain](https://github.com/garrytan/gbrain). Future automated agent evaluations can include both rules.
