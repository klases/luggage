---
name: visual-markdown-writing
description: "Structure Markdown and Obsidian notes for selective, visual reading: a short answer up front, informative headings, focused drawings each with a short walkthrough, and qualifications kept beside their claims. Use when writing or revising a substantial note, technical guide, research brief or handover, or when asked to make a document easier to skim, navigate or understand. For standalone HTML reports, use visual-html-reports."
license: MIT
metadata:
  author: Claes Eklund, with Bob
---

# Visual Markdown writing

Write Markdown documents whose headings and drawings help readers find, understand and recover
precise information. Keep Markdown maintainable; do not turn a request about information structure
into an HTML-conversion or plugin project.

## When to use

Use for substantial Markdown notes, technical guides, strategies, research briefs and handovers,
including Obsidian notes and revisions requested for clearer navigation. Scale the method for short
notes. For a standalone HTML report, use the separate `visual-html-reports` skill instead of applying
Markdown layout limitations to a different medium. Neither skill must be installed for this one to work.

## Procedure

1. Read [the shared principles](references/principles.md) before planning or revising the document.
   Read the complete current source, applicable project instructions, canonical subject guidance and
   any required template. Distinguish a review from authorized editing. Identify the reader's question,
   the main conclusion and the technical meaning that must survive.

   **Ready:** document, audience, authority and permitted changes are clear.

2. Design a short answer, useful visual overview and searchable navigation. Give sections meaningful
   headings and complete comparable definitions before adding deep implementation guidance. Keep one
   note unless its audience or retrieval needs justify splitting it. Preserve conceptual ownership:
   link established guidance at first use and explain only its consequences here.

   **Ready:** headings and overview expose the argument without requiring a linear reading.

3. Use a simple vertical flow: a focused drawing immediately above its short walkthrough, followed by
   an example and the qualification that changes its meaning. Reuse component names, positions and
   visual roles across related figures. Do not require six subheadings or a picture for every section.
   Keep searchable text equivalent to the important meaning of the drawing.

   **Ready:** each figure has a teaching job and the nearby prose explains its relationships.

4. Follow local asset conventions. For an image-heavy note, a document-specific
   `images/<lowercase note name>/` subfolder is a useful default where permitted; a single image can
   remain beside the note. Embed images inline using relative Markdown paths and URL-encode spaces.
   Preserve filenames unless renaming is needed. Do not move existing assets without approval;
   inventory inbound references, preserve bytes and repair links when relocation is authorized.

   **Ready:** assets have an identifiable owner and resolve from the note's actual folder.

5. Choose navigation for the target reader. Portable Markdown can use ordinary heading links;
   heading-fragment rules vary by renderer, so test the chosen renderer. In Obsidian, native
   `[[#Heading text|Label]]` links are an option. Escape the alias pipe inside table cells:
   `[[#Heading text\|Label]]`. Keep code fences outside link-rewrite logic. Do not rely on navigation
   inside an embedded SVG to behave like inline SVG links in an HTML page.

   Keep critical exceptions visible. Ordinary appendix headings are portable; Obsidian's foldable
   `> [!info]- Supporting evidence` callouts are optional target-specific enhancements. They should
   contain supporting detail, not the exception that makes the main advice correct. No plugin or
   custom CSS is required for the default vertical flow.

   **Ready:** headings and ordinary text provide a route independent of the images.

6. Read the full candidate, then its skim path. Compare against the baseline for policy, conditions,
   modal strength, unresolved decisions, metadata, links and executable blocks. Account for moved and
   rewritten blocks; check heading targets and table columns after inserting links. Render affected
   figures at realistic column width and inspect final output. Keep a substantial candidate stable
   during an independent review when one is warranted. Recheck concurrent edits before application.

   **Ready:** readability and preservation have distinct evidence; actual Obsidian or other renderer
   verification is either observed or explicitly unverified.

7. Apply only authorized changes using the host's normal file-edit tools. Keep appropriate recovery
   outside a synced document tree. Deliver the actual Markdown and companion images as a usable set,
   report meaningful changes and limits.

   **Done:** the artifact exists, links resolve and the completion claim matches inspected evidence.

## Pitfalls

- A text sentence containing arrows is not an explanatory drawing.
- A large overview cannot replace local anchors, but extra pictures are not inherently helpful.
- Uniform headings, excessive bold and fragmented bullet lists can hide the reasoning.
- New terminology must not quietly change an architectural role or test boundary.
- A clearer caption must not lose a condition, quantifier or important exception.
- The common principles are an installed distribution copy, not a second independently edited method.

## Verification

Check the opening, overview, linked navigation, focused local explanation, visible qualifications,
source ownership, fidelity, image links, heading targets, table shape and realistic figure renders.
Inspect the actual target application where available; source checks are not a click test or reader
acceptance. The skill includes its own shared reference and requires no Hermes-specific tools,
other skill package, external service or repository checker at writing time.
