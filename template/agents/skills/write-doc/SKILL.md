---
name: write-doc
description: Creates or updates a documentation page using the right Diataxis type and a one-sentence summary. Use whenever adding, changing, moving or deleting a doc.
---
# Write a doc

Verify claims against the material or process being documented and resolve disagreements before writing.

1. **Name the reader and what they must get done.** Which facts, if absent, would harm or stop them? Examples: dose and who must not take it, version, point of no return. One is missing? Ask, never guess; until then the page says openly that it is not known. Medicine, law or safety: a qualified person checks the page.

   Usually one type fits: **tutorial** (a beginner learns by doing), **how-to** (one task), **reference** (facts to look up) or **explanation** (why). A form or leaflet may need another shape. Readers with different needs get separate, linked pages.
2. Check the docs index if present. Otherwise search the existing material for the same reader need. Update an existing page rather than adding a near-duplicate.
3. Use the project's page creator if available (optional integration: docs-tooling). Otherwise create a plain Markdown page in the project's docs location or the working directory. Give it a title and a one-sentence summary a stranger can judge it by.
4. Write it from the reader's problem to the outcome: one job per page, warnings before the step, split when it passes about 4,000 words. Link related material and sources. For people outside the project, a suggestion: let a fresh small model read it and say what it does not understand.
5. Follow the project's source and verification-date conventions. If none exist, list sources and date checked when they help the reader verify it.
6. Delete or mark deprecated anything the change makes wrong. A stale page is worse than none. No Git holds the old page? Mark it, and ask before you delete.
7. If docs tooling is available, regenerate any generated index and run the project check. Otherwise update a hand-maintained index if present and check the page by reading it and following its links. Name unavailable docs tooling when reporting which checks you ran.

## Verify

- The reader gets it done from this page alone, and any index lists it with its summary.
- Every step works and every path and link resolves.
- No page the change made wrong is still active.
- The project check or manual review passes.

## Stop and ask

- A fact is missing or unverified, or the sources disagree and you cannot tell which is right.
- You would delete something that is not yours to delete, or the page would contain a secret or a personal path.
