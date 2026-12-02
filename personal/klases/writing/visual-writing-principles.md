# Shared visual writing principles

This is the maintained source for both visual writing skills. Their `references/principles.md`
files are byte-identical distribution copies so either skill can be installed alone. Edit this
source, update both copies in the same PR, and run the checks below. Git history identifies revisions;
there is no independently edited runtime rulebook.

## Reader and scope

For this personal space, default to selective reading and visual recognition: the reader skims,
uses drawings to locate concepts, and associates explanations with relationships in those drawings.
Preserve technical depth and searchable text. These are stated preferences, not a diagnosis,
a fixed learning style, or a claim that one presentation works for everyone.

Establish audience, purpose, authoritative sources and whether the request is review, drafting or
application. A review does not authorize edits; a document edit does not authorize changing its
underlying policy. Follow applicable project instructions. Research, configuration changes,
installations and publication have their own scope boundaries.

## Organize for selective reading

1. Open with a short answer: what the document explains and its main conclusion.
2. Give a useful visual overview when relationships warrant one, plus informative searchable
   headings and a linked contents list when length warrants it. The drawing must not be the only entrance.
3. Explain one meaningful concept per section. Complete a conceptual tour before entering one
   category's lengthy implementation preferences; link from the concept to that optional depth.
4. Keep evidence, alternatives, methodology, history and references in supporting sections.
   Keep qualifications that change a claim's meaning beside the claim itself.

A flexible local pattern is:

**informative heading → focused drawing → short walkthrough → example → consequential qualification → optional depth**

This is not six mandatory subheadings or a diagram quota. Short documents may need no drawing.
A drawing and a few paragraphs can be enough. Put the main point first in a paragraph and give it
one clear job. Use bullets for separate items, tables for comparisons and prose for reasoning.
Use emphasis sparingly. A caption explains what a picture establishes, not merely its filename.

## Make drawings carry the explanation

- Reuse recognizable components, positions, names and visual roles across related views; change the
  emphasis or boundary that explains the difference. Use one running example where it fits.
- Point to the relevant element, explain what happens and state its consequence. Labels and captions
  must connect the words to the depicted relationship; merely placing a picture nearby is insufficient.
- Match comparable labels at the same conceptual level. Introduce a job-name synonym once rather
  than making it appear to be a different architectural kind. Distinguish an interface from its real
  or doubled implementation, and explain overloaded terms at the relevant boundary.
- Name consequential enclosures. Explain scope separately from node color: a real dependency can be
  inside a declared system. Name whether arrows show runtime calls, data, imports or conceptual relations.
- Pair color with text or other visible cues. Do not rely on color alone. Omit decorative images.
- Use before/failure/after views or outcome comparisons when a static boundary map cannot explain
  the idea. Mark hypothetical examples and proposed designs as such; they are not observed results.

For example, if a port promises an atomic save, show the persisted state after an induced failure,
then explain why partial writes violate that promise. Keep “if the port promises” visible. The drawing
must not invent a universal atomicity requirement or stand in for executed failure evidence.

## Preserve meaning and verify the actual artifact

Read the whole candidate for comprehension, then compare it with its baseline for fidelity.
Preserve modal strength, quantifiers, conditions, failure guarantees, unresolved choices, metadata,
link targets and executable blocks. Link canonical subject guidance at first use instead of creating
a second policy authority. Readability work must not replace a deliberate strategy with familiar advice.

For a substantial reorganization, compare paragraph/list/table blocks as a multiset to distinguish
moves from deletions. Normalize only intended presentation changes and account for removed or
rewritten content. Compare executable fences byte-for-byte; never run operational commands merely
to check a document. Inventory linked as well as embedded figures and check concurrent edits before application.

Check the skim path: headings, drawings, captions and paragraph openings should give an accurate
outline. Can the reader locate a relevant rule and its exception without reading everything first?
For a substantial change, use a fresh reader when useful: first a neutral complete candidate reading,
then a separate comparison against the baseline. Pin reviewed content; identify and recheck later changes.
Do not require independent review for every minor edit or create endless polishing loops.

Render figures at realistic reading width and inspect labels, right edges, contrast, arrows and spacing.
Try line breaks or small padding changes before shrinking text. Regenerate after edits and inspect final
renders, not stale previews. Composite transparent previews onto the intended background when checking contrast.

Keep these evidence levels separate: source/structure checks, native figure renders, target-application
layout, interaction tests and reader acceptance. Report unavailable checks honestly. An unavailable
renderer does not establish that a diagram looks bad; a nice render does not prove better learning.
Do not install or repair tools without the applicable approval.

When delegating, provide the actual method, exact artifact, authority boundaries and observable
presentation criteria. Inspect the returned artifact itself: a prose sentence with arrows is not an
explanatory drawing, and a report recommending visual explanation should demonstrate it when that is its brief.

## Evidence anchors, not universal prescriptions

These sources support qualified design choices. Revisit original methods/results for a new consequential
claim; distinguish full-text access from an abstract. This is a bounded evidence starting point, not a
systematic review or proof of a preferred professional-document template.

- [Klusewitz and Lorch, headings and text search](https://link.springer.com/content/pdf/10.3758/BF03201256.pdf):
  informative headings helped initial searches of unfamiliar paper texts by university students.
  Locating information is not the same outcome as comprehension or recall.
- [Mayer et al., annotated illustrations](https://link.springer.com/article/10.1007/bf02300480):
  the publisher abstract reports that explanatory annotations mattered rather than proximity alone.
  Full methods were not inspected in the evidence review underlying this skill.
- [Nesbit and Adesope, concept-map meta-analysis](https://www.sfu.ca/~jcnesbit/articles/NesbitAdesope2006.pdf):
  qualified retention benefits varied across studies and activities. Hyperlinked maps did not show a
  significant advantage over other navigation devices. Studying and constructing maps are different interventions.
- [Olander et al., illustrations in adults with dyslexia](https://pmc.ncbi.nlm.nih.gov/articles/PMC5324540):
  a small art-history study found an adverse illustration effect. Do not generalize this to labeled
  engineering diagrams or conclude that pictures always help.
- [Kim et al., multimedia presentation](https://files.eric.ed.gov/fulltext/EJ1214257.pdf):
  a timed college lesson showed different retention and transfer patterns. No text-only condition
  established a general benefit of adding pictures or a need for narration.
- [W3C cognitive accessibility guidance](https://www.w3.org/TR/coga-usable) and the
  [British Dyslexia Association style guide](https://www.bdadyslexia.org.uk/advice/employers/creating-a-dyslexia-friendly-workplace/dyslexia-friendly-style-guide):
  useful recommendations, not controlled effect estimates or universal font/spacing optima.
- [Pashler et al., learning styles](https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/07/Pashler_McDaniel_Rohrer_Bjork_2009_PSPI.pdf):
  does not support prescribing instruction by a fixed visual/auditory style. Preferences can still be respected.

Much of this evidence concerns education, not expert consultation of technical reference documents.
Stable geometry and the exact local reading sequence above are inferred applications and reader preferences,
not a demonstrated universal treatment. Do not present “reduced cognitive load” as a measured mechanism
without supporting evidence. Navigation, correctness, comfort, speed and delayed recall are distinct outcomes.

## Refining the method through PRs

1. Classify feedback: a one-document correction, an explicit reusable preference, a possible recurring
   problem, or a research question. Discussion and dissatisfaction do not automatically authorize
   artifact rewrites, repository changes or public disclosure.
2. Record a minimal observation and a concrete example privately. Keep diagnoses, private documents,
   credentials and raw conversations out of the repository. Publish only approved sanitized examples.
3. Propose the smallest useful rule change. Refine existing instructions instead of accumulating
   overlapping rules. A personal preference can justify a personal default without experimental proof;
   label evidence-backed findings, guidance and hypotheses separately.
4. When more research is requested, define a focused question and permitted scope. Prefer original
   studies and first-party guidance, inspect decisive methods/results where accessible, and report
   contrary evidence, populations, tasks and access limits. Research does not automatically make a rule.
5. Try a representative passage and compare readability with fidelity. An optional matched reading trial
   can compare locating a rule/exception, explaining a new case and later recall, recording preference
   separately. Avoid burdening ordinary review with mandatory reader testing or claiming population effects.
6. Follow repository approval gates before editing, committing, pushing or opening a PR. This skill
   does not itself grant standing publication authority. Use a feature branch and an unmerged PR when
   authorized; do not push to main, merge, broaden credentials or add a scheduled job as part of learning.
7. A PR states the observation, proposed instruction change, sanitized before/after example, evidence,
   checks and remaining uncertainty. A shared-method change updates this source and both distribution
   copies together. A format-only lesson changes only the relevant format skill where appropriate.
8. Leave the reviewed installed method unchanged while a proposal is pending. After the owner merges
   and authorizes activation, update the intended installation, record the merged revision and verify
   loading. Verify discovery separately from actual use on a document. Do not silently maintain a
   second local method; do not rewrite existing documents or other profiles as a side effect.

Before a repository commit, run from its root:

```sh
python3 personal/klases/scripts/check-visual-writing.py
python3 -m unittest discover -s personal/klases/tests -p 'test_visual_writing.py' -v
bash scripts/validate.sh
```

The checker protects packaging consistency; the tests exercise that checker. Neither establishes
writing quality, empirical effectiveness, native host discovery or visual rendering. Apply the relevant
format skill's verification to actual documents. The installed skill bundles do not need this repository
checker to guide writing; it is maintainer tooling, not a runtime dependency.
