# Quality

This file decides how Math 3.0 knows that a chapter and a volume are good: the machine checks, the human reading, the definition of done, and the measures. A check that a program can do is done by `mhb check` or by Lean; the reading checks what a program cannot. Codes such as D9 name the decisions in [plan/00_README.md](plan/00_README.md); E1 to E7 are in [plan/17_execution.md](plan/17_execution.md).

## 1. The machine checks

`mhb check` runs all of these. Each has a code, so that a fault can be named in an issue and a check can be allowed for one place with a comment in the source (`<!-- mhb:allow S004 reason -->`), which the check counts and the release notes list.

### Structure (S)

| Code | Check | Level |
| --- | --- | --- |
| S001 | Each volume, chapter and section file exists as `volume.yaml` and `chapter.yaml` list it, and nothing else is in content/ | fault |
| S002 | The chapter anatomy of [writing.md](writing.md), section 3: all parts, in order | fault |
| S003 | Front matter and YAML files match their schemas | fault |
| S004 | Only the Markdown forms of [content-format.md](content-format.md); no raw HTML or LaTeX | fault |
| S005 | One paragraph is one line; no tabs, no trailing spaces, final newline | fault |
| S006 | Math uses only the commands of the MathML table | fault |

### Labels and references (R)

| Code | Check | Level |
| --- | --- | --- |
| R001 | Each label is unique in the book and has the prefix of its kind | fault |
| R002 | Each `@label` exists | fault |
| R003 | A released label is not removed (the list of released labels is in `.mhb/labels-released.txt`) | fault |
| R004 | Each figure and table is referenced in the text before it appears | warning |
| R005 | Each citation key exists in `refs/`; each record is cited | fault, warning |
| R006 | The report of `mhb refs check` is fresh and clean for each cited record | fault |

### Concepts and notation (C)

| Code | Check | Level |
| --- | --- | --- |
| C001 | Each bold term is the term of a concept whose home is that section | fault |
| C002 | Each concept of the registry with a home in a released or current volume has its bold term at its home | fault |
| C003 | No concept used with `[[...]]` before its home in the reading order, unless marked forward | fault |
| C004 | The prerequisites of a chapter in the text match the concept graph | fault |
| C005 | The concept graph has no cycle, and each prerequisite concept exists | fault |
| C006 | A volume uses only concepts from itself and its prerequisite volumes (forward references excepted) | fault |
| C007 | Each symbol in the symbol table of a chapter is in the notation registry; each new symbol of the chapter is in its table | fault |
| C008 | A symbol is not used with two meanings in one scope (from the registry) | fault |
| C009 | Open promises: forward references to concepts without a home | listed |

### Lean (L)

| Code | Check | Level |
| --- | --- | --- |
| L001 | Each formal statement has a tie in `book.json` or a reason `lean="none: ..."` | warning when there is neither; fault for an empty reason, or a tie and a reason |
| L002 | Each tie points to a label that exists, of a matching kind | warning when the label does not exist; fault for the wrong kind or volume |
| L003 | At the school and undergraduate levels, each tied declaration has a complete proof and only the three standard axioms | fault |
| L004 | At the graduate and research levels, a statement-only tie (`def ... : Prop`) | warning |
| L005 | `lean/book.json` comes from the commit pinned in `EDITION`, with the same Lean and Mathlib versions | fault |
| L006 | The Lean boxes and the appendix "How to read Lean" match `book.json` and math3-lean | fault |

### Exercises (E)

| Code | Check | Level |
| --- | --- | --- |
| E001 | Each chapter has at least 15 exercises, at least 3 at each of the levels 1 to 3 | fault |
| E002 | Each level 1 and 2 exercise has a solution; each level 3 has a solution or a hint; each level 4 has a source | fault |
| E003 | No answer inside the text of an exercise | fault |
| E004 | Each Lean exercise has its statement in the library `Exercises` and its solution in `Solutions` of math3-lean | fault |

### Figures (F)

| Code | Check | Level |
| --- | --- | --- |
| F001 | Each `fig=` names a registered figure program | fault |
| F002 | Each figure program is used in the text | warning |
| F003 | The figure cache has the output for the current hash of each figure | fault in a release |
| F004 | Figures for each 1000 words of the chapter, against the target of the volume plan | warning |
| F005 | Text in a figure uses only symbols of the notation registry | warning |

### Style (W)

| Code | Check | Level |
| --- | --- | --- |
| W001 | No em dash, no en dash, no ellipsis character | fault |
| W002 | No word of the banned list | fault |
| W003 | Sentences longer than 35 words | warning |
| W004 | The passive voice above 25 percent of the sentences of a section | warning |
| W005 | Words in a list of informal words ("a lot", "kind of", "stuff") | warning |
| W006 | Spelling against a word list of US English plus the words of the registries | warning |

### Budgets (B)

| Code | Check | Level |
| --- | --- | --- |
| B001 | Pages of a chapter against its budget: warning at 10 percent over, fault at 25 percent over | warning, fault |
| B002 | Pages of a volume against its budget, the same rule | warning, fault |

Pages are counted from the last PDF build when there is one, and estimated from words, displays and figures otherwise (the estimate is calibrated on each build).

### Lean side

math3-lean has its own checks ([lean.md](lean.md)): the build, no `sorry`, the axiom list, the import rules between volumes, the linters of Mathlib, and `bookexport`. Its CI runs them on each pull request.

## 2. The second reading

Each chapter gets a second reading before its pull request merges, by a reader (human or agent) who did not write it. The reader works from the PDF of the chapter and this checklist, and writes the result in the pull request as a comment.

**Mathematics**

1. Each definition is precise, with all hypotheses, and agrees with its Lean statement.
2. Each proof is complete at the level of the volume; each step names its reason.
3. Each example is right: the reader redoes at least three computations by hand or by program.
4. The non-examples and the pitfalls are real errors that learners make.
5. Each statement with a common name has the name the literature uses.

**Teaching**

6. Each section starts with an example or a picture before its definition.
7. The order works: nothing is used before it is explained, and nothing is explained long before it is used.
8. The goals at the start are met by the sections; the summary matches the sections.
9. The exercises cover each section, and the ladder rises in small steps.
10. The figures help: each one shows what its caption says, and reads in grey.

**Self-study**

11. A self-learner can follow the chapter from the page: every step is in the text, and each hard part is marked, with advice for a first reading. The chapter ends with "Talk about it" prompts for discussion and sharing ([writing.md](writing.md), section 12).
12. The chapter opens with a question that the reader wants answered, and answers it.
13. The check-yourself questions and the worked examples come at the points where a learner tests their understanding, with answers in the book.
14. The chapter recalls the earlier ideas that it uses, with references to their homes.
15. The page is inviting: room to breathe, the boxes of each kind look alike, and the figures carry ideas, not decoration.
16. The chapter meets the design of its level in [plan/roadmap/levels.md](plan/roadmap/levels.md) (voice, check-yourself questions, exercises, notes for adults at the school levels).

**Voice**

17. Plain English: the reader can read each paragraph once and understand it.
18. One word for each idea; no synonyms used for variety.
19. No hype, no false ease, no filler (beyond what the check finds).

**Fit**

20. The chapter fits the volume plan; any change of the plan is in the pull request.
21. References to other volumes are right, and promises are recorded.

Each finding is a line with the place and a proposal. Findings on the mathematics are fixed before the merge or become `doubt` issues that block the minor release.

## 3. The reading of a volume

When all chapters of a volume are merged, one more reading covers the volume as a whole: the introduction, the flow between chapters, the notation table, the index (no entries that only point to one use in a list), the glossary, the formal statements appendix, and the length of each chapter. Its findings go into one pull request "A1: reading of the volume".

For v1.0.0, a second reader who did not write the volume reads each of the seven first year volumes from end to end and does all ★ and a sample of the ★★ exercises.

## 4. Definition of done

**A chapter is done when:**

- `mhb check` on its branch reports no faults;
- its Lean pull request is merged and the pin points to it;
- its second reading is done and the findings are fixed or filed;
- its measures are in the pull request body and within budget;
- its line on the tracking issue is ticked with a comment.

**A volume is done when:**

- all its chapters are done;
- the apparatus is complete: introduction, summaries with symbol tables, solutions and hints, notation appendix, index, glossary, formal statements appendix, "How to read Lean", bibliography;
- the reading of the volume is merged;
- no open `doubt` issue on the volume;
- the PDF and EPUB build from a clean clone on a server;
- the release notes list its measures.

## 5. Measures

`mhb stats` prints these for each chapter, each volume and the book, and each release note includes the table for each volume.

| Measure | How it is counted | Target |
| --- | --- | --- |
| Pages | from the PDF | within budget |
| Words | text without math and code | none |
| Figures | number, and figures for each 1000 words | at least 1 for each 1000 words (volume plan can change it) |
| Exercises | by level | at least 15 for each chapter |
| Solutions and hints | share of exercises at levels 1 to 3 covered | 100 percent |
| Formal statements | number in the book | none |
| Lean coverage | tied statements with complete proofs, as a share of formal statements | 100 percent at the school and undergraduate levels |
| Reasons without Lean | number, with the list | as small as Mathlib allows |
| Concepts | homes in the volume, and forward references | none |
| Open promises | concepts referenced without a home | listed in each release |
| Open doubts | `doubt` issues on the volume | 0 at a minor release |
| Allowed faults | `mhb:allow` comments | listed, as few as possible |
| References | works cited, share of open works | at least 3 for each chapter |

## 6. Feedback after a release

- Each release note says how to report an error: an issue with the label `kind/fix` (the form "Fix an error"), with the volume, the page and the version.
- An erratum on the mathematics gets a fix in the next patch release and a line in the errata list of the volume (`content/<volume>/99-back/errata.md`), which the next minor release prints.
- The measures of past releases are kept in `docs/measures/` as CSV files, so that trends (pages, coverage, doubts) can be seen.
