---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-28
share: shareable
---

# Other pipelines roadmap

This page covers the source types beyond the [X Pipeline](01-x-pipeline.md) and the [Google Account Pipeline](02-google-account-pipeline.md) (Gmail, Calendar and Drive). It separates what already works from what is still planned.

## Already works

- **PDFs, ad hoc.** A PDF sent in by hand is filed as a source note, with the extracted text kept beside it in a `.raw-source.md` sidecar. The original stays intact. Quotations and table units are checked against the rendered page, with page numbers.
- **Web pages, ad hoc.** A web page sent in by hand is filed as a source note with its canonical URL, retrieval date and page text. Quoted passages are checked against that saved version, and later changes are flagged.

Both follow the same evidence rule as X intake. Cite verbatim evidence. Send incomplete captures and decisions below 70% certainty to the owner.

## Still planned

- **Automated YouTube.** Save the video ID, description, captions and timestamped transcript through official APIs only, with no approach that puts the owner's accounts at risk of a ban. Check each claim against the spoken passage and its timestamp.
- **Automated newsletters.** Mail and newsletter extraction already runs through [the Google Account Pipeline](02-google-account-pipeline.md#mail). A fully automated newsletter workflow remains planned. Save the original message, issue date and linked articles in private storage. Separate author statements from sponsorships and quoted material.

The planned pipelines keep the same evidence rule. Cite verbatim evidence. Send incomplete captures and decisions below 70% certainty to the owner.
