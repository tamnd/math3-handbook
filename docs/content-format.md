# The content format

This file fixes the source format of math3-handbook: the folders, the front matter, the Markdown forms, the math, and the links to Lean, the concepts and the references. The toolchain `mhb` of tamnd/math3-agent parses exactly this format and nothing else. The format is a strict subset of CommonMark with a small set of block and inline forms; a form that is not in this file is a fault. Codes such as D9 name the decisions in [plan/00_README.md](plan/00_README.md); E1 to E7 are in [plan/17_execution.md](plan/17_execution.md).

## 1. The repository

```
math3-handbook/               content only; the tooling is in math3-agent (D1, D10)
  content/
    series.yaml               the series: title, author, editions, the list of volumes
    <code>-<slug>/            one folder for each volume, as A1-linear-algebra/
      volume.yaml             the volume: code, title, level, budget, prerequisites, chapters
      00-front/               preface, how to use the volume, how to read Lean
      01-<slug>/              one folder for each chapter
        chapter.yaml
        index.md              opening, goals, prerequisites (prerequisites are generated)
        01-<slug>.md          one file for each section
        ...
        notes.md
        summary.md
        exercises.md
        solutions.md          solutions and hints, printed in the appendix of the volume
      99-back/                appendices of the volume that are written by hand
  figs/<code>/                one small Python program for each figure (plan/10_figures.md, E1)
  examples/<code>/            Go code that the text prints as listings, with tests
  roadmap.yaml                the catalogue of volumes: codes, levels, budgets, prerequisites (generated from docs/plan/roadmap/)
  concepts/<shelf>.yaml       the concept registry (D5)
  notation/registry.yaml      the notation registry
  refs/<key>.yaml             one file for each work cited (refs/README.md)
  style/banned.yaml           the banned list (docs/writing.md)
  i18n/<lang>/                translations, with the same paths as content/ (docs/languages.md)
  EDITION                     the pins: math3-lean commit, math3-agent release, Lean and Mathlib
  lean/book.json              the copy of book.json at the pinned commit of math3-lean (docs/lean.md)
  docs/                       the docs for writers: this format, the checklists, the plan
  tools/                      small scripts for the data of this repository (roadmap_export.py)
  scripts/ci.sh               the checks, with the pinned mhb
  .mhb/                       data that the toolchain keeps with the content (released labels, i18n sources)

math3-agent/                  all tooling, in Python 3.14 with uv (E1)
  pyproject.toml, uv.lock     the package and its pinned dependencies
  mhb/                        the toolchain and the figure helpers
  tests/                      tests of the toolchain
  tex/                        math3.sty, the class, the fonts, the cover template
  web/                        templates and CSS of the EPUB and the website
  agents/                     briefs, checklists and scripts for the writing agents
  scripts/                    ci.sh, remote.sh and other scripts
```

File and folder names use lower case ASCII, digits and hyphens. The number prefix fixes the order. The slug of a chapter folder is one to three words.

## 2. The YAML files

### series.yaml

```yaml
title: Math 3.0
author: Duc-Tam Nguyen
license: CC BY-NC-SA 4.0
volumes: [F1, A1, A2, N1, N2, D1, P1]   # the volumes in this edition, in shelf order
```

### volume.yaml

```yaml
code: A1
title: Linear Algebra
description: >-       # optional: one paragraph on why to read the volume
  Linear algebra is the language of every later shelf ...
slug: linear-algebra
level: undergraduate     # one of the six levels of roadmap/levels.md
year: 1                  # undergraduate only
budget: 560              # pages, as in the roadmap
prerequisites: [S24]     # volume codes, as in the roadmap; A2 has [A1, N1]
lean_lib: A1             # the lean_lib in math3-lean
chapters:
  - 01-vectors
  - 02-systems
  ...
```

`description` is optional. It is one paragraph of plain text on why to read the volume. The page of the volume on the site shows it, and its meta description uses it. Without it, the English page uses the paragraph "Why read it" of the volume in `docs/plan/roadmap/`. A translated `volume.yaml` in `i18n/<lang>/` can have its own `description` in the language of the translation, also when the English file has none. A page in another language never shows the English description.

### chapter.yaml

```yaml
title: Systems of linear equations
budget: 32               # pages
concepts: [linear-system, row-reduction, echelon-form, pivot, rank-of-matrix]
figures: [a1-systems-opening, a1-planes-meet, ...]
sources: [strang2023, axler2024, ...]
```

`concepts` lists the concepts whose home is in this chapter; the check compares it with the registry and with the bold terms in the text.

## 3. Markdown files

Each `.md` file starts with a front matter block:

```markdown
---
title: Row reduction
---
```

Then CommonMark with these restrictions:

- Headings: the file title is the section heading; inside a file only `##` (subsection) and `###` (paragraph heading). No deeper headings.
- No raw HTML and no raw LaTeX outside math. The toolchain rejects `<`-tags and `\begin` outside math.
- Emphasis: `*italic*` for stress and titles of works, `**bold**` only for a term at its home (section 6).
- Lists, tables (pipe tables with a header), block quotes for quotations with a source, and fenced code with a language (`go`, `lean`, `text`).
- One paragraph is one line. A line break inside a paragraph is a fault.

## 4. Math

- Inline math `$...$`, display math `$$...$$` on lines of their own.
- A numbered display has a label after it on the same line: `$$ A\mathbf{x} = \mathbf{b} $$ {#eq:system}`.
- Aligned displays use `\begin{aligned}` inside `$$`. Allowed environments inside math: `aligned`, `cases`, `matrix`, `pmatrix`, `bmatrix`, `vmatrix`, `array`, `gathered`, `split`.
- The math is a subset of LaTeX that the toolchain can turn into MathML. The allowed commands are the ones in the math table of `mhb`; a command outside the table is a fault, so that the PDF and the EPUB always agree. The macros of `notation/registry.yaml` (as `\R`, `\rank`, `\ker`, `\span`) are in the table.
- No `\text{}` with math inside; no `\left`/`\right` pairs that span lines.

## 5. Block forms

Blocks use fenced divs with three colons. The first word is the kind, then an optional label, then an optional name in brackets.

```markdown
::: definition def:linear-map (Linear map)
Let $V$ and $W$ be vector spaces over a field $F$. A function $T \colon V \to W$ is a **linear map** if ...
:::

::: theorem thm:rank-nullity (Rank and nullity)
Let $V$ be a vector space of finite dimension and let $T \colon V \to W$ be linear. Then $\dim V = \operatorname{rank} T + \dim \ker T$.
:::

::: proof
Plan: extend a basis of the kernel to a basis of $V$. ...
:::
```

| Kind | Label prefix | Numbered | Lean tie expected |
| --- | --- | --- | --- |
| `definition` | `def:` | yes | yes |
| `theorem` | `thm:` | yes | yes |
| `proposition` | `prop:` | yes | yes |
| `lemma` | `lem:` | yes | yes |
| `corollary` | `cor:` | yes | yes |
| `example` | `ex:` | yes | no |
| `remark` | `rem:` | yes | no |
| `pitfall` | `pit:` | no | no |
| `proof` | none | no | no |
| `check` | `chk:` | no | no |
| `answer` | refers to `chk:` | no | no |
| `note` | none | no | no |
| `algorithm` | `alg:` | yes | optional |
| `exercise` | `exr:` | yes | optional (Lean exercises) |
| `solution` | refers to `exr:` | no | no |
| `hint` | refers to `exr:` | no | no |
| `figure` | `fig:` | yes | no |
| `lean` | refers to a statement label | no | generated |
| `informal` | none | no | no |

A `check` block holds the check-yourself questions of a section ([writing.md](writing.md), section 3); its `answer` blocks live in `solutions.md` with the solutions and print at the end of the chapter, or on the same page at the elementary level. A `note` block takes `for=parents`, `for=teachers` or `for=history` and holds the notes for adults at the school levels and the "Did you know?" boxes ([plan/roadmap/levels.md](plan/roadmap/levels.md)).

Statements, examples, remarks and algorithms share one counter for each chapter: Theorem 4.2, Example 4.3, Algorithm 4.4. Figures, tables, equations and exercises have their own counters.

A formal statement that has no Lean tie on purpose carries the reason:

```markdown
::: theorem thm:jordan-curve (Jordan curve theorem) {lean="none: Mathlib has no Jordan curve theorem in v4.36.0"}
```

The check accepts a missing tie only with such a reason (D6), and lists all reasons in the measures of the volume.

### Exercises

```markdown
::: exercise exr:rank-of-product {level=2}
Prove that $\operatorname{rank}(AB) \le \min(\operatorname{rank} A, \operatorname{rank} B)$.
:::
```

Attributes: `level` (1 to 4, printed as ★ to ★★★★, required), `lean` (true for a Lean exercise), `compute` (true for a Compute exercise), `source` (a reference key, required for level 4), `concepts` (the concepts that the exercise trains).

The attribute `concepts` is optional. It has one or more ids from `concepts/`, with commas and no spaces: `{level=2 concepts=basis,matrix-product}`. The books and the site do not print it. learn3 uses it to find exercises for a concept. Each concept has its home in the volume itself or in a prerequisite volume: `mhb check` gives C003 for an id that does not exist and C006 for a concept from another volume. An exercise with no `concepts` is correct: learn3 then uses the concept references in its text. A translation of an exercise has the same `concepts`.

Solutions live in `solutions.md` of the chapter:

```markdown
::: solution exr:rank-of-product
The column space of $AB$ lies in the column space of $A$, so ...
:::
```

The check fails when a level 1 or 2 exercise has no `solution`, or a level 3 exercise has neither a `solution` nor a `hint`.

### Figures

```markdown
::: figure fig:planes-meet {fig=a1-planes-meet width=0.8}
Three planes meet in one point: the system has one solution.
:::
```

`fig` names the figure program in `figs/A1/`, a Python script ([plan/10_figures.md](plan/10_figures.md) and E1); the body is the caption.

## 6. Terms, concepts and the index

- `**term**` in bold marks the home of a concept. The term must match the `term` (or a listed form) of a concept in the registry whose home is this section; a bold term without a concept is a fault, and a concept without its bold term at the home is a fault.
- Each bold term goes to the index of the volume.
- Other index entries use a span: `[eigenvalue]{.idx}` or `[Gram matrix]{.idx sub="of a basis"}`. The text inside the span is printed as it is.
- A recall of a concept from another place uses a concept reference: `[[basis]]` prints the word "basis" and, at its first use in a chapter, a small reference to its home (as "A1 §3.2" in the margin of the PDF, a link in the EPUB). `[[basis|bases]]` prints "bases".
- The check fails when a concept is used with `[[...]]` in a section that comes before its home in every reading path, unless the reference is marked forward: `[[spectral-theorem>]]`.

## 7. Cross references

- `@thm:rank-nullity` prints "Theorem 4.2". `@thm:rank-nullity[(b)]` prints "Theorem 4.2(b)".
- `@eq:system` prints "(4.1)". `@fig:planes-meet` prints "Figure 4.1". `@sec:row-reduction` prints "Section 2.3".
- A reference to another volume prints its code: "A1, Theorem 4.2". The label space is global, so the writer writes the same form: only the reference, `@thm:x`. When the text right before it names the volume already, as `A1, @thm:x`, the code prints once.
- Section labels come from the file name: the file `02-systems/03-row-reduction.md` has the label `sec:row-reduction`; a subsection gets `sec:` plus a slug in braces after its heading: `## Pivots {#sec:pivots}`.

- A Link section has the attribute `{link=A1}` after its heading: `## The adjacency matrix {#sec:adjacency-matrix link=A1}`. It may refer to the concepts of the named volume although that volume is not a prerequisite. The check fails when a section without the attribute uses such a concept, when a later section refers to a Link section, or when a ★ exercise belongs to one ([plan/roadmap/graph.md](plan/roadmap/graph.md), rule 5).

## 8. Citations

- `[@axler2024]` prints "[Axler 2024]". `[@axler2024, Chapter 3]` adds the location. `[@axler2024; @strang2023]` cites two works.
- In a translated page the kind words of a location, as `Theorems` in `[@norris1997, Theorems 1.8.5 and 1.8.7]`, print in the language of the page, from `kind.*` of `strings.yaml`. Other words, such as `pp.`, stay as written.
- Each key must exist in `refs/`. Each work in `refs/` must be cited at least once, or the check warns.

## 9. Code

- Go listings come from files in `examples/<code>/` (they stay in Go, E1) with a region marker: ```` ```go file=examples/A1/rref/rref.go region=pivot ```` . The toolchain copies the region and the build of the examples runs their tests on a server. Hand-written Go in the text is a fault.
- The Lean statement of a result appears only through a `::: lean` box ([writing.md](writing.md), section 6). Fenced `lean` blocks are for text that teaches Lean, such as F1, Chapter 12 and F4, and for exercises in Lean. The toolchain does not check these blocks, so the writer checks them with the Lean and the Mathlib of `EDITION`.

## 10. The link to Lean

The link has two ends.

In math3-lean ([lean.md](lean.md)):

```lean
@[book "thm:rank-nullity"]
theorem rank_add_finrank_ker ... := ...
```

In the handbook, the label of the statement. Nothing else: the writer does not write the Lean name in the Markdown.

`EDITION` pins the commit of math3-lean. The handbook keeps a copy of `book.json` of that commit in `lean/book.json`, so that a writer needs no Lean to check or build the book. The pull request that moves the pin copies the new `book.json` by hand and commits it. `mhb check` then:

- warns on each formal statement (by the table of section 5) with no tie and no `lean="none: ..."` reason;
- warns on each tie in `book.json` to a label that does not exist;
- fails on each tie whose proof is not complete, at the school and undergraduate levels; warns at the graduate and research levels when the declaration is a `def ... : Prop` without a proof;
- fails when a definition in the book has a tie to a theorem, or the other way round;
- fails on each `::: lean` box whose label has no tie.

## 11. What the format does not allow

- Raw HTML, raw LaTeX, `\newcommand` in the text.
- Images that are not figure programs (except photographs of people in the notes, with a license, under `content/<volume>/img/`).
- Footnotes. A note goes into the text or into the notes of the chapter.
- Tabs, trailing spaces, a missing final newline. In the English source, non-ASCII letters outside a list of allowed characters (letters with accents in names, the star ★, the end mark); translated files under `i18n/` are UTF-8 in their own script.

## 12. Translations

A translated file under `i18n/<lang>/` uses exactly this format, with the extra front matter fields `source`, `source_hash`, `translator` and `reviewed_by`, and must have the same blocks, labels, attributes, display math, references and citations as its English file, in the same order ([languages.md](languages.md), section 5).
