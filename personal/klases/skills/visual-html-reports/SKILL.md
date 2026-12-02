---
name: visual-html-reports
description: Build standalone, self-contained HTML report pages around explanatory drawings, linked navigation and traceable sources, then check them in a browser. Use when asked for an HTML report, or for a research write-up, technical explanation, comparison or handover delivered as a web page. For a maintained Markdown or Obsidian note, use visual-markdown-writing.
license: MIT
metadata:
  author: Claes Eklund, with Bob
---

# Visual HTML reports

Write and compose standalone HTML reports around explanatory drawings, selective navigation and
precise supporting text. HTML is a legitimate primary report format, not necessarily a Markdown
conversion. When it is an export of a maintained source, identify that source and avoid a second
independently edited authority.

## When to use

Use for reader-facing research reports, technical explanations, comparisons and handovers delivered
as HTML pages. For a maintained Markdown or Obsidian note, use `visual-markdown-writing` instead.
This skill is independently usable and does not require the Markdown skill. It is not a mandate to
convert notes into web pages or to build an application, framework or service.

## Procedure

1. Read [the shared principles](references/principles.md), complete source material, citation records
   and applicable project instructions. Establish the reader's task, conclusion, authority and permitted
   changes before choosing layout. Distinguish reporting, recommendation, hypothetical example and
   observed result. Preserve the original and evidence when a major presentation revision is authorized.

   **Ready:** the report's purpose and factual boundaries are explicit.

2. Organize a short answer, an actual explanatory overview and a short linked contents list when useful.
   Place the useful explanation before detailed evidence. Compose each major section around one concept,
   with a recognizable drawing and short local walkthrough. Keep consequential qualifications beside
   their claims, even when detailed methods live in an appendix.

   **Ready:** a skimmer can find both a relevant conclusion and the limit that changes its use.

3. Choose layout to serve the explanation. Drawing/text columns can work at sufficient width; stack
   them on smaller screens. Make figure labels readable at the actual column width rather than merely
   scaling a desktop canvas until it fits. Permit horizontal scrolling for genuinely wide diagrams with
   a visible cue and an equivalent textual explanation; avoid accidental whole-page overflow.

   Reuse a running example and stable visual anatomy. Label arrow meanings and scope separately from
   colors. Use before/after or failure views where they explain change. Avoid decorative images,
   arbitrary metrics, equal-weight feature tiles and motion that competes with reading.

   **Ready:** composition explains the subject instead of imposing a generic web-page template.

4. Build a complete local artifact with semantic headings and navigation, descriptive figures and
   captions, keyboard-visible focus, readable contrast and a viewport declaration. Provide text
   alternatives for meaningful diagrams. Standard `details`/`summary` can hold supporting evidence;
   essential qualifications remain visible. Preserve searchable prose and ordinary contents links
   alongside visual navigation. Keep typography and zoom adaptable rather than claiming a special font
   or fixed color as a universal solution.

   Prefer self-contained CSS and inline SVG for portable delivery, with no remote fonts, frameworks,
   trackers or scripts unless the requested behavior needs them. A report normally needs no JavaScript.
   For multi-file delivery, package the companion assets and verify relative paths. If print is an
   intended surface, check that evidence and diagrams remain available there rather than assuming it.

   **Ready:** the actual report travels as a usable artifact without undeclared rendering dependencies.

5. Preserve source identities and link URLs from retrieved records. Give citations real source anchors;
   check unique IDs and every internal fragment target. Retain the full necessary evidence and access
   limitations. If converting supporting Markdown, enable and check tables rather than accidentally
   flattening an evidence table. Distinguish experimental findings, accessibility guidance, inference
   and personal preference; hypothetical drawings must not look like measured results.

   **Ready:** readers can trace claims, and supporting detail remains reachable.

6. Render and inspect the actual final report where tools are available. Check representative desktop
   and narrow widths, label fit, overflow, contrast, keyboard navigation, anchor links and disclosure
   controls. After a generator change, regenerate before inspecting. Native SVG renders check figures,
   not the surrounding HTML layout or interactions. Static HTML/link checks are useful but do not
   establish browser behavior. Report unavailable checks; do not install browser dependencies merely
   to hide a verification limitation without approval.

   Compare the whole report with its source for lost meaning, conditions and counterevidence. Inspect
   the headings, drawings, captions and paragraph openings as a separate skim path. Request a stable,
   bounded independent review when useful, not an endless polishing cycle.

   **Ready:** artifact integrity, fidelity, figure inspection and browser evidence are separately stated.

7. Deliver the actual HTML file through the available interface with a concise account of what was
   checked. A filename without an accessible artifact does not fulfill a request to see a report.
   Keep source authority clear. Do not publish private examples or rewrite other reports as a side effect.

   **Done:** the report is available to the reader and verification claims match observations.

## Pitfalls

- A research brief about visual explanation must demonstrate its own recommended presentation.
- Placing a diagram near prose does not establish a meaningful correspondence.
- Folded evidence must not hide a material exception or a decisive access limitation.
- A screenshot of a native SVG is not a screenshot of the report in a browser.
- A nice layout, faster reading or a preferred format does not establish better understanding.
- Keep the shared principles as a distribution copy, not a separately evolving method.

## Verification

Check actual file delivery, self-contained assets or a complete package, semantic headings, local
figure walkthroughs, visible qualifications, source links, unique IDs and valid fragments. Inspect
final figures and the surrounding browser layout separately, including narrow-width behavior and
any interactions. Record which surfaces remain unverified. No specific host, other skill package,
web framework, service or repository checker is required at report-writing time.
