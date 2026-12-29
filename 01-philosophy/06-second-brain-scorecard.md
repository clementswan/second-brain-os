---
type: guide
status: active
created: 2026-12-28
updated: 2026-12-28
share: shareable
---

# Second Brain Scorecard (Generic)

A monthly scorecard for a second brain. It asks one question: is the vault moving from recording what happened to helping decide and carry out what to do next? Score it once a month, during the monthly review, and compare it with the previous month.

This is one worked example of the general pattern: [Give every system a scorecard, and rescore it in its review loop](07-scorecards-for-every-system.md). Use that pattern to build a scorecard for any other system.

## Where the dimensions come from

McKinsey & Company describes an enterprise "second brain" as a system that "connects intelligence, decisions, and execution", and says "one of the biggest shifts in AI is moving from understanding what happened to deciding what to do next" ([McKinsey on X, Dec 20, 2026](https://x.com/McKinsey/status/2134700409570640310); the same post was published on [Nov 20, 2026](https://x.com/McKinsey/status/2123567062580703298)). Its chart, "What the enterprise's 'second brain' enables", contrasts traditional practices with an AI operating system:

| From traditional practices... | to an AI operating system |
|---|---|
| Analytics explain past performance and inform decisions | Intelligence anticipates outcomes, surfaces options, and recommends actions |
| Periodic meetings and reviews are informed by historical and current data | Always-on sensing of performance, risks, and opportunities enables users to test and interrogate |
| Insights inform decisions that are executed through established human reporting structures and digital workflows | Insights are immediately translated into decisions and coordinated human and agent execution within defined guardrails; results are fed back into the system |
| Learning is captured through reviews, experience, and periodic model updates | Continuous learning from decisions, actions, and outcomes improves subsequent recommendations |
| Activity and progress are tracked | Execution, outcomes, and generated value are tracked |
| Insights and decisions are tailored to individual functions and levels | Shared enterprise intelligence connects decisions from the CEO through management, the front line, and back |
| New AI solutions are largely built around the requirements of each use case | Reusable context, models, agents, and workflows make each new solution faster and less costly to build |

Source: McKinsey & Company. The linked article is [The AI operating system: A new way for CEOs to run the enterprise](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-ai-operating-system-a-new-way-for-ceos-to-run-the-enterprise).

The chart was written for companies. This scorecard adapts each row to one person's or one team's second brain, and adds the upkeep measures that the North Star, the operating loops and the agent rules already track: capture, findability, verification, relationships, inbox zero, agent checks and cost.

## The 11 dimensions

| # | Dimension | McKinsey row or existing measure | Stage |
|---|---|---|---|
| 1 | Capture and intake completeness | Foundation for every row | Intelligence |
| 2 | Findability and interrogation | Always-on sensing ... enables users to test and interrogate | Intelligence |
| 3 | Verification and trust | Foundation: recommendations are only as good as their evidence | Intelligence |
| 4 | Intelligence to recommendations | Intelligence anticipates outcomes, surfaces options, and recommends actions | Intelligence |
| 5 | Sensing and review rhythm | Always-on sensing of performance, risks, and opportunities | Intelligence |
| 6 | Decisions, execution and guardrails | Insights are immediately translated into decisions and coordinated ... execution within defined guardrails | Decisions and execution |
| 7 | Decision and outcome learning | Continuous learning from decisions, actions, and outcomes | Decisions and execution |
| 8 | Tracking execution, outcomes and value | Execution, outcomes, and generated value are tracked | Decisions and execution |
| 9 | Shared context and relationships | Shared enterprise intelligence connects decisions ... | Shared context |
| 10 | Inbox zero and extraction | Mining systems of record (operating loops) | Upkeep |
| 11 | Reuse, agent checks and cost | Reusable context, models, agents, and workflows ... faster and less costly | Upkeep |

## How to score

- Score each dimension from 0 to 5 using its anchors. Pick the highest level whose anchor is fully met. If the evidence for a level is missing, do not assume it; score the level below.
- Measure from files, scripts and counts. Do not score from memory or impression.
- Cite the evidence for every score: the script and its output, the count and how it was counted, or the note path.
- Mark a dimension "unknown" only when the measurement cannot be run. Unknown dimensions are left out of the overall score, and the note says why.
- Use the same queries, scripts and counting rules every month, so changes in the score reflect the vault and not the method. Record any change to the method in the trend table.

## Anchors, measures and evidence

### 1. Capture and intake completeness

| Level | Anchor |
|---|---|
| 0 | No intake path. New material stays in chat, email or downloads. |
| 1 | Intake exists, but more than a week of drops waits unfiled, or sources are filed without their originals. |
| 2 | Most drops are filed within a week, but a backlog older than 3 days remains, or many sources lack a completeness check. |
| 3 | The intake folder holds less than 3 days of drops. At least 90% of sources record capture completeness. Raw originals are kept. |
| 4 | Level 3, and every filed source keeps its raw original or sidecar. Threads, quoted posts, linked pages and image text are captured for new sources. |
| 5 | Level 4, and intake runs on its own schedule with a log of filed, duplicate, held and failed counts that add up. |

- **Measure:** Count files waiting in the intake folder and the age of the oldest. Count sources with a capture completeness field, and sources with a raw sidecar or preserved original.
- **Evidence:** Intake folder listing with dates; counts from front matter.

### 2. Findability and interrogation

| Level | Anchor |
|---|---|
| 0 | Notes can be found only by browsing folders. |
| 1 | Search exists, but fewer than 40% of a fixed test set of lookups return the right note in the top 5. |
| 2 | 40–64% of test lookups succeed. Broken links or unlinked notes are common. |
| 3 | 65–79% succeed. Broken links are under 2% of all links. Indexes or menus cover the main topics. |
| 4 | 80–94% succeed. Broken links are under 1%. Every active project and person can be reached from an index. |
| 5 | 95% or more succeed, including system guides and the North Star. Broken links are near zero. |

- **Measure:** Run a fixed set of 15–20 lookups (people, projects, sources, guides) against the vault search in its default mode, and count how many return the expected note in the top 5. Count broken wiki links as a share of all wiki links. Count orphans reported by the lint script.
- **Evidence:** Test list with hit or miss per query; link counts; lint summary.

### 3. Verification and trust

| Level | Anchor |
|---|---|
| 0 | Notes make claims with no sources. |
| 1 | Some notes cite sources, but most ideas have no evidence. |
| 2 | Every idea links a source, but fewer than half quote the evidence. |
| 3 | Every idea links a source, and at least half quote the evidence. Sharing and filename checks pass. |
| 4 | Level 3, and at least 80% of ideas quote evidence. Contradictions are marked, not resolved silently. |
| 5 | Level 4, and a sampled review each month finds no unsupported claims in notes touched that month. |

- **Measure:** Count ideas that link a source and ideas that contain a quoted evidence line. Run the filename and shareable checks. Record the monthly lint review findings.
- **Evidence:** Counts; check output; review note.

### 4. Intelligence to recommendations

| Level | Anchor |
|---|---|
| 0 | The vault only stores what was saved. |
| 1 | Summaries describe sources, but nothing says what to do. |
| 2 | Some ideas are written as actions, but they are not tagged for use. |
| 3 | Most ideas carry use tags (domain, type, readiness), and an index lists them as plays. |
| 4 | Level 3, and active projects link the plays that apply to them. Briefs or reviews propose next actions with the evidence behind them. |
| 5 | Level 4, and recommendations name options, the expected outcome and the reason, and are checked against what happened. |

- **Measure:** Count ideas with play fields out of all ideas. Check the plays index. Count active projects that link at least one Knowledge note or idea.
- **Evidence:** Front matter counts; plays index; project link counts.

### 5. Sensing and review rhythm

| Level | Anchor |
|---|---|
| 0 | No reviews are recorded. |
| 1 | Reviews happen now and then, with no record. |
| 2 | Daily notes are filed, but weekly or monthly reviews are missing. |
| 3 | Daily notes and weekly reviews are filed for most weeks. |
| 4 | Level 3, and a monthly review is filed with scores and decisions. |
| 5 | Level 4, and reviews are triggered by changes and thresholds, not only by the calendar, and lead to recorded actions. |

- **Measure:** Count daily notes, weekly reviews and monthly audits filed in the month, against the number expected.
- **Evidence:** Review folder listings.

### 6. Decisions, execution and guardrails

| Level | Anchor |
|---|---|
| 0 | Decisions are not recorded, and projects are not linked to knowledge. |
| 1 | Some decisions are recorded. Projects rarely link to knowledge or tasks. |
| 2 | A decision log exists. Fewer than half of active projects link to relevant knowledge. |
| 3 | Most active projects link to relevant knowledge and list tasks. Approval rules say which actions agents may take. |
| 4 | Level 3, and ideas and sources link back to the projects they serve. Each project shows its next action and owner. |
| 5 | Level 4, and decisions flow into tasks and agent work within the same review cycle, within written guardrails. |

- **Measure:** Count decision log entries in the month. Count active projects with at least one link to Knowledge, and with task lists. Count ideas that link to a project.
- **Evidence:** Decision log; project link counts.

### 7. Decision and outcome learning

| Level | Anchor |
|---|---|
| 0 | Decisions are not recorded. |
| 1 | Decisions are recorded, but without reasons or expected results. |
| 2 | Decisions record reasons, but outcomes are not checked. |
| 3 | Decisions record the expected result and a review date. |
| 4 | Most decisions due for review have a recorded outcome. |
| 5 | Level 4, and outcomes change later recommendations, rules or skills, with a link to the change. |

- **Measure:** Count decision records with an outcome or result field filled in, out of decisions old enough to review.
- **Evidence:** Decision log columns; decision notes.

### 8. Tracking execution, outcomes and value

| Level | Anchor |
|---|---|
| 0 | No project status is recorded. |
| 1 | Project notes exist, but status is stale. |
| 2 | Projects have logs, but outcomes and value are not recorded. |
| 3 | Project logs are updated within the month, and projects state an outcome or "done when". |
| 4 | Level 3, and completed work records its result against the intended outcome. |
| 5 | Level 4, and generated value (time saved, revenue, cost avoided) is recorded for finished work. |

- **Measure:** For each active project, find the latest date in its log and whether its brief states an outcome. Count finished projects with a recorded result.
- **Evidence:** Project logs and briefs.

### 9. Shared context and relationships

| Level | Anchor |
|---|---|
| 0 | No people or organization notes. |
| 1 | A few contact notes exist, with little detail. |
| 2 | Contact notes cover recent contacts, but fewer than half have contact details and personal details. |
| 3 | Most people notes have at least one contact method and a record of interactions. Links connect people to projects and organizations. |
| 4 | Level 3, and at least half of people notes also hold stated preferences, birthday or address where known. |
| 5 | Level 4, and relationship notes are used in scheduling, follow-ups and reviews, and are kept current. |

- **Measure:** Count people and organization notes. Count people notes with an email, a phone number, an address, stated preferences, a birthday, and recorded interactions.
- **Evidence:** Counts from the people folder.

### 10. Inbox zero and extraction

| Level | Anchor |
|---|---|
| 0 | Inboxes are not tracked. |
| 1 | Counts are known, but most inboxes hold thousands of items, and extraction is occasional. |
| 2 | Counts are tracked for every inbox, and some inboxes are near zero. Knowledge extraction happens in batches. |
| 3 | Every inbox has an owner. Most inboxes are under a set threshold. Extracted knowledge is filed before items are archived. |
| 4 | Level 3, and all inboxes trend down month over month, with extraction logged. |
| 5 | Every inbox reaches zero regularly, and every archived item had its tasks and knowledge filed first. |

- **Measure:** Record the message count of each inbox and the vault inbox. Count knowledge notes filed from inbox extraction in the month.
- **Evidence:** Inbox counts by date; filed extraction notes.

### 11. Reuse, agent checks and cost

| Level | Anchor |
|---|---|
| 0 | Each task is done from scratch. No agent rules or checks. |
| 1 | Some guides or skills exist, but agents are not checked. |
| 2 | Shared guides and skills exist. Agent principles are drafted but not approved, and work logs are stale. |
| 3 | Agents have approved principles and current work logs. Repeated work is turned into scripts or skills. |
| 4 | Level 3, and agent outputs are sampled against written checks (evals) before and after changes. |
| 5 | Level 4, and cost and value are reviewed on a schedule, and reuse measurably reduces repeat work. |

- **Measure:** Count shared guides and scripts. Count agent principle notes by status, and the latest date in each work log. Look for eval results and cost records.
- **Evidence:** File listings and dates; review notes.

## Overall score

- **Overall score** = the average of the scored dimensions, to one decimal, out of 5.
- **Stage scores:** average the dimensions in each stage (Intelligence: 1–5; Decisions and execution: 6–8; Shared context: 9; Upkeep: 10–11). The stage scores show whether the vault is still mostly recording what happened, or is helping decide and act.
- **Weakest link:** also report the lowest dimension score. A second brain that connects intelligence, decisions and execution is limited by its weakest stage.

## Month-over-month trend

| Dimension | Baseline | Month 1 | Month 2 | Month 3 |
|---|---|---|---|---|
| 1. Capture and intake completeness | | | | |
| 2. Findability and interrogation | | | | |
| 3. Verification and trust | | | | |
| 4. Intelligence to recommendations | | | | |
| 5. Sensing and review rhythm | | | | |
| 6. Decisions, execution and guardrails | | | | |
| 7. Decision and outcome learning | | | | |
| 8. Tracking execution, outcomes and value | | | | |
| 9. Shared context and relationships | | | | |
| 10. Inbox zero and extraction | | | | |
| 11. Reuse, agent checks and cost | | | | |
| **Overall** | | | | |
| **Lowest** | | | | |

Add one column per monthly review, headed by the review date. Mark a change in method with a footnote.

## Top 3 moves to raise the lowest scores

1. Take the lowest dimension. If several tie, start with the one in the earliest stage: intelligence, then decisions and execution.
2. For each of the three lowest, propose one move that would raise it by one level, with the measure that will show the change next month.
3. Record the owner's decision on each move: approve, defer or reject.

| Rank | Dimension | Score | Proposed move | Measure next month | Owner decision |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

## Monthly routine

Run the scorecard in the monthly review. Save a dated scorecard note with the scores, evidence, trend table and top 3 moves. Copy the new column into the trend table of the scorecard note, or keep the trend in each monthly note and link back to the baseline.

## Credits

- [McKinsey & Company on X, Dec 20, 2026](https://x.com/McKinsey/status/2134700409570640310) and [the same post on Nov 20, 2026](https://x.com/McKinsey/status/2123567062580703298) — the chart "What the enterprise's 'second brain' enables", and the shift from understanding what happened to deciding what to do next.
- [McKinsey, The AI operating system: A new way for CEOs to run the enterprise](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-ai-operating-system-a-new-way-for-ceos-to-run-the-enterprise) — decisions and outcomes captured by the system, and measuring agents by outcomes and value.

Related guides: [Second Brain North Star (Generic)](01-north-star.md), [Company Vault Ongoing Operating Loops](05-company-vault-ongoing-operating-loops.md), [Agent Operating Rules](../03-agent-os/10-agent-operating-rules.md), and [Scheduled routines and upkeep](../03-agent-os/04-scheduled-routines-and-upkeep.md).
