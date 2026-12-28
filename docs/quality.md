# Quality

This file decides how Math 3.0 knows that a chapter and a volume are good: the machine checks, the human reading, the definition of done, and the measures. A check that a program can do is done by `mhb check` or by Lean; the reading checks what a program cannot. Codes such as D9 name the decisions in [plan/00_README.md](plan/00_README.md); E1 to E7 are in [plan/17_execution.md](plan/17_execution.md).

## 1. The machine checks

`mhb check` runs all of these but the rules at the level `planned`, which it does not check yet. The tables come from the list of rules of mhb (`mhb/rules.py` in math3-agent): `mhb rules --write docs/quality.md` writes them, and `mhb rules --check docs/quality.md` tells whether they are current. Each rule has a code, so that a fault can be named in an issue and a check can be allowed for one place with a comment in the source (`<!-- mhb:allow S004 reason -->`), which the check counts and the release notes list.

<!-- mhb rules: begin. `mhb rules` writes this part; do not change it by hand. -->

### Structure (S)

| Code | Check | Level |
| --- | --- | --- |
| S001 | Each volume, chapter and section file exists as `series.yaml`, `volume.yaml` and `chapter.yaml` list it, and nothing else is in content/ | fault |
| S002 | Each chapter has the parts of its anatomy ([writing.md](writing.md), section 3); the opening has a figure, then the list of goals | fault |
| S003 | The front matter and the YAML files (volumes, chapters, concepts, notation, languages, `lean/book.json`) parse and match their schemas | fault |
| S004 | Only the Markdown forms of [content-format.md](content-format.md): no raw HTML or LaTeX, no footnote, no image, no page break, and each block is known and closed | fault |
| S005 | One paragraph is one line; no tab, no trailing space, and a final newline | fault |
| S006 | Each `$` opens or closes inline math as pandoc reads it, so that the page prints no dollar sign | fault |
| S007 | No curly quote in the braces of pandoc attributes, as `{.idx sub=“...”}`, which pandoc prints as text | fault |
| S008 | solutions.md has nothing outside its solution, hint and answer blocks but headings and comments, because the build drops it | fault |
| S009 | Math uses only the commands of the MathML table | planned |
| S010 | The tables of the rules in docs/quality.md are the list of mhb (`mhb rules`) | warning |
| S011 | No bare bar in the inline math of a row of a pipe table, which GitHub reads as the end of the cell: write `\lvert` and `\rvert`, or `\mid` | fault |
| S012 | Each fenced code block prints as code: a fence that ends a block has nothing after it, and no code block is inside display math or a figure | fault |
| S013 | No TeX in a row of a pipe table outside `$...$` and code (a command, `x^2`, `x^{n}`, `F_p`), which the page prints as it is | warning |
| S014 | A row of a pipe table in summary.md has no formula in words outside `$...$` and code: the name of a Greek letter or a sign `=`, `<`, `>`, `->` (names of the subject such as "gamma function" or "beta numbers" are right) | warning |
| S015 | Each letter of the text has a font in the books, or LaTeX in mhb/fonts.py that draws it | fault |
| S016 | A blank line stands before each list, heading, table and quote that follows a line of a paragraph or a display: with none, pandoc prints it as text of the paragraph | fault |
| S017 | The numbers of an ordered list run on, as 1, 2, 3 or 4, 5, 6: pandoc counts from the first number and prints 1, 2, 3, 5 as 1, 2, 3, 4 | fault |
| S018 | No line, list item, quote or definition starts with a citation and a colon, as `- [@key, Section 3.1]: text`: pandoc reads it as a link reference definition, so the item prints empty | fault |
| S019 | A `::: proof` block does not end in a hand-written end mark (`∎`, `$\square$`, `\qquad \square $$`): mhb puts one at the end of each proof block, so the page prints two | warning |

### Labels and references (R)

| Code | Check | Level |
| --- | --- | --- |
| R001 | Each label is unique in the book and has the prefix of its kind | fault |
| R002 | Each `@label` exists, and a solution, a hint or an answer names an exercise or a check | fault |
| R003 | A released label is not removed (the list of released labels is in `.mhb/labels-released.txt`) | fault |
| R004 | Each figure is referenced in the text before it appears | warning |
| R005 | Each citation key exists in `refs/` (fault); each record is cited (warning) | fault, warning |
| R006 | Each record of `refs/` parses and has the name of its file (fault), and has a title, a year, the authors, a way to find the work and only the fields of the schema (warning) | fault, warning |
| R010 | In a draft volume, an `@label` that names no label yet: an open reference | warning |
| R011 | No kind word right before a reference that prints it again, as "Theorem @thm:x" | warning |
| R012 | No other noun of a numbered thing right before a reference, as "Weyl's theorem @cor:x", which prints "Weyl's theorem Corollary 8.2": put the reference in parentheses | warning |
| R013 | No reference with a capital in its kind, as `@Thm:x`: it is no reference, and the page and the book print it as it is (code and formulas are left out) | fault |

### Concepts and notation (C)

| Code | Check | Level |
| --- | --- | --- |
| C001 | Each bold term is the term of a concept whose home is that section | fault |
| C002 | Each concept homed in a volume has its bold term at its home and is in the `concepts` of its chapter; a home that is not written yet is a warning | fault, warning |
| C003 | Each `[[...]]` names a concept of the registry by its id, so that it does not print as written; no concept is used with `[[...]]` before its home in the same volume, unless marked forward; a prerequisite volume counts as read first wherever it stands in series.yaml | fault |
| C004 | The prerequisites of a chapter in the text match the concept graph | planned |
| C005 | The concept graph has no cycle, and each prerequisite concept exists | fault |
| C006 | A volume uses only concepts from itself and its prerequisite volumes (forward references excepted), and no reference names a Link section | fault |
| C007 | Each symbol in the symbol table of a chapter is in the notation registry, and each new symbol of the chapter is in its table (fault); a symbol of the registry has a macro (warning) | fault, warning |
| C008 | A symbol is not used with two meanings in one scope (from the registry) | fault |
| C009 | Open promises: forward references to concepts with no home | listed |

### Lean (L)

| Code | Check | Level |
| --- | --- | --- |
| L001 | Each formal statement has a tie in `book.json` or a reason `lean="none: ..."`: a warning when there is neither, a fault for an empty reason or for a tie and a reason | fault, warning |
| L002 | Each tie names a label of a matching kind in its volume: a warning when the label does not exist, a fault for the wrong kind or volume | fault, warning |
| L003 | At the school and undergraduate levels, each tied declaration has a complete proof and only the three standard axioms | fault |
| L004 | At the graduate and research levels, a statement-only tie (`def ... : Prop`) | warning |
| L005 | `lean/book.json` is clean and comes from the commit pinned in `EDITION`, with the same Lean and Mathlib; a pin that is still pending is a warning | fault, warning |
| L006 | Each Lean box names a tied label (fault); a section with tied formal statements has a box, at each level but elementary (warning) | fault, warning |

### Exercises (E)

| Code | Check | Level |
| --- | --- | --- |
| E001 | Each chapter has at least 15 exercises, at least 3 at each of the levels 1 to 3 | planned |
| E002 | An exercise has at most one solution and at most one hint | fault |
| E003 | No answer inside the text of an exercise | planned |
| E004 | Each Lean exercise has its statement in the library `Exercises` and its solution in `Solutions` of math3-lean | planned |
| E005 | Each level 1 and 2 exercise has a solution; each level 3 has a solution or a hint; each level 4 has a source | planned |

### Figures (F)

| Code | Check | Level |
| --- | --- | --- |
| F001 | Each `fig=` names a figure program that exists | fault |
| F002 | Each figure program is used in the text | planned |
| F003 | The picture beside each figure program comes from the program as it is now; a picture with no record of its program is a warning | fault, warning |
| F004 | Figures for each 1000 words of the chapter, against the target of the volume plan | planned |
| F005 | Text in a figure uses only symbols of the notation registry | planned |
| F006 | Each SVG picture of a figure, in English or in a language, is at most 300 KB | warning |
| F007 | A figure program takes its colours from the palette (no hex colour, no colour of xcolor), and a figure uses the accent or the series colours, not both | warning |
| F008 | The record of each picture of a figure with a decorator, in English or in a language, has an alt text for readers who cannot see it | warning |

### Style (W)

| Code | Check | Level |
| --- | --- | --- |
| W001 | No em dash, no en dash, no ellipsis character | fault |
| W002 | No word of the banned list | fault |
| W003 | No sentence longer than 35 words | warning |
| W004 | The passive voice in at most 25 percent of the sentences of a file | warning |
| W005 | No word of the list of informal words ("a lot", "kind of", "stuff") | warning |
| W006 | No word that the banned list bans in one sense only, used in that sense | warning |
| W007 | Spelling against a word list of US English plus the words of the registries | planned |
| W008 | No subscript such as `S_4` in a box title outside `$...$` and backticks, because the PDF prints the underscore | warning |
| W009 | No `--` or `---`, which pandoc prints as a dash, in the prose of a page outside code and math, or in a text field of `volume.yaml`, `chapter.yaml`, `refs/` or `concepts/`; no em or en dash in `refs/` or `concepts/` | fault |

### Budgets (B)

| Code | Check | Level |
| --- | --- | --- |
| B001 | Pages of a chapter against its budget: a warning at 10 percent over; a fault at 25 percent over, from the pages of a build | fault, warning |
| B002 | Pages of a volume against its budget, by the same rule | fault, warning |

### Translations (I)

| Code | Check | Level |
| --- | --- | --- |
| I001 | A translated file has the structure, the references and the front matter of its English file; a difference is a warning when the file is behind English | fault, warning |
| I002 | The bold term at the home of a concept is the term or a form of the language in the registry, and a concept reference has a term in the language | warning |
| I003 | The strings of a language agree with the English strings | fault |
| I004 | No word of the banned list of the language | fault |
| I005 | The text of a translation is in Unicode NFC | fault |
| I006 | Each label of a figure of a translated volume is in the sidecar of its program, and each entry of a sidecar is a label of its figures | warning |
| I007 | Each name in the map `alt:` of a sidecar is a figure of its program, with its alt as text | fault |

### The web reader (P)

| Code | Check | Level |
| --- | --- | --- |
| P001 | The web reader makes the pages of each volume, in English and in each language of the site | fault |
| P002 | The blurb of a volume in the plan ("Why read it.") is one the site can show: paired `$`, closed braces, TeX only inside `$...$`, and no dash | fault |
| P003 | Each formula of the web reader renders with KaTeX as the site renders it; with no node, a letter that KaTeX does not know inside \text is a warning | fault, warning |

### Code listings (X)

| Code | Check | Level |
| --- | --- | --- |
| X001 | A Go listing names `file=` and `region=` of a file in `examples/`, and is a copy of that region | fault |

<!-- mhb rules: end -->

For B001 and B002, pages are counted from the last PDF build when there is one, and estimated from words, displays and figures otherwise (the estimate is calibrated on each build).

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

When all chapters of a volume are merged, one more reading covers the volume as a whole: the introduction, the flow between chapters, the notation table, the index (no entries that only point to one use in a list), the Lean boxes, and the length of each chapter. Its findings go into one pull request "A1: reading of the volume".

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
- the apparatus is complete: the front pages with "How to use this book", summaries with symbol tables, solutions and hints, the table of notation, the index, and the list of works cited in each chapter;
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
