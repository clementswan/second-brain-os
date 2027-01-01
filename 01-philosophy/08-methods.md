---
type: guide
status: active
share: shareable
created: 2026-12-20
updated: 2027-01-01
---

# Second Brain Methods (Generic)

The methods a personal vault combines, each with what it is, the problem it solves, how a vault can use it, and where textbook practice usually needs changing. Companion to [Second Brain North Star (Generic)](01-north-star.md) and [Second Brain Vault Framework (Generic)](../02-vault-architecture/01-vault-framework.md).

## Zettelkasten

- **Core ideas:** small notes with one idea each, written in your own words, linked to each other. The links do the work of combining ideas (Niklas Luhmann's slip box).
- **Problem it solves:** ideas from different fields never meet, and saved material is not reused. Maintenance is the historic struggle.
- **How a vault uses it:** evergreen one-idea notes in `20 Knowledge/Ideas`, linked from topic menus and maps in `20 Knowledge`. Raw sources stay in `10 Sources` and are linked, never rewritten.
- **What to change from the textbook:** hang notes off topic menus instead of a numbered sequence. Use stable IDs in front matter so renames never break links. Let the assistant file ideas it is confident about (for example, at least 70% sure) and bring borderline ones to the owner as drafts with a recommendation.
- **Weak spots to watch:** cluster notes that grow far past one screen, folders with similar names that cause misfiling, and batch approval becoming a bottleneck.

## PARA

- **Core ideas:** sort by actionability: Projects (finite, with a finish line), Areas (ongoing responsibilities), Resources (reference), Archive (inactive) (Tiago Forte).
- **Problem it solves:** a lot is consumed and little is used. Knowledge should show up when a project needs it.
- **How a vault uses it:** `40 Projects` (one folder per project with a brief, backlog and log), `60 Responsibilities and Areas`, `10 Sources` and `20 Knowledge` as Resources, `90 Archive`.
- **What to change from the textbook:** split Resources into Sources and Knowledge. Keep evergreen and opportunity ideas together in `20 Knowledge/Ideas`. Give each Area a standard and a review rhythm. Require every project to state an outcome, a "done when" list, an owner and a status, so no project exists without a completion condition.
- **Weak spots to watch:** ideas that accumulate faster than they are reviewed, and no written reason for why PARA was chosen over alternatives.

## Personal CRM

- **Core ideas:** one page per person and organization, with what actually helps the relationship.
- **Problem it solves:** relationships drift, and context is missing before a call or a meeting.
- **How a vault uses it:** `50 People and Organizations`. Each person note has a Contact section (email, phone, street address) and a section for personal details and preferences (food and drink, allergies, interests, family, birthday), each with a source and date. Organization pages double as company records that project briefs link to.
- **What to change from the textbook:** record preferences only when stated or plainly shown, never guessed. Fill pages from email and calendar, most recent contacts first, then work backward. Assistants read only the pages their job needs.
- **Never store:** passwords, tokens, secrets or full account numbers.
- **Weak spots to watch:** older relationships stay thin if the backward fill never happens.

## Getting Things Done (inbox zero)

- **Core ideas:** capture everything into trusted inboxes, process each to zero (delete, delegate, defer, do, or file as reference), and run a weekly review (David Allen).
- **Problem it solves:** competing task lists and unclear priorities make the next action hard to choose.
- **How a vault uses it:** a quick-capture inbox for you and a drop folder for assistants feed the vault keeper, who files each item and adds a dated line to the project's log when it belongs to one. A coordinating assistant runs the daily check and weekly review and records them in `70 Decisions and Reviews`. Every inbox has one owner.
- **What to change from the textbook:** count every inbox (email, messages, chat, assistant notes), not only the vault. Let assistants process to zero and bring you only decisions.
- **Weak spots to watch:** inboxes without a named owner, and reviews that are skipped when work is busy.

## Script-first capture

- **Core idea:** let plain scripts do the repetitive capture, extraction and cleanup work, and keep assistants for the steps that need access or judgment.
- **Problem it solves:** an assistant that steers dozens of small fetch, OCR and transcription steps uses a lot of time and budget, and results drift between runs.
- **How a vault uses it:** social bookmark intake runs in four stages: a minimal batched API capture, one command for all local and web capture and bundling, offline judgment by a coding agent with a certainty gate, and deterministic cleanup and ledger updates. See [Second Brain Automation and Path Conventions (Generic)](../02-vault-architecture/03-automation-and-paths.md).
- **What to change from the textbook:** do not rely on an assistant's memory of a procedure. Encode each rule (thread queries, parent posts, OCR labels, the certainty gate, excluded categories) in the scripts and their tests.
- **Weak spots to watch:** scripts that silently skip a failed fetch, and cleanup steps that remove items before review decisions are recorded.
- **Capture hardening patterns:** fetch structured JSON endpoints first where available (such as Discourse topic `.json` URLs), treat CAPTCHA or bot-challenge pages as failed fetches rather than content and hold thin fetches instead of reviewing them as empty, retry local speech-to-text with voice-activity filtering disabled when transcript density is low and OCR end-card frames on short or teaser clips, and score quoted or replied-to posts as the primary substance on pointer bookmarks.

## Idea extraction fidelity

See [General Intake](../04-source-pipelines/00-general-intake.md): [Stage 1 - Capture](../04-source-pipelines/00-general-intake.md#stage-1---capture) and [Stage 2 - Digestion](../04-source-pipelines/00-general-intake.md#stage-2---digestion).

### Recording captured and skipped links

See [Recording captured and skipped links](../04-source-pipelines/00-general-intake.md#recording-captured-and-skipped-links).
