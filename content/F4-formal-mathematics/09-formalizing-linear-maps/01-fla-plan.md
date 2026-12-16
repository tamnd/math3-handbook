---
title: The plan
---

A formalization starts before the first line of Lean. We must choose the mathematics, put its statements in an order, and decide what to build and what to take from the library. This section makes these choices for Chapter 6 of A1.

## What a formalization is

::: definition def:fla-formalization (Formalization and formal statement) {lean="none: a notion about Lean files, not a Lean object"}
A **formalization** of a piece of mathematics is a text in a formal language that holds its definitions, the statements of its results and their proofs, and that a proof checker accepts. A **formal statement** is the statement of one result in that language: a term of type `Prop`, which the checker can read and check for types before anyone proves it.
:::

In this book the formal language is Lean with Mathlib. A formalization can go wrong in three places. A definition can differ from the definition of the book. A statement can say something other than the book says. A proof can fail. The checker finds the third fault and never the first two: it checks that the proof proves the statement, not that the statement is the one we meant. So a formalization needs a human reader for its definitions and statements, and the checker for its proofs. For this reason the chapter shows each formal statement next to the statement of A1 that it formalizes, with the label of A1.

## The statements and their order

A1, Chapter 6 has seven sections. The chapter formalizes the core of the first four and of the sixth: the statements in the table below. Section 6.5 on the change of basis and Section 6.6 in full are exercises (@exr:fla-change-of-basis and @exr:fla-section-six). Section 6.7 on computer graphics is left out.

| Statement of A1 | What it says | Here |
| --- | --- | --- |
| @def:linear-map | a map that keeps sums and scalar multiples | 9.2 |
| @prop:linear-map-rules | $T\mathbf{0} = \mathbf{0}$, $T(-\mathbf{v}) = -T\mathbf{v}$, combinations | 9.2, @exr:fla-linear-map-rules |
| @prop:composition-linear | a composition of linear maps is linear | 9.2 |
| @def:kernel, @def:image | the vectors sent to zero, the values | 9.3 |
| @prop:kernel-image-subspaces | kernel and image are subspaces | 9.3 |
| @prop:kernel-injective | injective exactly when the kernel is zero | 9.3 |
| @thm:matrix-of-map | each linear map of $K^n$ to $K^m$ is a matrix | 9.4 |
| @thm:composition-matrix | the matrix of a composition is the product | 9.4 |
| @def:rank-of-map, @def:nullity | the dimensions of image and kernel | 9.5 |
| @thm:rank-nullity-maps | $\dim V = \dim \ker T + \dim \operatorname{im} T$ | 9.6 |
| @cor:dimension-bounds | bounds on dimensions | @exr:fla-dimension-bounds |
| @cor:injective-iff-surjective | injective is surjective | 9.7 |
| @thm:isomorphic-iff-dimension | isomorphic exactly when of equal dimension | 9.7 |

The order comes from the proofs. A statement can be proved only after the statements that its proof uses, so we draw an arrow from each statement to each statement that its proof uses. The arrows form a directed graph without cycles, and @fig:fla-opening shows it. Each order that follows the arrows can be the order of the file. The chapter takes the order of A1, with one change: the corollaries of Section 6.3 come after the matrices of Section 6.4, since they need the rank-nullity theorem and nothing else.

## What we build and what we take

The chapter builds the mathematics of A1, Chapter 6 itself. That is the definitions of a linear map, of the kernel and of the image, the matrix of a map, and the proofs of all theorems in the table. It takes from Mathlib all that A1, Chapters 4 and 5 provide: fields, vector spaces, subspaces, bases, and the dimension. A formalization of A1, Chapter 5 is a chapter of its own, and Section 9.5 says more about why. A good rule is: build what you want to understand, and take what you want to use.

So the file starts with the hypotheses of Mathlib for vector spaces. A vector space over a field `K` is a type `V` with the class `AddCommGroup V` for the addition and the class `Module K V` for the scalar multiplication. Chapter 4 explained this way to state hypotheses with classes.

```lean
variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]
```

## Statements first

A good way to start is to write all formal statements of the file first, each with the proof `sorry`. Lean then checks that each statement is a correct term of type `Prop`, with known names and matching types, and it warns about each `sorry`. Here is the rank-nullity theorem in this form, with the names of Mathlib for the kernel, the image and the dimension.

```text
open Module

theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  sorry
```

```text
warning: declaration uses `sorry`
```

A warning about `sorry` is good news at this stage: the statement makes sense. When all statements of the file give only this warning, the plan is complete, and the proofs can come in any order that follows the arrows.

::: pitfall pit:fla-missing-hypothesis (A hypothesis that the book states once)
A1 says at the start of Section 6.3 that $V$ has finite dimension, and then does not repeat it. A formal statement must carry it. Without `[FiniteDimensional K V]` the statement above is false, and no proof can exist. In Mathlib `Module.finrank K V` is $0$ when `V` has infinite dimension, by the lemma `Module.finrank_of_not_finite`. Take for `V` the product `K × (ℕ → K)` and for `T` the projection to the second factor. Its kernel `K × {0}` has `finrank` $1$, its image `ℕ → K` has `finrank` $0$, and `V` has `finrank` $0$. The statement would say $0 = 1 + 0$.
:::

The `sorry` phase finds such a fault only if we read each statement against the book. The checker accepts the false statement with `sorry` as well as the true one.

## The layout of the file

The library math3-lean, which Chapter 11 describes, has one Lean file for each chapter of the book. The file of A1, Chapter 6 is `Math3/A1/Ch06LinearMaps.lean`. Our file follows its layout: a header comment that lists the main definitions, one namespace for all names, and a heading for each section of the chapter.

```lean
/-!
# Linear maps

The definitions and theorems of A1, Chapter 6, built on the vector spaces of Mathlib.
-/

open Module

namespace F4

/-! ### Linear maps (Section 9.2) -/

/-! ### Kernel and image (Section 9.3) -/

/-! ### Matrices (Section 9.4) -/

/-! ### The rank-nullity theorem (Section 9.6) -/

/-! ### Corollaries (Section 9.7) -/

end F4
```

The comments `/-! ... -/` are documentation for the module, and the documentation tools of Lean show them as headings. Each definition and theorem gets its own comment `/-- ... -/` that repeats the statement of A1 in words. In math3-lean each also carries the label of the book, as Chapter 11 explains. Each section of this chapter shows its part of the file. Each part also compiles on its own, with `import Mathlib` at its top, so it repeats the `variable` line.

::: check chk:fla-plan
1. Which faults in a formalization can the checker find, and which can it not find?
2. A1 proves @cor:injective-iff-surjective from @thm:rank-nullity-maps and @prop:kernel-injective. Which arrows does this give in @fig:fla-opening?
3. Why does the statement of the rank-nullity theorem need `[FiniteDimensional K V]`, but not `[FiniteDimensional K W]`?
:::
