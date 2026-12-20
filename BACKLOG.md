# Backlog

Open topics for the wordform pre-tokenizer preview, in priority order.

## 1. Clean conversion of malformed model output

Goal: `restore` should produce clean text even when the model emits malformed
marker sequences, without stray blanks.

Currently a dangling `[NOBLANK]` (no blank + word after it, e.g. before
punctuation or at the end of the text) is removed but leaves the preceding
blank behind: `[CAP][NOBLANK] wie alt bist Du? [NOBLANK].` restores to
`Wie alt bist Du? .` (space before the period), and a trailing `[NOBLANK]`
leaves a trailing space.

Approach: in the dangling branch of `RESTORE_PATTERN`, also swallow one
preceding blank. Careful: the dangling alternative must not win over the
marker-run alternative — an earlier attempt with an optional leading blank
(` ?`) matched at the space position in `[NOBLANK][V1SG] heißen` and produced
`Du?heiße`. Use a negative lookahead (or reorder) so permuted markers still
match first. Add the affected model outputs as tests in
`RestoreModelOutputTests`.

## 2. Verb rule for `ist` / `sein` (idea)

In the demo corpus, pairs 2-3 only get the question pre-tokenized because the
answers (`Mein Name ist GPT.`, `Dein Name ist Peter.`) contain `ist`, which
has no rule. A `[V3SG]`-style rule for `ist` (analogous to `[V1SG]`/`[V2SG]`
for `heißen`) would cover them.

## 3. Sentence-boundary rule (idea)

`[CAP]` only fires at the start of a line. A capitalized `Wie`/`Was` after a
sentence boundary mid-line (`. `, `? `) is not marked yet — a deliberately
narrow scope for now, could become a context rule later.
