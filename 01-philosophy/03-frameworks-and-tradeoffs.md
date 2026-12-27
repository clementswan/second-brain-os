---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-25
share: shareable
---

# Frameworks and tradeoffs

I adapted parts of four methods for agents. The vault has one intake process and one editor. I approve each promotion into knowledge.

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

Generate stable IDs instead of assigning letters and numbers by hand. Agents draft cards, quote exact passages and suggest links. I check evidence and approve entries into Knowledge. The Vault Keeper files approved ideas in `20 Knowledge/Ideas`.

### The tradeoffs

Agents can review hundreds of saved items. Plausible summaries can say little. Hold drafts if I can't find the evidence or the connection goes unexplained.

## Dan Martell - Personal and professional CRM

### What I pull

Keep relevant contact details, addresses, stated preferences and a dated interaction history for each person and organization. Before meetings, check the last commitment and the project it affects.

### What I drop or change for AI agents

Skip duplicate manual entry in a separate hosted CRM. The Vault Keeper maintains private Markdown records from dated intake notes and links them to projects. If identity is uncertain, it must ask me before combining records.

### The tradeoffs

I control the plain text and can follow links directly to the work. There are no built-in email sequences or sales dashboards. Limit access and check periodically for outdated details.

The [vault layout](../02-vault-architecture/01-vault-framework.md) combines all four methods.
