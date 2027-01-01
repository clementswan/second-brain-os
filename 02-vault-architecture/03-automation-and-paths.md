---
type: guide
status: active
share: shareable
created: 2026-12-20
updated: 2027-01-01
---

# Second Brain Automation and Path Conventions (Generic)

Rules for the scripts and tools that read or write a vault. Replace the bracketed parts for a real setup. Companion notes: [Second Brain Operational Handoff (Generic)](../03-agent-os/06-operational-handoff.md) and [Second Brain Standards (Generic)](02-standards.md).

## Canonical live paths

Write these down once, in one place, and keep them current:

- Vault: [path to the live vault on the machine that owns it]
- External system root: [path to the folder that holds the index, backups and logs]
- Index database: [path to the index file]

Automation accepts the vault path as an explicit argument whenever practical. The live vault is the source of current file state. An old backup copy is legacy reference material and is never the default write or migration target.

## Active automation

- Indexing scripts keep the external index current (full rebuild and incremental update).
- Backup and restore scripts protect the index.
- Capture and enrichment scripts for web and social sources must preserve canonical source identity and the extraction rules in the source template and the extraction guide.
- A filename check script and a leak-check script run before every commit. Unit tests cover both.

## Local search and review

Keep a rebuildable SQLite FTS5 index outside the vault. After a successful filing batch, run one incremental update. Compare content hashes, reindex changed notes and remove missing paths. Skip dry runs and empty batches. Warn on failure and let filing finish. Retry the update once the index is writable.

Match exact identifiers and titles first. Require all query terms in one chunk (AND), then try OR only on zero hits. Preserve quoted phrases and explicit Boolean operators. Rank with BM25 and return one result per path. Include durable guides and exclude generated reports, templates and runtime folders.

A read-only script can compare `stale_after` (`YYYY-MM-DD`) with the review date, show `verified` (`YYYY-MM-DD by <who/source>`) as provenance, and list open pairs from `contradicts` (quoted wikilinks). Count broken file links and total links, ignoring code examples and handling escaped table aliases. None of these checks needs a model.

## Script-first intake for social bookmarks

Keep the language-model assistant out of repetitive local and web loops. Use the assistant only for the few reads that need authenticated API access and for judgment. Put everything else into plain command-line scripts that are resumable, tested and safe to rerun.

Run each batch in four stages:

1. Use your own Stage 1A fetcher. Follow the [X capture contract](../04-source-pipelines/01-x-pipeline.md#stage-1---capture-and-enrichment).
2. Supply OCR and transcripts, run x-source-build and inspect the handoff manifest.
3. **Offline batch judgment.** A coding agent reads the bundle offline, with no network or API calls, applies [Stage 2 - Digestion](../04-source-pipelines/00-general-intake.md#stage-2---digestion), and returns one decision file. Items at 70% certainty or higher are filed. Items under 70% go to the owner's review queue in batches, and only after the safety net confirms that the thread, top responses and parent posts were checked. Excluded categories, such as politics, are skipped and left untouched in the source account.
4. **Deterministic cleanup and ledger updates.** After the filing and claim checks, run `x-post-batch plan --stage2 stage2.json --manifest RUN/handoff-manifest.json --out delete-plan.json`, adding `--hold-ids ID,ID` for failed checks. It sorts every bookmark into one of four buckets (remove, kept excluded category, kept for review, kept on hold) and stops if the buckets overlap or miss an ID. After explicit owner approval, the operator removes the planned bookmarks in one batched API pass. Finally, `x-post-batch record --plan delete-plan.json --results delete-results.json --batch-label "Batch N" --ledger ledger.jsonl --inventory INV.csv --review-queue queue.md` updates the removal ledger, the inventory and the review queue. It records only confirmed removals and never adds the same removal twice, so it is safe to rerun. Neither cleanup command contacts the social network.

Test the scripts with unit tests, and run the filename check and the leak check before every commit. Encode deterministic intake safeguards directly in the scripts: structured JSON-first fetching with CAPTCHA/challenge rejection and thin-fetch holds, low-density speech-to-text fallback with end-card frame OCR, and automated review checks that surface referenced posts and block false "no method" dismissals when a quoted post contains numbered steps.

## Historical automation

One-time migration scripts describe completed legacy behavior. Treat them as historical and do not run them against the current structure. Keep them for reference only.

## Target paths

Operational automation recognizes these as the current working roots: `00 Inbox`, `10 Sources`, `20 Knowledge` (including `20 Knowledge/Ideas`), `40 Projects`, `50 People and Organizations`, `60 Responsibilities and Areas` and `70 Decisions and Reviews`. `90 Archive` and `99 System` are not working roots.

When a root is retired, automation must not recreate it or write new records there. Historical records preserved in the archive keep their stable identities and stay read-only unless a separately approved recovery or correction needs access.

## Safety

Before any structural batch:

1. Confirm sync is finished.
2. Create vault and index backups.
3. Record file hashes and the version-control state.
4. Collision-check destinations.
5. Freeze competing writers where practical.

Afterward: reindex, validate stable IDs and path history, scan links, and record exceptions.
