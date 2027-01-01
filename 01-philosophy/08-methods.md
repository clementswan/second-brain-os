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

These rules are active for every source pipeline, including X, newsletters, email, manual filing and assistant drops. Pipeline guides add only their own capture instructions.

1. **State the author's core thesis first.** Before drafting any atomic idea from a source, write 1–2 sentences stating the author's main point in their own framing, keeping any named concept (for example, "the doorman's fallacy") and key qualifiers (such as the specific platform). Every idea must stay consistent with that thesis.
2. **One idea per real lesson — no cap per source.** Extract as many distinct, transferable lessons as a source truly holds, with no artificial cap per post, email, newsletter issue or linked item, and no quota to pad thin sources. Review each section of the source and of its linked content separately.
3. **Keep usable example lists and roadmaps together.** When a source's value is a set of example prompts, steps, or a roadmap, keep the list together in the idea body with verbatim evidence rather than isolating one item.
4. **Follow every content link to the end.** Capture and read every linked article or document in full, every linked video and podcast with its full transcript, and every quoted, replied-to or referenced post and its thread to the end, including nested quotes. If a clip or pointer refers to a longer talk or primary source, follow that further link and capture the full workflow or argument there. When the source mainly points elsewhere, draw the ideas from the underlying content, not from a shallow paraphrase of the wrapper.
5. **Skip only non-content links, and log them.** The only links that may be skipped are unsubscribe or subscription-management links, tracking links, profile links (as opposed to specific posts), and promotional links. Record each skipped link and its reason in the source's `## Link Capture Log` section. Resolve tracking wrappers and short links to their destination first; if the destination is content, follow it. Never open an unsubscribe link. Never copy subscriber tokens or personal tracking parameters into the log. The source's own web version and embedded decorative images are not outbound content links.
6. **Record unreachable links.** If a content link cannot be read or transcribed, try an accessible public or archived copy without bypassing restricted access. If it is still unavailable, record the URL, date, error and attempts in `## Link Capture Log`. Keep the gap visible; do not treat the item as checked or dismiss the source because its summary shows no method.
7. **Review every item in a news roundup.** Time-bound news with no reusable lesson can stay source-only. Every reusable tactic inside the same issue, including a tactic found only in a linked item, becomes an idea or links to an existing idea that already states the same lesson. Never dismiss a whole issue as "news", "dated" or a "roundup" without reviewing each item and its content links.
8. **Check completeness before finishing.** Link each extracted idea to its source. A link from the source to an existing idea also counts. Save linked articles and posts under `## Linked Source Text` and video or podcast transcripts under `## Media Transcript`. A reference list, a note saying "read", or a passed claim check does not prove that linked content was captured. If, after the full review, the source truly has no reusable lesson, keep the source and record why as `Source only`.

### Recording captured and skipped links

Use one numbered item for each saved linked item, and put the saved raw text in a fenced block so headings inside it do not split the note:

```text
## Linked Source Text

### Item 1

URL: https://example.org/article

The full saved article text.

## Media Transcript

### Item 1

URL: https://www.youtube.com/watch?v=VIDEO_ID

The full transcript.
```

For a podcast transcript saved from another platform, add `Podcast URL:` followed by the original podcast link directly below the `URL:` line.

Record exceptions in a separate section. Use the skip category `unsubscribe`, `tracking`, `profile` or `promo`:

```text
## Link Capture Log

- Skipped (profile): https://x.com/example — author profile
- Skipped (promo): https://example.org/offer — sponsored sales page
- Skipped (unsubscribe): https://example.org/unsubscribe — subscription management; not opened
- Skipped (tracking): https://example.org/tracking — tracking pixel; no content destination
- Unreachable: https://example.org/article — 2027-01-01, HTTP 403; no public archive copy found
- Source only: reason, after reading the full source and all its content links
```

Add `Source only` only when there is no reusable lesson. Remove subscriber tokens from every saved copy. Resolve tracking links to their destination before saving; if a subscriber-specific link cannot be saved safely, replace it in the saved text with a marker such as [unsubscribe link omitted] and record that category and count in the log.

Run the completeness check for each source before completing intake and, for email, before archiving it. Run from the vault root; public-kit users run the exported command from the root of the public repository:

```sh
python 04-source-pipelines/scripts/check_source_link_capture.py --vault VAULT --strict "SOURCE_NOTE.md"
```

The check is manual and read-only. With no file arguments it checks all newsletter and email sources; add `--include-x` to include X sources. Capture every uncaptured link or record why it is unreachable, and resolve every source with no linked ideas. Then run `verify_x_intake_claims.py` on the ideas to verify that their claims are grounded in the saved text.
