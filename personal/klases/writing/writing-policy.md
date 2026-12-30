# Engineering writing policy

Use this policy for technical replies, documentation, reports, and reusable agent instructions. Identify the reader, what they need to decide or do, and the sources that own the terminology and behavior.

## Put information where the reader needs it

- **Terminal replies.** Lead with the result, decision, or blocker. Put evidence and qualifications beside the claims they support. End with any question, approval, or action you need from the reader.
- **Procedures.** State the outcome and put prerequisites before the steps they govern. Number steps in execution order. Show the exact command or control and describe the expected result when it helps the reader verify the step.
- **Reports and decision records.** Open with the finding or decision and its consequence. Use headings the reader can search for. Distinguish evidence, uncertainty, and pending decisions.
- **Tests and specifications.** Name the scenario and observable outcome. Keep obligation words, conditions, exceptions, and the syntax required by the specification format. In a handoff, say what was verified and what remains open.

Use the format-specific skill for layout, accessibility, and rendering checks. Use semantic headings, descriptive links, and text equivalents for visuals that carry meaning. Check that the outcome and next step remain understandable without color cues.

## Use established words consistently

1. **Project terms and technical meanings.** Follow the existing project context, contract, specification, or tool documentation. Preserve distinctions that affect behavior. Match the exact UI label, command, path, option, or identifier that the reader needs to recognize or copy.
2. **General developer wording.** Consult the [developer word list](developer-word-list.md) when choosing between competing terms. Apply the qualifier in the context shown. Once a term is established, use it consistently in headings, steps, examples, and handoffs.
3. **Language.** Write in the reader's language. In Swedish prose, keep established English terms when readers need them to identify a concept in the project or tool.

Use an ordinary word when it carries the same meaning. Keep a technical term when it names a distinct mechanism, is familiar to the audience, or is useful for lookup. Explain an unfamiliar term once or link to its owning definition. Expand unfamiliar abbreviations on first use and give the short form if readers will see it again.

The jargon guidance above is adapted from [Google's developer documentation style guide](https://developers.google.com/style/jargon) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The wording and examples were adapted for this policy.

## Verify the words and the meaning

Run the project's configured prose check on edited text when the workflow provides one. Review vocabulary findings in context. Keep exact literals and quotations, and check that changes to specifications preserve actors, conditions, obligations, and observable outcomes. Verify format and interaction in the intended renderer when they matter.
