# How a statement ties to Lean

Every definition, theorem, proposition, lemma and corollary of the book has a Lean declaration in [tamnd/math3-lean](https://github.com/tamnd/math3-lean), or a written reason why it has none. This page tells a writer what that means for the Markdown. The Lean side has its own docs in math3-lean; codes such as D6 name the decisions in [plan/00_README.md](plan/00_README.md).

## 1. The two ends of a tie

The tie is the label of the statement. In the handbook the writer gives the block its label and nothing more:

```markdown
::: theorem thm:rank-nullity (Rank and nullity)
Let $V$ be a vector space of finite dimension and let $T \colon V \to W$ be linear. Then $\dim V = \operatorname{rank} T + \dim \ker T$.
:::
```

In math3-lean the declaration carries the same label in the attribute `book`:

```lean
@[book "thm:rank-nullity"]
theorem finrank_eq_finrank_ker_add_finrank_range ... := ...
```

The Markdown never names the Lean declaration. The toolchain finds it through the label, so a rename in Lean changes nothing in the text. A label never changes after a release ([writing.md](writing.md), section 4).

A label is `<kind>:<slug>`, with the slug in lower case letters, digits and hyphens, and it is the same string at both ends: `exr:rank-of-product` for an exercise is `exr:rank-of-product` in Lean too. The kinds are those of [content-format.md](content-format.md), section 5.

## 2. A book definition and Mathlib

Sometimes the book defines a notion in a simpler form than Mathlib does (D7). Then math3-lean has three parts: the book definition with `@[book "def:..."]`, a bridge theorem with `@[book_bridge "def:..."]` that proves it equal to the Mathlib definition, and from then on statements in terms of Mathlib. The pilot example is the matrix of a linear map in A1: the book defines `matrixOf T` column by column, and the bridge proves `matrixOf T = LinearMap.toMatrix' T`.

When `concepts/<shelf>.yaml` gives a concept both a Lean name and a Mathlib name, `mhb check` wants to see that bridge in `book.json`.

## 3. Statements without a proof

A graduate or research volume may state a theorem in Lean before anyone proves it there (D6). Such a statement is a `def` of type `Prop`, not an `axiom` and never a `sorry`:

```lean
@[book "thm:feit-thompson"]
def FeitThompson : Prop :=
  ∀ (G : Type) [Group G] [Finite G], Odd (Nat.card G) → Group.IsSolvable G
```

When the proof comes, it is `theorem feitThompson : FeitThompson`, and the attribute moves to the theorem in the same pull request. At the school and undergraduate levels every tie must have a complete proof by release time.

## 4. Exercises in Lean

An exercise marked `lean=true` has its statement in the library `Exercises` of math3-lean, with a stub that holds `sorry` for the reader to replace, and its solution in the library `Solutions`, which has no `sorry`. These two libraries are the only place where a learner meets `sorry`.

## 5. When there is no Lean form

Some statements cannot be written in Lean yet, usually because Mathlib lacks the theory. The block then carries the reason:

```markdown
::: theorem thm:jordan-curve (Jordan curve theorem) {lean="none: Mathlib has no Jordan curve theorem in v4.36.0"}
```

The reason is for a reader, so it names what is missing. The measures of each volume list all such reasons.

## 6. book.json and the pin

`lake exe bookexport` in math3-lean writes `book.json`: one entry for each tagged declaration, with its label, kind, Lean name, file and lines, the statement as Lean prints it, its axioms and a status (`proved`, `defined`, `stated`, `sorry` or `axiom`).

The handbook does not build Lean. `EDITION` pins one commit of math3-lean with its Lean and Mathlib versions, and `lean/book.json` is the copy of `book.json` from that commit. So a writer can check and build the book on any machine. Moving the pin is its own pull request: it changes the Lean lines of `EDITION`, copies the new `book.json`, fixes the concept files if Mathlib renamed something, and passes `mhb check`. Lean and Mathlib move about once a month, and the pin is never more than two releases behind.

A reading prerequisite does not always mean a Lean import. The school volumes, for example, tie only the hidden facts of school mathematics, and a university volume that lists S24 as a prerequisite need not import it.

## 7. What mhb check looks at

| Code | Check | Level |
| --- | --- | --- |
| L001 | Each formal statement has a tie in `book.json` or a reason `lean="none: ..."` | warning when there is neither; fault for an empty reason, or a tie and a reason |
| L002 | Each tie points to a label that exists, of a matching kind | warning when the label does not exist; fault for the wrong kind or volume |
| L003 | At the school and undergraduate levels, each tied declaration has a complete proof and only the three standard axioms | fault |
| L004 | At the graduate and research levels, a statement-only tie (`def ... : Prop`) | warning |
| L005 | `lean/book.json` comes from the commit pinned in `EDITION`, with the same Lean and Mathlib versions | fault |
| L006 | Each Lean box names a tied label, and a section with tied formal statements has a box (at each level but elementary) | fault for a box without a tie; warning for a section without a box |

Lean follows the text: a writer writes the text, and a Lean follower adds the ties later. So a formal statement with no tie yet is a warning (L001), not a fault, and so is a tie whose label the text does not have yet (L002).

The same table is in [quality.md](quality.md), section 1.

## 8. How the reader sees it

The reader sees a tie only in a box, which a writer puts after the statement ([writing.md](writing.md), section 6):

```markdown
::: lean thm:rank-nullity
:::
```

The box has the title "In Lean" and is generated from `book.json`. It prints the Lean name, the statement as Lean prints it, and a line that says whether the proof in Lean is complete. The PDF and the EPUB show at most eight lines of a statement, and then a link to the file and the line in math3-lean at the pinned commit. The website shows the whole statement. When the docstring of the declaration has the word "Partial:", the title is "In Lean (partial)", and the box says that the Lean statement covers only part of the text. Nobody copies a Lean statement into the text by hand.

A tie without a box and a reason `lean="none: ..."` are not printed. The front page "How to use this book" of a volume with Lean boxes says in one sentence what a box is, and F1 teaches how to read one, from Section 1.6 on.
