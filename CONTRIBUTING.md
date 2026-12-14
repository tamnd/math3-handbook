# Contributing to Math 3.0

Thank you for helping. The repository is public, and the smallest contribution counts: an issue that points out a wrong sign or an unclear sentence helps every later reader. This file gives the rules in short. The full rules are in `docs/writing.md` (the writing standard), `docs/content-format.md` (the source format), `docs/quality.md` (the checks and the review), `docs/languages.md` (translations) and `docs/lean.md` (the ties to Lean). The plan behind them is in `docs/plan/`.

## The writing rules in short

### The voice

- Write plain English in the style of ASD-STE100: short sentences (at most 25 words in a procedure, at most 30 in a description), one idea in each sentence, one meaning for each word, and the active voice.
- The reader is "you" and the author is "we". Never write "the reader" in the text.
- Use the present tense for mathematics: "the kernel is a subspace".
- No hype and no false ease: no "beautiful", "elegant", "clearly", "obviously", "trivially", "simply". If a step is short, show it. If it is long, say so and do it.
- No em dash and no en dash. A range uses "to": "pages 3 to 7". A pause uses a comma, a colon, a full stop or brackets.
- One paragraph is one line in the source. No line break inside a paragraph and no page breaks.
- No words from the banned list in `style/banned.yaml`. `mhb check` fails on them.
- No idioms and no word play, so that the text translates well.

### The chapter

Each chapter has the same parts, in this order: an opening figure, the goals, the prerequisites, the sections, the notes, the summary, the table of symbols, the exercises and the works cited. The chapter closes with "Talk about it": prompts to discuss with a partner or a group, one to explain the main idea in your own words, and a small project to share. A section builds one idea: a motivating example, the definition with the term in bold, more examples and one non-example, the statements with proofs, the method with a worked example, the Lean box, the pitfalls, and two to four check-yourself questions.

### Statements and proofs

- Each statement has a kind (definition, theorem, proposition, lemma, corollary, example, remark, exercise) and a label that is unique in the book, as `thm:rank-nullity`. A label never changes after a release.
- All hypotheses are in the statement.
- A proof longer than half a page starts with its plan in one sentence. Each step that is not a direct computation names its reason.
- A figure can guide a proof but never replaces it.

### Exercises

Each chapter has at least 15 exercises on the ladder ★ to ★★★★, with at least 3 at each of the first three levels. ★ and ★★ exercises have full solutions, ★★★ exercises have hints, and ★★★★ exercises have a source. No answer in the text of an exercise.

### Concepts and notation

Each concept has one home: the section that defines it, with the term in bold. Other places recall it with a concept reference, as `[[basis]]`. Each symbol has one meaning in the whole book, from `notation/registry.yaml`.

### Figures

Each figure is a small program in `figs/<code>/`. Its caption says what to see, it is referenced in the text before it appears, and it reads in grey.

## The workflow of a pull request

1. Open an issue first for a new chapter that needs discussion, or for a doubt about the mathematics. A doubt (a sign, a hypothesis, a definition that differs between sources) gets an issue with the label `doubt` on the day you find it.
2. Make a branch from `main`, named `<kind>/<code>-<slug>`, as `chapter/A1-systems` or `fix/A1-rank-sign`.
3. Write one chapter for each pull request. When a chapter has formal statements, its Lean part goes into a pull request of tamnd/math3-lean with the same chapter in its title. The Lean pull request merges first, and the handbook pull request moves the pin in `EDITION`.
4. Run the checks (below) and fill in the pull request template: the changes, the checks with the host and the commit, the measures and the doubts.
5. Give the pull request a title without a prefix of type, as "A1 Chapter 2: Systems of linear equations", the labels that fit (`kind/...`, `vol/...`, `shelf/...`) and the milestone of the volume.
6. A second reader reviews the chapter against the checklist of `docs/quality.md`.
7. The pull request is merged with a squash merge, and the branch is deleted.

A pull request that changes a released label, a concept home or a volume code says "Breaking:" in its body and adds a line to `CHANGELOG.md`.

## The checks

Install `mhb` from tamnd/math3-agent at the release that `EDITION` names (see `README.md`), then run in the root of the repository:

```sh
mhb check
mhb build --all --draft
```

`mhb check` must report 0 faults. `scripts/ci.sh` does all of it in one go: it installs `mhb` at the tag in `EDITION` with `uv`, checks that `roadmap.yaml` is current and that no em or en dash slipped in, and runs `mhb check`; add `--build` for the draft build. To test against a local checkout of math3-agent, run `MHB_SRC=../math3-agent scripts/ci.sh`. CI runs the same script, and a pull request without the result of the checks is not merged.

You do not need Lean to check the handbook: `mhb check` reads the copy of the Lean export in `lean/book.json`.

## Licenses of contributions

By opening a pull request, you agree that your text is published under CC BY-NC-SA 4.0 (`LICENSE`), and your figure programs and code examples under the MIT license (`LICENSE-CODE`).
