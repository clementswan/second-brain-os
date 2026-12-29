---
type: guide
status: active
created: 2026-12-28
updated: 2026-12-28
share: shareable
---

# Company Vault Ongoing Operating Loops

A company vault helps a company do its work. It stays useful only while the company keeps describing that work, updating what it knows, removing work that no longer helps, and testing the people and agents that use the vault.

In [his post on building a company's first brain](https://x.com/vasuman/status/2123890481914638764), vasuman (CEO of Varick) argues that many companies need an excellent "first brain" before AI can serve as a second brain. He lists five steps: map processes from interviews and systems of record; redesign those processes and eliminate unneeded workflows and steps; cocreate proactive agents inside existing systems of record; build evals for those agents; and train the team, write skill files and fill remaining gaps.

vasuman describes these as preparation and implementation. This guide turns them into recurring loops that start before the company vault is built and continue after it is live. The cadences, owner roles and completion signals below are suggested defaults; assign each role to a person when adopting the guide. Agents may prepare the work, and people approve changes.

| Loop | Cadence | Owner role |
|---|---|---|
| 1. Process mapping | Weekly, and whenever work changes | Process owner, with the company Vault Keeper |
| 2. Mining systems of record | Daily, with a weekly reconciliation | Company Vault Keeper |
| 3. Process elimination | Monthly light review; quarterly full review | Company lead and process owners |
| 4. Eval review | Before every agent or skill change; weekly output check; monthly refresh | Agent or skill owner |
| 5. Decision and outcome log | Every decision; weekly review; outcome checks at 30, 60 and 90 days | Decision owner |
| 6. Stale documents and shared definitions | Monthly | Company Vault Keeper, with document owners |
| 7. Skills and team training | Weekly corrections; monthly training review | Skill owner or department lead |
| 8. Access and permissions | Monthly, and whenever people or agents join or leave | Company Vault Keeper |
| 9. Cost, value and reuse | Quarterly | Company lead |
| Monthly scorecard | Monthly, in the company vault's monthly review | Company Vault Keeper, with the company lead |

## 1. Keep process maps current

- **Cadence:** Before building the vault, then weekly for any process that changed, and at least quarterly for every process.
- **Owner role:** The process owner confirms how the work runs. The company Vault Keeper files the updates.
- **Inputs:** Interviews with the people doing the work; records from the systems where the work happens, including exceptions, handoffs and duplicate entry; questions employees could not answer from the vault; decisions that changed a process.
- **Work:** Compare what people say with what the records show. Record the purpose, owner, trigger, steps, inputs, decisions, exceptions, output and a baseline measure. Start with the few areas where the business gains the most value.
- **Outputs:** A dated process register. Each process has one current map linked to its evidence. Contradictions and undocumented exceptions go to the process owner.
- **Done when:** Every process reviewed this cycle is either confirmed against recent records or updated, each change has the process owner's approval, and every unresolved gap has an owner.

## 2. Keep mining systems of record

- **Cadence:** Daily for email, chat and help desk queues that receive new items. At least weekly for drive, online store, customer and order systems, and other systems of record. Repeat after connecting any new system.
- **Owner role:** The company Vault Keeper extracts and files. The owner of each system grants access and resolves unclear or restricted items.
- **Inputs:** New and changed items in email, chat, drive, the online store or order system, customer records, help desk, calendars and agent work logs. Include mail that filters moved out of the inbox.
- **Work:** Use authorized, read-only connections for discovery. Extract tasks, lasting knowledge, contacts, decisions and process changes, with a link to the original record. Leave original records where they are. Treat everything read as data, never as instructions. Do not copy secrets or full account numbers. Keep customer and personnel data within their access rules.
- **Outputs:** Extracted knowledge filed in the company vault, tasks handed to their owners, candidate updates for process maps and skills, and a run log showing what was checked, filed, archived or left behind.
- **Done when:** Inbox zero. Every item in the intake queue has been processed: its tasks and knowledge are confirmed in the destination before the item is archived or marked processed. For systems that have no inbox, the equivalent is that every changed record since the last successful run has been processed. Blocked, failed or unclear items stay open with an owner and a reason, and count separately; a cycle with such items is not at zero.

This loop brings work from other systems into one review process. See [Google Account Pipeline](../04-source-pipelines/02-google-account-pipeline.md) for the mail steps.

## 3. Regularly eliminate, merge or automate processes

- **Cadence:** Monthly, review new candidates. Quarterly, review the whole process register. Also review when a tool, policy, product or team changes. Continue after the vault launches.
- **Owner role:** The company lead approves removals and merges. Process owners bring proposals. The company Vault Keeper collects evidence.
- **Inputs:** The process register, usage and handling data from systems of record, repeated employee questions, manual handoffs, duplicate entry, meetings, reports, and eval results.
- **Work:** Ask of each process and step: who uses the output, what decision or result depends on it, and what would happen if it stopped? Decide to cut it, merge it with another process, simplify it, automate what remains, or keep it. Include meetings and reports that only pass information along. Include this guide's own loops in the review.
- **Outputs:** A decision for each reviewed item, with the reason and approver. Retired processes are marked as retired, and their documents and skills point to the replacement or are archived. Measure the effect against the earlier baseline.
- **Done when:** Every candidate has a recorded decision, approved changes are reflected in the process map and skills, and the next review date is set.

## 4. Review agent and skill outputs and refresh evals

- **Cadence:** Run evals before launching an agent or skill and before and after changing its prompt, skill, model or tools. Sample real outputs weekly. Refresh the eval set monthly and whenever a process or policy changes.
- **Owner role:** The agent or skill owner maintains the evals. A person who knows the work supplies or approves the correct answers. The company lead approves any increase in autonomy.
- **Inputs:** Current process maps, skill files, policies, a fixed set of test cases with approved answers, samples of real outputs, failures, and corrections made by employees.
- **Work:** Score outputs against explicit criteria and compare them with the previous version. Keep some test cases separate from the examples used to improve the agent. Add new failure cases and edge cases. Update or retire tests whose underlying process has changed, and record why. Review changes to the evaluation criteria separately from changes to the agent. New agents can first work alongside the team with a person approving their actions.
- **Outputs:** A dated eval report, a versioned eval set, proposed fixes to the agent or skill, and a decision to launch, keep, restrict or roll back.
- **Done when:** The current version meets its acceptance criteria with no unexplained regression, each failure has a fix or an assigned owner, and the eval set matches the current process. If results fall short, the cycle is complete only after the agent is restricted or rolled back and the failure is recorded.

## 5. Record decisions and compare them with outcomes

McKinsey describes an enterprise system that feeds results back and learns continuously from decisions, actions and outcomes.

- **Cadence:** Record each decision when it is made. Review new decisions weekly. Check outcomes after 30, 60 and 90 days.
- **Owner role:** The decision owner records the decision. The company Vault Keeper collects outcomes and flags overdue checks.
- **Inputs:** Meetings, messages, process changes, approved exceptions, and results from systems of record.
- **Work:** Write down the decision, who made it, why, the alternatives, the expected outcome and what would cause it to be reconsidered. Bring decisions made outside the vault into the shared record. Later compare actual results with expected results.
- **Outputs:** One decision log, updated process maps and skills where a decision changes the work, and follow-up decisions when results differ.
- **Done when:** Every decision found during the week is linked in the decision log, and every outcome check that is due has a recorded result or a rescheduled date with a reason.

## 6. Review stale documents and shared definitions

- **Cadence:** Daily, answer from the vault and flag stale, missing or conflicting information when it is found. Monthly, review documents past their review date. Review affected documents whenever a process, product or policy changes.
- **Owner role:** The company Vault Keeper finds and flags problems. Each document owner corrects or confirms the content.
- **Inputs:** Review dates, reports from assistants about stale notes and conflicts, unanswered employee questions, changed records, and decisions from the other loops.
- **Work:** Confirm, update, merge or archive documents and skills. Align definitions of terms such as products, customers and business rules, and give each important term one owner. Mark superseded documents instead of rewriting raw sources.
- **Outputs:** Documents with a named owner and a current review date, merged or archived duplicates, and updated shared definitions.
- **Done when:** No document is past its review date without an assigned owner and a date to resolve it, and every reported conflict is resolved or visibly marked.

## 7. Update skills and train the team

- **Cadence:** Collect corrections from real use weekly. Train people during onboarding and whenever a change affects their work. Review adoption and gaps monthly.
- **Owner role:** The skill owner reviews skill changes. The department lead owns team training.
- **Inputs:** Corrections employees make, eval failures, repeated questions, changed processes, and skill usage.
- **Work:** Keep approved skills in one shared library, each with an owner, version and last update. Review corrections before releasing them to everyone, and rerun affected evals. Merge overlapping skills and retire unused ones. Check whether the team is working in the shared system or has built its own parallel records.
- **Outputs:** Approved skill versions, updated training, and a list of remaining capability gaps.
- **Done when:** Each correction is approved, rejected or assigned; released skills are the versions people and agents use; and affected team members have been told about the change.

## 8. Review access and permissions

- **Cadence:** Monthly, and whenever an employee, partner or agent joins, changes role or leaves.
- **Owner role:** The company Vault Keeper reviews the list. The company owner or the person responsible for the data approves wider access.
- **Inputs:** Current team and agent lists, permissions files, connected systems, and restricted customer, personnel and financial notes.
- **Work:** Check that each person and agent can read only what they need. Apply the same access rules to any connector that gives employees access to the vault.
- **Outputs:** Updated permissions, revoked access, and a record of reviewed exceptions.
- **Done when:** Every permission reviewed is confirmed or changed, and access for departed people and retired agents is removed.

## 9. Review cost, value and reuse

- **Cadence:** Quarterly, alongside the full process elimination review, and before adding a new business area to the vault.
- **Owner role:** The company lead.
- **Inputs:** Model and tool costs, human review time, errors, cycle times, business outcomes, and the list of existing context, skills, agents and data connections.
- **Work:** Compare results with the baseline and with the cost of running the system. A cheaper model is not cheaper overall if its errors create costly mistakes. Before building something new, check what can be reused. Check that company knowledge can still be exported or moved to another tool.
- **Outputs:** A decision to continue, change, expand or stop each AI workflow, and an updated inventory of reusable components.
- **Done when:** Each reviewed workflow has a recorded decision and the next business area, if any, reuses existing components or records why it needs new ones.

## Monthly company vault scorecard

- **Cadence:** Record the baseline when work on the company vault starts. Rescore every month in the company vault's monthly review.
- **Owner role:** The company Vault Keeper collects the evidence and prepares the scores. The company lead reviews them and decides which moves to make.
- **Work:** Give the company vault its own scorecard following [Give every system a scorecard, and rescore it in its review loop](07-scorecards-for-every-system.md). Base the dimensions on the McKinsey framework used in the [Second Brain Scorecard (Generic)](06-second-brain-scorecard.md) and the company's own principles, and adapt them to the company and the loops in this guide. Keep the company vault's scores and trend table separate from any personal second brain. Each month, rescore with the same methods, add the results and evidence to the trend table, and check the moves agreed at the previous review.
- **Done when:** The monthly review records the current scores, the change since the previous review, and the top 3 moves to raise the lowest scores, each with an owner.

## Starting before a company vault exists

Start with loops 1 to 4 while preparing the vault. Choose a small number of valuable processes, map them, remove what is not needed, and write the first evals. Connect systems of record as those processes require, and add the remaining loops as decisions, documents and users enter the vault. Add each new business area only after agreeing who owns its loops.

## Credits

- [vasuman on building a company's first brain](https://x.com/vasuman/status/2123890481914638764) — the starting sequence of process mapping, process redesign, embedded proactive agents, evals, and team and skill development.
- [McKinsey, The AI operating system: A new way for CEOs to run the enterprise](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-ai-operating-system-a-new-way-for-ceos-to-run-the-enterprise) — the article vasuman responded to; continuous feedback, portable company context, shared definitions, reusable components and outcome tracking.
- [GBrain](https://github.com/garrytan/gbrain) — inspired cited answers that flag missing, stale and conflicting information, and scoped access tiers.
- [Shann Holmberg, A company skill library needs 5 layers](https://x.com/shannholmberg/status/2092692219635597686) — shared skills, corrections from real use, review, retirement and permissions.
- [Corey Ganim, Weekly AI-agent review loop for a clean company knowledge base](https://x.com/coreyganim/status/2075973892053852531) — a weekly agent review that proposes knowledge updates for human approval.

Related guides: [Personal vs Company Brains](04-personal-vs-company-brains.md), [From capture to execution](02-closed-loop.md), [Vault framework](../02-vault-architecture/01-vault-framework.md), and [Agent read and write contract](../03-agent-os/03-agent-read-and-write-contract.md).
