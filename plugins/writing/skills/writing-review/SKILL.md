---
name: writing-review
description: Review, proofread, or revise an existing outline or piece of prose. Use for critique, evidence placement, missing premises, contradictions, logical leaps, repetition, voice and style consistency, removing AI slop, or fixing translationese (글 검토, 근거 누락, 논리 비약, 문체 일관성, 퇴고, 교정, 문장 다듬기, AI 티 제거, 번역투 교정). Covers messages, reports, proposals, documentation, essays, and other writing.
license: CC-BY-NC-SA-4.0
---

# Writing Review

Work out what this author wants this reader to understand, decide, do, or
feel. Judge the writing against that purpose. Preserve the author's voice,
deliberate pacing, and room for the reader to draw an inference.

## Match the requested task

- **Review only** (검토, 피드백). Give findings and repair options. Leave
  the text and files untouched, even when the fixes seem obvious.
- **Revise** (퇴고, 고쳐 줘). Apply the checks internally and return the
  revised text directly. Keep the requested format and length. Edit a file
  in place only when asked. For spelling only, correct spelling and stop.
  A translation alone does not call for editorial changes.
- **Review and revise.** Present findings first, then the revision. Honor
  any selection of finding IDs and leave deferred or rejected edits alone.
- **Recheck.** Revisit the named findings, their supporting passages and
  affected neighbors. Keep the IDs and report what is resolved, still open,
  or newly broken by the change. Avoid reopening unrelated choices.

Use the requested language for feedback, otherwise follow the user's language.
Keep revisions in the source language unless directed otherwise.

## Check consistency and coverage

For a consistency check or a long review, use the bundled Python helper
when available. From the skill directory, run the following with only the
requested UTF-8 text or Markdown files, in reading order.

```bash
python3 scripts/check_consistency.py draft.md
```

Read [the checker guide](references/consistency.md) for pasted text,
multi-file review, terminology, and marking ranges as read. Use standard
input for private pasted prose. If execution is unavailable, review manually
and state any coverage limits.

Inspect both sides of each candidate in context. Check the original units,
speaker, period, quotation boundaries, and purpose. Discard false alarms.
A scan never establishes that a passage is wrong or that review is complete.
Check for unstated premises, unmarked source claims, and changes of meaning
even when the script returns no candidates. Only include verified issues in
the requested response. Never apply edits directly from scanner output.

## Read in the reader's order

1. Identify the scope, audience, format, intended effect, and any supplied
   outline, strategy, style guide, or voice sample. Read all units in scope,
   including those with no findings. For an excerpt, limit claims to it.
   For an outline, assess planned evidence, order, and wording. Defer
   judgments about unwritten sentences.
2. Separate author intent, background notes, and external sources from the
   words and exhibits available to the reader. A private note can explain
   an omission or support an authorized edit. It cannot establish that the
   reader saw the premise. Do not disclose private notes in the piece.
3. Apply the reader progression from `writing-strategy`. At each transition,
   ask what the intended reader already knows, which question or example
   they can recognize, what evidence they have seen, what they can now
   infer, and which next question the text assumes. Try reading without
   the notes. Find the first step where the reader would have to guess.
4. Check the rest of the piece for an answer, qualification, or counterexample
   before reporting a gap. A summary can lead with a conclusion if readers
   can find its basis when needed. A condition that changes an action must
   arrive before the reader takes it. Respect intentional reveals.

## Diagnose the cause before polishing

- **Missing or misplaced evidence.** Locate the claim and the closest
  support. Distinguish absent support, a premise left in notes, and evidence
  too far from its use. Identify the exact missing definition, comparison,
  source, or observation. Move available evidence or narrow the claim.
  Missing evidence alone cannot establish that a claim is false.
- **Logical leaps.** State what the evidence supports and what extra step
  the conclusion requires. Look for a shift from sequence to cause, a sample
  to a population, one metric to another, or intention to measured effect.
  Preserve attribution, uncertainty, and ordinary shared knowledge.
- **Contradiction and drift.** Pair the passages. Compare speaker, referent,
  date, units, population, conditions, and exceptions. Distinguish an update
  or two different groups from incompatible statements. When the source
  cannot settle a conflict, flag the decision and avoid guessing a winner.
- **Repetition.** Try removing the later occurrence. Does the reader lose
  evidence, a useful reminder at the point of action, emphasis, or rhythm?
  Merge redundant explanations. Keep precise repeated terms, purposeful
  refrains, and summaries that serve a separate reading path.
- **Style and consistency.** Compare the passage with the surrounding voice
  and supplied samples. Check perspective, register, tense, terminology,
  references, and rhythm. Identify where a shift obscures the speaker,
  changes certainty, or makes readers reread. Distinguish a preference from
  an error. Avoid smoothing away characteristic turns of phrase.

Use [worked reviews](references/review-examples.md) for ambiguous cases.
For style review and revision, read [the shared prose guidelines](references/prose-guidelines.md).
For line editing or AI filler, use [the editing guide](references/humanize-ai-writing.md).
For Korean line edits, also read [the Korean examples](references/korean-prose.md).
Treat stock framing, vague authority, formulaic transitions, and translationese
as clues. Never infer authorship from style.

## Report findings readers can verify

For a full review, give an **overall assessment** (총평), **structure and
reasoning** (구성·논리 검토), then **language and style** (문장·표현 검토).
For a narrow question, answer it directly. Put the issue that most affects
understanding or action first. Defer sentence edits that depend on it.

- Anchor each finding with a stable ID, section or paragraph, and the shortest
  useful quote. Give both anchors for a conflict or repetition. Explain what
  appears on the page, the likely reader effect, and the smallest repair.
  Mark uncertainty where it affects the advice.
- Ground strengths in specific passages too. Group repeated instances under
  one finding. Require independent locations for a pattern. Drop findings
  disproved by context. A clean review can say so without a quota of edits.
- For a long document, summarize coverage, including material skipped or
  unavailable. Claim a complete review only after checking every unit.

## Revise within scope

Keep effective passages. Repair dependencies first, then read the changed
paragraphs aloud for cadence and register. Replace interchangeable openings,
empty praise, and ritual conclusions with supported detail or cut them.
Never invent evidence, a personal experience, an authority, or a commitment.
If a material uncertainty prevents a faithful edit, identify it briefly.

Compare the result with the source for omissions, names, dates, units,
quotations, negation, attribution, exceptions, and confidence. Keep links
beside their claims. Recheck each applied change in context once for a new
gap, contradiction, broken reference, or loss of voice. Omit the internal
checklist from the response.
