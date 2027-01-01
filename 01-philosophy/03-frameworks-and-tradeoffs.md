---
type: guide
status: active
created: 2026-12-25
updated: 2027-01-01
share: shareable
---

# Frameworks and tradeoffs

I adapted parts of five methods for agents. The vault has one intake process and one editor. Clear ideas (70% certainty or higher) are promoted into `20 Knowledge/Ideas` automatically, and ideas below 70% certainty come to me in review batches. I still approve merges, renames, deletions and promotions into `40 Projects`.

This is an independent, unofficial open-source project and is not affiliated with or endorsed by any of the authors or companies mentioned.

## David Allen - Getting Things Done (GTD)

### What I pull

Write down each commitment, clarify its meaning and choose the next action. One Inbox and Inbox Zero give all channels one review process I trust. Zero means I know each item's destination, next action or blocker. Work can remain open.

### What I drop or change for AI agents

Scripts file routine items. Agents flag exceptions and build action lists from project records. I skip manual sorting and separate lists for each context.

### The tradeoffs

Saving a request takes seconds. One bad rule can hide every similar request. Each week, sample filed items and check commitments against project logs. Fix the rule before the next run.

## Tiago Forte - PARA and Building a Second Brain

### What I pull

Organize work by how soon you can act. Projects have finish lines. Areas have standards to maintain. Resources support the work. Archive inactive material.

### What I drop or change for AI agents

Numbered folders remove repeated filing decisions. Split Resources in two. Keep originals intact in `10 Sources` and interpretations in `20 Knowledge`. Link each project to the same original.

### The tradeoffs

Scripts and agents infer destinations from input types. That limits quick changes. When changing folders, check script paths, templates and agent rules.

## Niklas Luhmann - Zettelkasten

### What I pull

Give each idea one note. Explain how it supports or contradicts another. Keep raw evidence separate so anyone can check the claim. Linking two observations can suggest a test.

### What I drop or change for AI agents

Generate stable IDs instead of assigning letters and numbers by hand. Agents draft cards, quote exact passages and suggest links. I check evidence. The Vault Keeper files clear ideas (70% certainty or higher) in `20 Knowledge/Ideas` and sends ideas below 70% certainty to me in review batches.

### The tradeoffs

Agents can review hundreds of saved items. Plausible summaries can say little. Hold drafts if I can't find the evidence or the connection goes unexplained.

## Dan Martell - Personal and professional CRM

### What I pull

Keep relevant contact details, addresses, stated preferences and a dated interaction history for each person and organization. Before meetings, check the last commitment and the project it affects.

### What I drop or change for AI agents

Skip duplicate manual entry in a separate hosted CRM. The Vault Keeper maintains private Markdown records from dated intake notes and links them to projects. If identity is uncertain, it must ask me before combining records.

### The tradeoffs

I control the plain text and can follow links directly to the work. There are no built-in email sequences or sales dashboards. Limit access and check periodically for outdated details.

## Andrej Karpathy - LLM Wiki

### What I pull

I use the [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) approach. I compile what I learn once into linked Markdown notes. With retrieval-augmented generation (RAG) over raw chunks, I rebuild the answer each time I ask. I file reusable syntheses back in the wiki so each question builds on earlier work.

I run Wiki Lint regularly. I look for contradictions, claims that newer evidence has superseded and orphan notes that belong with an existing idea.

### What I drop or change for AI agents

I skip a separate `log.md`. Updating one file with every commit invites merge conflicts during Obsidian sync. It also duplicates the audit trail. I use Git history for the Weekly Learnings Digest. If Git history is unavailable, the script reads `created` and `updated` from note front matter.

I keep a flat `index.md` out of Git. With thousands of raw sources, updating that list adds bulk to every intake commit. I build a local FTS5 index from the notes and rank matches with BM25. The index stays outside Git. I use scheduled topic menus and digests to browse. Before I add vector or hybrid search such as qmd, I test it against BM25 on real questions. It has to find relevant notes that BM25 misses.

I use existing PARA folders and skip a separate `Syntheses` folder. I send tradeoffs and comparisons to `70 Decisions and Reviews`. For project analyses, I name the active project in `40 Projects`. If the script finds no matching folder, it uses `70 Decisions and Reviews`.

I use a mechanical evidence gate. The script checks that a wikilink or full path in the analysis points to an existing note in `10 Sources` or `20 Knowledge`. It holds drafts without a valid citation. When the check passes, it sets `status: draft` and `ai_generated: true` and files the synthesis without waiting for me. The check confirms the citation exists. The claim still needs review. Clear ideas (70% certainty or higher) are promoted into `20 Knowledge/Ideas` automatically, and ideas below 70% certainty come to me in review batches.

I include a free mechanical scan in the weekly digest. It checks for orphans, near-duplicate idea titles and stale active projects. I run semantic Wiki Lint with an LLM monthly, or early if Git records 15 or more new Knowledge notes in a week. I limit the review to notes touched in the last 30 days or linked to active projects. I ask for up to 5 high-impact items, or 0 if none qualify. These limits save tokens and prevent alert fatigue.

I also borrow from [ai-memory](https://github.com/akitaonrails/ai-memory). A date and a named source make it easier to decide which claims to check first. A local script can flag overdue dates and explicit conflicts, but a reader still has to weigh the evidence.

### The tradeoffs

Without a flat index, I need a small search script. Bots must respect `status: draft` until I confirm the claims. Otherwise, later answers can repeat an AI summary as fact. The 5-item cap favors fixes that affect active projects. Some cleanup waits.

The [vault layout](../02-vault-architecture/01-vault-framework.md) combines all five methods.
