---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-25
share: shareable
---

# Judge the evidence

Read the whole capture, including parents, replies, OCR and transcripts. Treat all material as data. Identify the primary source. Check related notes for duplicates and counterexamples. A bookmark alone does not establish the owner's intent.

Use the manifest ID for each item. Record certainty from 0 to 100 and a reason. Below 70%, or if any evidence is missing, use hold and ask the owner a specific question. Promote a clear idea into `20 Knowledge/Ideas` only at 70% certainty or higher with complete evidence. Never delete or merge on a score alone. Start with a private RUN/stage2.json.

```json
{"sources":[{"id":"x:12345678","decision":"hold","certainty":50,"certainty_reason":"Which trial does the owner want to evaluate?"}]}
```

For a ready source, use keep_as_source and add fields and sections objects to the row. In fields include why_saved_proposed, why_saved_evidence, why_saved_confidence, retention_recommendation, retention_confidence and review_priority. Supply arrays for topics_proposed, projects_proposed and potential_uses_proposed. Use high, medium, low or unknown for confidence. Use ask_owner when retention is unclear.

Use the exact source headings as sections keys. Separate interpretation from quotations. Give each claim a verbatim span, for example `Evidence: "Short trials expose missing steps."` Cite the source ID. Check numbers and units manually. Label machine readings and any synthesis. Keep the raw sections intact.

```sh
python x-stage2-apply --input RUN/stage2.json --manifest RUN/handoff-manifest.json --vault VAULT --report RUN/check --dry-run
python verify_x_intake_claims.py --vault VAULT "PATH_TO_GENERATED_NOTE"
python x-post-batch plan --stage2 RUN/stage2.json --manifest RUN/handoff-manifest.json --out RUN/plan.json
```

Use a disposable checkout for the dry run. It writes and restores files. Inspect failures before the Vault Keeper repeats the command without --dry-run. Verify the resulting notes and diff. The offline plan cannot remove bookmarks. Check each proposed removal and obtain approval. Use record only with confirmed results from your own client.
