---
type: guide
status: active
created: 2026-12-25
updated: 2027-01-01
share: shareable
---

# Newsletters Pipeline

Active for newsletters filed manually or delivered as assistant drops, and for individual newsletter issues processed from mail by the Vault Keeper. Fully automated newsletter sweeps remain **planned** (see below). This guide is part of [Google Account Pipeline](02-google-account-pipeline.md), which also covers ordinary mail, contacts and archiving.

## Stage 1 - Capture

1. Check for an existing source for the same issue before filing, so the same email is not filed twice.
2. Save the full original message, sender, issue date and public issue URL in `10 Sources`, with `source_type: newsletter`. Keep the original in a `.raw-source.md` sidecar. Remove secrets and subscriber tokens.
3. Every assistant drop for a newsletter or knowledge email must include the full message and **every linked URL in the original email**, with its label, as well as the mailbox or public issue link. A drop containing only a mailbox link is incomplete. The Vault Keeper opens the original message through an authorized connection, recovers the full text and all links, and only then extracts ideas.
4. Follow the shared rules in [Idea extraction fidelity](../01-philosophy/08-methods.md#idea-extraction-fidelity). Capture every content link, including articles, videos with full transcripts, podcasts with full transcripts, and referenced posts and threads.

## Stage 2 - Extract ideas

1. Separate author statements from sponsorships and quoted material, and attribute each to its author. Skip a sponsored link only when it is purely promotional; extract any reusable lesson in sponsored content.
2. Apply [Idea extraction fidelity](../01-philosophy/08-methods.md#idea-extraction-fidelity) to the whole issue and all linked content. Read news roundups item by item: time-bound news may stay source-only, but every reusable tactic becomes an idea.
3. Write one idea per real lesson, with no cap per issue. Cite verbatim evidence. Link new ideas and existing ideas that already cover the lesson to the source.
4. Send unresolved incomplete captures and ideas below 70% certainty to the owner, with the recorded gap or a draft idea and a recommendation.

## Completion checklist

- [ ] The full original message, sender, issue date and all original links are saved.
- [ ] The author's core thesis is recorded in the author's own framing, keeping named concepts.
- [ ] Every content link is saved in full, with transcripts for videos and podcasts, or is recorded as unreachable. Every skipped link is logged with its category and reason.
- [ ] Every section, including each item in a news roundup, was reviewed for reusable lessons. Example lists and roadmaps stay together.
- [ ] Each new or existing idea is linked to or from the source, or the source records why it is source-only.
- [ ] Completeness check passes: `python 04-source-pipelines/scripts/check_source_link_capture.py --vault VAULT --strict "SOURCE_NOTE.md"`.
- [ ] Claim check passes: `python 04-source-pipelines/scripts/verify_x_intake_claims.py --vault VAULT "IDEA_NOTE.md"`.

## Automated newsletter sweeps - Planned

A fully automated workflow that collects newsletters on a schedule, follows all their links and prepares ideas remains planned. When built, it must use the same shared extraction rules and completion checklist. The link completeness check is run by hand during intake; it is not attached to a scheduled routine.
