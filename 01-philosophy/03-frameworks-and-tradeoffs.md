---
type: guide
status: active
created: 2026-12-25
updated: 2026-12-25
share: shareable
---

# Frameworks and tradeoffs

I took parts of four methods and changed how I use them with agents. I want one intake process, one editor and a say in what becomes knowledge. Each promotion needs my approval.

This is an independent, unofficial open-source project and is not affiliated with or endorsed by any of the authors or companies mentioned.

## David Allen - Getting Things Done (GTD)

### What I pull

I get commitments out of my head, clarify what each one means and decide what to do next. I use One Inbox and Inbox Zero across all channels. Everything comes through one review process I trust. Zero means I know where each item goes, what's next or what's blocking it. I can still have open work.

### What I drop or change for AI agents

I let scripts file routine items. Agents flag exceptions and build action lists from project records. I don't have to sort each item or keep a separate list for every context.

### The tradeoffs

It takes me seconds to save a request. One bad rule can hide every request of that kind. Each week I sample filed items and check the commitments against the project logs. I fix the rule before the next run.

## Tiago Forte - PARA and Building a Second Brain

### What I pull

I organize work by how soon I can act on it. Projects have a finish line. Areas have standards I need to maintain. Resources support the work. I put inactive material in the Archive.

### What I drop or change for AI agents

I use numbered folders so I don't have to pick a location each time. I split Resources in two. I keep the original intact in `10 Sources` and my interpretation in `20 Knowledge`. I link each project back to the same original.

### The tradeoffs

Scripts and agents can tell where something goes from the type of input. That limits what I can change on the fly. If I change a folder, I have to check script paths, templates and agent rules.

## Niklas Luhmann - Zettelkasten

### What I pull

I give each idea a note and explain how it supports or contradicts another idea. I keep the raw evidence separate so anyone can check the claim. Sometimes a link between two observations gives me something to test.

### What I drop or change for AI agents

I generate stable IDs instead of assigning letters and numbers by hand. Agents draft cards, quote exact passages and suggest links. I check the evidence and approve what goes into Knowledge. The Vault Keeper files approved ideas in `20 Knowledge/Ideas`.

### The tradeoffs

Agents can go through hundreds of saved items. A summary can sound right and still say little. If I can't find the evidence or the draft doesn't explain the connection, I put it on hold.

## Dan Martell - Personal and professional CRM

### What I pull

I keep a record for each person and organization with relevant contact details, addresses, stated preferences and a dated history of our interactions. Before a meeting I check the last commitment and which project it affects.

### What I drop or change for AI agents

I don't enter the same details by hand in a separate hosted CRM. The Vault Keeper uses dated intake notes to maintain private Markdown records linked to projects. If there's any doubt about who someone is, it has to ask me before combining records.

### The tradeoffs

I control the plain text and can follow a link straight to the work. I don't get built-in email sequences or sales dashboards. I have to limit access and check periodically for details that are out of date.

Here's how I put the four methods together in the [vault layout](../02-vault-architecture/01-vault-framework.md).
