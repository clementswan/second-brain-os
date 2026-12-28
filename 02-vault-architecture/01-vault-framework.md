---
type: guide
status: active
share: shareable
created: 2026-12-20
updated: 2026-12-28
---

# Second Brain Vault Framework (Generic)

How a personal vault can be organized, what each folder is for, the rules that keep several assistants consistent, and a quick test for where a note goes. Companion to [Second Brain North Star (Generic)](../01-philosophy/01-north-star.md) and [Second Brain Frameworks and Tradeoffs (Generic)](../01-philosophy/03-frameworks-and-tradeoffs.md).

## Plain-English summary

- A second brain does five jobs: connect ideas, bring the right knowledge to a project when needed, keep every inbox at zero, deepen relationships, and keep the assistant team honest.
- It combines three methods: PARA (sort by what you are doing with a thing), Zettelkasten (small linked one-idea notes) and a personal CRM (one page per person), plus a Getting Things Done habit (inbox zero and a weekly review).
- Numbered folders run in the order a piece of information lives its life: capture (00), raw source (10), what it taught you (20), active work (40), people (50), ongoing duties (60), decisions and reviews (70), archive (90), and the machinery (99).
- Raw sources are never overwritten. Summaries, ideas and decisions point back to them.
- One editor writes to the vault. Everyone else drops notes in an intake folder.
- Clear ideas (70% certainty or higher) are promoted into `20 Knowledge/Ideas` automatically. Ideas below 70% certainty go to the owner in review batches. Merges, renames, deletions, promotions into `40 Projects` and new top-level folders need the owner's OK.

## The three methods

| Method | What it gives the vault | Where it lives |
|---|---|---|
| PARA | Knowledge organized around what you are building | `40 Projects`, `60 Responsibilities and Areas`, `10 Sources` and `20 Knowledge` (Resources), `90 Archive` |
| Zettelkasten | Small, linked, one-idea notes, so patterns across fields surface | `20 Knowledge/Ideas`, linked from topic menus in `20 Knowledge` |
| Personal CRM | One page per person and organization | `50 People and Organizations` |

Plus a Getting Things Done habit: every inbox goes to zero, with a short daily check and a weekly review recorded in `70 Decisions and Reviews`.

## Folder structure

Names in angle brackets are placeholders for your own projects, topics and areas.

```text
vault/
├── 00 Inbox/
├── 10 Sources/
│   ├── Articles/
│   ├── Social Media/
│   ├── Videos and Audio/
│   ├── Visual References/
│   ├── X/
│   ├── YouTube/
│   └── Other/
├── 20 Knowledge/
│   ├── Ideas/
│   └── <topic-name>/
├── 40 Projects/
│   └── <project-name>/
│       ├── Project Brief.md
│       ├── Backlog.md
│       └── Log.md
├── 50 People and Organizations/
│   ├── People/
│   └── Organizations/
├── 60 Responsibilities and Areas/
│   └── <area-name>/
├── 70 Decisions and Reviews/
│   ├── Daily/
│   ├── Decisions/
│   ├── Opportunity Reviews/
│   └── Weekly/
├── 90 Archive/
│   ├── Archived Ideas/
│   ├── Cancelled Projects/
│   └── Completed Projects/
└── 99 System/
    ├── Guides/
    ├── Indexes/
    ├── Scripts/
    ├── Standards/
    └── Templates/
```

## What each folder is for, and what it is not for

| Folder | It is for | It is not for |
|---|---|---|
| `00 Inbox` | Quick captures you jot down yourself. Assistants do not write here. They drop files in an intake folder outside the vault. | Anything confirmed. Nothing stays here once filed |
| `10 Sources` | Raw originals: posts, articles, videos, transcripts, emails, chats. Kept forever, never overwritten | Your own summaries or opinions |
| `20 Knowledge` | What the sources taught you: topic menus, maps, cluster notes, and small evergreen notes in `20 Knowledge/Ideas` (one idea per note) | Things to do |
| `40 Projects` | Finite work with a clear "done means". Each project has a brief, a backlog and an append-only log | Ongoing duties |
| `50 People and Organizations` | The CRM. Each person: contact details (email, phone, street address), birthday, location, stated personal preferences such as food, and history. Each organization: the company record that project briefs link to | Passwords, tokens, secrets or full account numbers. Guessed traits |
| `60 Responsibilities and Areas` | PARA's Areas: ongoing duties with no end date, each with a standard and a review rhythm. Company folders live here too | Interests, topics, single tasks or temporary projects |
| `70 Decisions and Reviews` | Decisions with their reasons, the decision log, daily notes, weekly reviews | Working documents (those live with their project) |
| `90 Archive` | Inactive material kept rather than deleted | Anything current |
| `99 System` | How the vault runs: standards, guides, templates, scripts, prompt kits, assistant principles and logs, and personal context | Content about your life or businesses (that belongs in the folders above) |

## The two layers inside `99 System`

- **Layer 1, shareable:** rules, how-to guides, templates and prompt kits written so a stranger could use them. No names, businesses, numbers or addresses. Front matter: `share: shareable`.
- **Layer 2, personal:** who you are, your people, businesses, preferences, voice guide, deny list and logs. Front matter: `share: personal`.
- An untagged note counts as personal, so nothing leaks by default.
- One test: "Could I send this to a stranger as is?" Yes means Layer 1. No means Layer 2. A mixed note is split into a generic note and a short personal companion that links to it.
- A leak-check script scans every shareable note for names on the personal deny list, emails, phone numbers and private links, and fails if it finds any. The deny list itself is a personal note.

## The rules that hold it together

- One assistant edits the vault.
- Sources are kept forever and never replaced.
- Interesting information never turns into a task or project automatically.
- Do not invent facts, and mark what is uncertain. Never store secrets.
- Ask the owner before merging, deleting or renaming notes, or promoting anything into a large knowledge note or a project.
- Every note has a stable ID in its front matter, so renaming or moving a file never breaks its history.
- Everything filed goes through the intake folder (assistants) or the vault inbox (owner). When it belongs to a project, the vault keeper adds a dated line to that project's log.
- Version history is the audit trail. File names must be valid on every operating system you use, checked by a script.

## Where does it go? A quick test

Ask these in order and stop at the first yes.

1. **A quick thought you have not sorted yet?** Quick-capture inbox (or the intake folder for assistants).
2. **Someone else's original material** (post, article, video, email, chat export)? `10 Sources`, unchanged.
3. **About a specific person or organization?** Their page in `50 People and Organizations`.
4. **A decision, or the record of a daily check or weekly review?** `70 Decisions and Reviews`.
5. **Part of work with a finish line?** That project's folder in `40 Projects`.
6. **Part of something you keep up with and that has no end date** (health, family, money, a running business, your personal systems)? That responsibility in `60 Responsibilities and Areas`.
7. **A principle or lesson that would still be true in five years?** A small note in `20 Knowledge/Ideas`, linked from a topic menu.
8. **Something you might do** (an opportunity or experiment)? Record it where your framework keeps opportunities, and turn it into a project only with the owner's OK.
9. **About how the vault or the assistants work?** `99 System`.
10. **Finished or no longer active?** `90 Archive`.

If nothing fits, do not create a new top-level folder. Ask the owner. A new root folder is a framework change.

## Principles that carry over to company knowledge bases

1. **Keep raw sources separate and untouched.** Every summary or policy points back to its evidence.
2. **Give each folder one job,** written in its own Start Here page, including what does not belong there.
3. **Separate finite projects (with "done means") from ongoing responsibilities (with a standard and an owner).**
4. **Write decisions down with their reasons, alternatives and a "reconsider if" line,** in one decisions folder plus a running log, so new people learn why, not just what.
5. **Have one editor or gatekeeper and an intake folder.** Everyone else contributes through intake. Structural changes, including new top-level folders, need the owner's OK.
6. **Give every record a permanent ID,** so renames and reorganizations never break links or history.
7. **Use version history as the audit trail.** Never rewrite history.
8. **No secrets and no full account numbers anywhere.** People pages hold contact details (email, phone, street address), clear stated preferences and history, because a CRM that cannot contact anyone is not useful. For a company, HR and customer data need their own access rules.
9. **Keep one knowledge base per company, separate from the personal vault.** Company material moves one way, only for notes tagged `share: shareable`.
10. **Review regularly.** A daily check and a weekly review keep the inboxes at zero and catch drift.
