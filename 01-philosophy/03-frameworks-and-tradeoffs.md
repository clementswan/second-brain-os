---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-25
share: shareable
---

# Frameworks and tradeoffs

This kit adapts four existing approaches for a vault that agents maintain. One intake process, one editor and owner approval for new knowledge are choices we made for this kit.

This is an independent, unofficial open-source project and is not affiliated with or endorsed by any of the authors or companies mentioned.

## David Allen — Getting Things Done (GTD)

### What we pull

Capture commitments outside your head. Clarify each item and decide the next action. We apply GTD through One Inbox and an Inbox Zero habit. All channels feed one trusted review process. Zero means each item has a destination, a next action or a named blocker. Work can still be open.

### What we drop or change for AI agents

Scripts file routine items. Agents flag exceptions and build action lists from project records. The owner can skip manual sorting and avoid keeping a separate list for every context.

### The tradeoffs

Capture takes seconds. A bad rule can also hide a whole class of requests. Each week, sample filed items and check that commitments appear in the right project log. Correct the rule before the next run.

## Tiago Forte — PARA and Building a Second Brain

### What we pull

Organize by how soon you can act. Projects have a finish line. Areas have standards to maintain. Resources support the work. The Archive holds inactive material.

### What we drop or change for AI agents

Replace ad hoc filing with numbered folders. Split Resources into immutable originals in `10 Sources` and reusable interpretations in `20 Knowledge`. Link to the same original from each project that uses it.

### The tradeoffs

Scripts and agents can predict the destination from the input type. The fixed scheme limits flexibility. A folder change requires a review of script paths, templates and agent rules.

## Niklas Luhmann — Zettelkasten

### What we pull

Give each idea its own note. Explain how it supports or contradicts another idea. Keep raw evidence separate so a reader can check the claim. A link between two observations can suggest a useful test.

### What we drop or change for AI agents

Use generated stable IDs in place of hand-assigned alphanumeric sequences. Agents draft cards, cite exact passages and suggest links. The owner checks the evidence and approves promotion into Knowledge. The Vault Keeper files approved ideas in `20 Knowledge/Ideas`.

### The tradeoffs

Agents can process hundreds of saved items. They can also produce shallow summaries that sound convincing. Hold a draft if its evidence is missing or if it cannot explain the connection.

## Dan Martell — Personal and professional CRM

### What we pull

Keep a record for each person and organization. Include relevant contact details, addresses, stated preferences and a dated history of interactions. Before a meeting, check the last commitment and the project it affects.

### What we drop or change for AI agents

The Vault Keeper maintains private Markdown records from dated intake. This replaces manual data entry in a separate hosted CRM. Link each record to project notes. Ask the owner about uncertain identities before combining records.

### The tradeoffs

The owner controls the plain text and can follow links directly to the work. There are no built-in email sequences or sales dashboards. Private records need access limits and periodic checks for stale facts.

Continue with the [vault layout](../02-vault-architecture/01-vault-framework.md).
