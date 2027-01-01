---
type: guide
status: active
created: 2026-12-25
updated: 2027-01-01
share: shareable
---

# Newsletters Pipeline

Active for newsletters and knowledge emails filed manually or delivered as assistant drops, and for individual issues processed from mail by the Vault Keeper. Fully automated newsletter sweeps remain **planned** (see below). Capture here, then digest with [General Intake](00-general-intake.md). [Google Account Pipeline](02-google-account-pipeline.md#mail) covers mail tasks, contacts and archiving.

## Stage 1 - Capture

1. Match an existing source by sender and issue or message date before filing.
2. Save the full original message, sender, issue or message date, public issue URL when one exists, and a reference to the mailbox message in `10 Sources`. Use `source_type: newsletter` for newsletters. Keep the original in a `.raw-source.md` sidecar.
3. Assistant drops must include the full message and **every linked URL in the original email**, with its label, as well as the mailbox or public issue link. A drop containing only a mailbox link is incomplete. The Vault Keeper opens the original message through an authorized connection and recovers the full text and all links. Collect links hidden behind text in the original email as well as those written out in plain text.
4. Email links often contain subscriber-specific tracking, and issues often mix sponsored sections or quoted material with the author's own writing. Mark those sections in the saved source so they remain distinguishable.

## Stage 2 - Extract ideas

Continue with [Stage 2 - Digestion](00-general-intake.md#stage-2---digestion) and run the [checks](00-general-intake.md#checks).

## Automated newsletter sweeps - Planned

A fully automated workflow that collects newsletters on a schedule remains planned. It must use [General Intake](00-general-intake.md).
