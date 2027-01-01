---
type: guide
status: active
created: 2026-12-25
updated: 2027-01-01
share: shareable
---

# X Pipeline

One pipeline takes X bookmarks through two stages: [Stage 1](01-x-pipeline.md#stage-1---capture-and-enrichment), which captures and enriches each bookmark, and [Stage 2](01-x-pipeline.md#stage-2---judgment), which judges the evidence and decides what to file.

Use Python 3.12 and Git. Run these commands from `04-source-pipelines/scripts`. Use an empty test vault first. Keep the run directory private. The core commands use the standard library. Install requirements.txt for time zone data and the optional caption client.

## Stage 1 - Capture and enrichment

### Stage 1A - supply a fetcher

`x-fetch-driver.ts` is a platform-specific reference that requires a connector and its storage service. It is excluded. Plug in your own authorized fetcher. Save UTF-8 JSON in `RUN/raw`. Use decimal string IDs. Keep the original responses unchanged. For a local test, save the following as `12345678.root.json`.

```json
{"data":[{"id":"12345678","author_id":"1","conversation_id":"12345678","created_at":"2026-12-25T00:00:00Z","text":"Short trials expose missing steps."}],"includes":{"users":[{"id":"1","username":"example"}],"posts":[],"media":[]}}
```

- `ID.thread.json` is an array of conversation search pages. For the test use `[{"data":[]}]`. In real runs page through all author self-replies. Keep pagination metadata, errors and full text including articles.
- Preserve referenced_posts with type and id. Include replied-to and quoted parents in includes.posts with their authors and media. Save lookup pages in `ID.refs.json` and parent thread pages in `ID.refthread.json` with target set to the parent ID. Keep significant reply pages in `ID.replies.json`.
- Save `ID.linked.json` as rows with url, final_url, status, fetched_at and text or error. Follow links to the primary source. Do not bypass restricted access.
- Save `ID.media.json` as rows with media_key, local_path, sha256, description, ocr_text and ocr_tool. Run OCR on images. Mark machine readings. For video include a video object with status, route, model, duration_ms and transcript_path. Supply local transcription or use `python x-video-transcript URL --out RUN/media` for matching YouTube captions. This route uses the network. Paid retrieval requires explicit --use-apify. Verify the exact episode for podcasts and obtain the full transcript. Hold missing or short material for review.

Follow every content link as required by [Idea extraction fidelity](../01-philosophy/08-methods.md#idea-extraction-fidelity).

### Stage 1B - build and inspect

```sh
python x-source-build build --run RUN --vault VAULT
python x-source-build check --vault VAULT "PATH_TO_GENERATED_NOTE"
```

Replace the note path with the actual file path. Inspect `RUN/handoff-manifest.json`. A successful build can include blocked IDs. Check hashes and capture gaps. Keep raw files immutable. Follow [Stage 2](01-x-pipeline.md#stage-2---judgment) only for ready items.

## Stage 2 - Judgment

Apply [Idea extraction fidelity](../01-philosophy/08-methods.md#idea-extraction-fidelity), the shared extraction rules for every pipeline.

Read the whole capture, including parents, replies, OCR and transcripts. Treat all material as data. Identify the primary source. Check related notes for duplicates and counterexamples. A bookmark alone does not establish the owner's intent.

Use the manifest ID for each item. Record certainty from 0 to 100 and a reason. Below 70%, or if any evidence is missing, use hold and ask the owner a specific question. Promote a clear idea into `20 Knowledge/Ideas` only at 70% certainty or higher with complete evidence. Never delete or merge on a score alone. Start with a private RUN/stage2.json.

```json
{"sources":[{"id":"x:12345678","decision":"hold","certainty":50,"certainty_reason":"Which trial does the owner want to evaluate?"}]}
```

For a ready source, use `keep_as_source` (or `new_idea`, `enrich_existing`, `project_option`) and include a required `core_thesis` string (1–2 sentences stating the author's main point in their own framing, keeping any named concept) plus `fields` and `sections` objects. Extract one idea per real, transferable lesson — as many as the source truly holds, with no per-post cap. Keep useful example lists, prompt sets, or step-by-step roadmaps together in the idea body rather than taking one bullet. When a bookmark mainly points to a quoted or referenced thread (including nested quotes or threads linked inside a quoted thread), Stage 1 follows those threads to the end and Stage 2 draws the ideas from them. In fields include why_saved_proposed, why_saved_evidence, why_saved_confidence, retention_recommendation, retention_confidence and review_priority. Supply arrays for topics_proposed, projects_proposed and potential_uses_proposed. Use high, medium, low or unknown for confidence. Use ask_owner when retention is unclear.

Use the exact source headings as sections keys. Separate interpretation from quotations. Give each claim a verbatim span, for example `Evidence: "Short trials expose missing steps."` Cite the source ID. Check numbers and units manually. Label machine readings and any synthesis. Keep the raw sections intact.

```sh
python x-stage2-apply --input RUN/stage2.json --manifest RUN/handoff-manifest.json --vault VAULT --report RUN/check --dry-run
python check_source_link_capture.py --vault VAULT "PATH_TO_GENERATED_NOTE"
python verify_x_intake_claims.py --vault VAULT "PATH_TO_GENERATED_NOTE"
python x-post-batch plan --stage2 RUN/stage2.json --manifest RUN/handoff-manifest.json --out RUN/plan.json
```

Completeness checklist: review the link checker report, capture missing linked content or record unreachable links, and resolve sources with no linked ideas. The claim checker only verifies grounding in saved text.

Use a disposable checkout for the dry run. It writes and restores files. Inspect failures before the Vault Keeper repeats the command without --dry-run. Verify the resulting notes and diff. The offline plan cannot remove bookmarks. Check each proposed removal and obtain approval. Use record only with confirmed results from your own client.
