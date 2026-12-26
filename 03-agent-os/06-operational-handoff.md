---
type: guide
status: active
share: shareable
created: 2026-12-20
updated: 2026-12-23
---

# Second Brain Operational Handoff (Generic)

A template for the one note a new assistant or person reads to take over operating a vault: where things stand, where things go, how identity and naming work, how new material comes in, how upkeep is done, and what is off limits. Fill in the bracketed parts for a real vault. Companion notes: [Second Brain Standards (Generic)](../02-vault-architecture/02-standards.md) and [Second Brain Vault Framework (Generic)](../02-vault-architecture/01-vault-framework.md).

## Current state

- Date of the last structural change: [date]. What it was: [one line].
- Stable IDs, not filenames or paths, are the canonical identity of a note. An external index (if you keep one) records current paths, historical paths and relationships.
- Folder roots that were retired: [list, or "none"]. Do not recreate a retired root. Its originals stay read-only in the archive with their original identities.

## Current working roots

- `00 Inbox`: quick capture and unprocessed material.
- `10 Sources`: canonical source records and source media references. Kept forever.
- `20 Knowledge`: living synthesis, maps and frameworks. One-idea notes live in `20 Knowledge/Ideas`.
- `40 Projects`: finite outcomes and their project files.
- `50 People and Organizations`: confirmed entity records. People pages hold contact details, street address, birthday, stated preferences and history.
- `60 Responsibilities and Areas`: confirmed ongoing accountabilities.
- `70 Decisions and Reviews`: decisions, daily records and review notes.
- `90 Archive`: inactive material and protected migration quarantine.
- `99 System`: templates, guides, standards, reports and system documentation, in two layers (shareable and personal).

## Identity and naming

- Never derive canonical identity from a filename, title, path, topic, status or folder.
- Keep the existing stable ID when a note is renamed or moved.
- Collision-check both case-insensitive paths and stable IDs before creating a record.
- Follow the filename rules in the templates and the source extraction guide.
- Never create a replacement record merely because an existing filename is poor.

## Ingestion

- Capture new material in the inbox or through an approved importer.
- Resolve the canonical source identity before interpreting it or creating an idea from it.
- For web and social sources, inspect the whole thread or article, quoted and replied context, linked pages and media, not only the first post.
- Assistants hand material to the vault keeper through the intake folder. They do not write to the vault.
- Do not store credentials in the vault, in version control, in reports, in prompts or in logs.
- Supply a fetcher and media processing for [X intake](../04-source-pipelines/01-x-pipeline-quickstart.md). Review the manifest, verify claims and approve any cleanup separately.

## Maintenance

- Pass the vault path explicitly to every automation.
- Rebuild or incrementally update the external index after note changes.
- Validate the index against the vault after structural work.
- Back up both the vault and the index before structural batches.
- Treat any old backup copy as read-only reference material.

## Remaining operational work

List the normal review queues here so nobody mistakes them for unresolved problems:

- [N] source records awaiting human review.
- [N] idea notes awaiting review.
- [Recurring workflows still to build, for example a weekly review.]
- Known inert items, such as broken links that live only inside preserved historical snapshots. Do not rewrite them without a reason that preserves provenance.

## Safety boundary

Do not, without explicit approval from the owner: permanently delete migration quarantine, regenerate stable IDs, infer sensitive personal or medical details, activate projects, or turn AI suggestions into confirmed metadata. Audit any newly discovered legacy record against the existing index before creating a new entity.
