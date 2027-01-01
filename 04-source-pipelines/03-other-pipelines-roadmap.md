---
type: guide
status: active
created: 2026-12-25
updated: 2027-01-01
share: shareable
---

# Other pipelines roadmap

This page covers capture for sources beyond the [X Pipeline](01-x-pipeline.md), the [Google Account Pipeline](02-google-account-pipeline.md) and the [Newsletters Pipeline](04-newsletters-pipeline.md). Every channel here follows [General Intake](00-general-intake.md).

## Already works

- **PDFs, ad hoc.** Keep the extracted text in a `.raw-source.md` sidecar beside the intact original. Check extracted quotations and table units against the rendered page, with page numbers.
- **Web pages, ad hoc.** Save the canonical URL and retrieval date with the page text, and flag later changes to the web page.
- **Newsletters, manual or assistant drops.** See [Newsletters Pipeline](04-newsletters-pipeline.md).

## One-off links and files from chat

Capture a directly sent link or file with the capture guide for its type. For other files, extract the readable text into a sidecar and keep the original. Keep the owner's accompanying message beside the source, separate from the source's own text.

## YouTube and podcasts

Save the title or episode details and the description. For linked media, the transcription options are under [X Pipeline - Stage 1A](01-x-pipeline.md#stage-1a---supply-a-fetcher).

- **YouTube:** Save the video ID and keep timestamps on captions or transcripts, so each claim can be checked against the spoken passage.
- **Podcasts:** Verify the exact episode before saving its transcript.

## Still planned

- **Automated YouTube.** Automatically save videos through official APIs only, with no approach that puts the owner's accounts at risk of a ban.
- **Automated newsletters.** See [Newsletters Pipeline](04-newsletters-pipeline.md#automated-newsletter-sweeps---planned). Save any automated newsletter data in private storage.
