---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-25
share: shareable
---

# X bookmarks from a local capture

Use Python 3.12 and Git. Run these commands from `04-source-pipelines/scripts`. Use an empty test vault first. Keep the run directory private. The core commands use the standard library. Install requirements.txt for time zone data and the optional caption client.

## Stage 1A - supply a fetcher

`x-fetch-driver.ts` is a platform-specific reference that requires a connector and its storage service. It is excluded. Plug in your own authorized fetcher. Save UTF-8 JSON in `RUN/raw`. Use decimal string IDs. Keep the original responses unchanged. For a local test, save the following as `12345678.root.json`.

```json
{"data":[{"id":"12345678","author_id":"1","conversation_id":"12345678","created_at":"2026-12-25T00:00:00Z","text":"Short trials expose missing steps."}],"includes":{"users":[{"id":"1","username":"example"}],"posts":[],"media":[]}}
```

- `ID.thread.json` is an array of conversation search pages. For the test use `[{"data":[]}]`. In real runs page through all author self-replies. Keep pagination metadata, errors and full text including articles.
- Preserve referenced_posts with type and id. Include replied-to and quoted parents in includes.posts with their authors and media. Save lookup pages in `ID.refs.json` and parent thread pages in `ID.refthread.json` with target set to the parent ID. Keep significant reply pages in `ID.replies.json`.
- Save `ID.linked.json` as rows with url, final_url, status, fetched_at and text or error. Follow links to the primary source. Do not bypass restricted access.
- Save `ID.media.json` as rows with media_key, local_path, sha256, description, ocr_text and ocr_tool. Run OCR on images. Mark machine readings. For video include a video object with status, route, model, duration_ms and transcript_path. Supply local transcription or use `python x-video-transcript URL --out RUN/media` for matching YouTube captions. This route uses the network. Paid retrieval requires explicit --use-apify. Verify the exact episode for podcasts and obtain the full transcript. Hold missing or short material for review.

## Stage 1B - build and inspect

```sh
python x-source-build build --run RUN --vault VAULT
python x-source-build check --vault VAULT "PATH_TO_GENERATED_NOTE"
```

Replace the note path with the actual file path. Inspect `RUN/handoff-manifest.json`. A successful build can include blocked IDs. Check hashes and capture gaps. Keep raw files immutable. Follow [Stage 2](02-x-stage-2-judgment.md) only for ready items.
