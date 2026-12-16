---
title: From the book to Lean and back
---

This section follows the ties in both directions: from a statement of the book to its Lean form, and from `book.json` back to the PDF that you read.

## A statement and its tie

In the Markdown of A1 the rank-nullity theorem for linear maps is a block with a label, and nothing more:

```markdown
::: theorem thm:rank-nullity-maps (Rank-nullity theorem)
Let $V$ be a vector space of finite dimension, and let $T \colon V \to W$ be linear. ...
:::
```

In `book.json` at the pin, the label `thm:rank-nullity-maps` belongs to the theorem `Math3.A1.finrank_eq_finrank_ker_add_finrank_range`, lines 164 to 172 of `Math3/A1/Ch06LinearMaps.lean`, with the status `proved`. When the book is built, the PDF prints a small mark and this name after the theorem, and the appendix of formal statements lists it.

The tool `mhb check` of the handbook checks the ties from the side of the text. Each definition, theorem, proposition, lemma and corollary needs a tie in `book.json` or a reason `lean="none: ..."`. A missing one is a warning, since the Lean code follows the text and may come later. A tie whose declaration has `sorry` or another axiom is a fault at the school and undergraduate levels. Many statements of this volume are about Lean itself, so they carry reasons, as @def:m3l-tie shows.

## An exercise from the book to Lean

An exercise with the mark `lean=true` has three forms, and one label joins them. @fig:m3l-exercise-flow follows the exercise `exr:eig-commuting` of A1.

::: figure fig:m3l-exercise-flow {fig=f4-m3l-exercise-flow width=1.0}
One exercise in three places. The book states it in words. The library `Exercises` states it as a `def` of type `Prop` with the label, next to a stub with `sorry`. The library `Solutions` proves it, with the same label. `book.json` has two entries for the label: an exercise with the status `stated`, and a solution with the status `proved`.
:::

Here is the same pattern for a small exercise, in a file checked at the pin. The statement carries the label. The stub, which does not, holds `sorry`.

```lean
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Math3.Core

namespace Math3.Exercises.F4

/-- **Exercise (sum of odd numbers).** The first `n` odd numbers add up to `n ^ 2`. -/
@[book "exr:m3l-odd-sum"]
def OddSum : Prop :=
  ∀ n : ℕ, ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2

end Math3.Exercises.F4
```

```text
/-- Replace `sorry` by your proof. -/
theorem oddSum : OddSum := by
  sorry
```

The solution lives in another library and another namespace, and it carries the label of the exercise.

```lean
namespace Math3.Solutions.F4

@[book "exr:m3l-odd-sum"]
theorem oddSum : Math3.Exercises.F4.OddSum := by
  intro n
  induction n with
  | zero => simp
  | succ k ih => rw [Finset.sum_range_succ, ih]; ring

end Math3.Solutions.F4
```

`checkaxioms` accepts the stub, since it is in `Exercises` and has no label. It would reject the statement or the solution if either used `sorry`.

## Working on the exercises

To do the exercises of a volume in Lean, clone math3-lean, run `lake exe cache get` to fetch the compiled Mathlib, and run `lake build` once. Then open the file of the chapter in `Math3/Exercises/`, replace a `sorry` by your proof, and check it with `#print axioms`. The solutions are in `Math3/Solutions/`. Read one only after you have tried.

## How far the ties reach

@fig:m3l-coverage counts, for each volume with a library, the formal statements of the text and their ties at the pin.

::: figure fig:m3l-coverage {fig=f4-m3l-coverage width=1.0}
The formal statements of each volume with a library at the pin, split by their state: tied in `book.json`, carrying a reason `lean="none: ..."`, or neither yet. Each statement of F1, A1, N1, S1, S11 and S23 has a tie or a reason. A2, N2 and D1 have libraries but no ties yet, and P1 is tied up to its Chapter 8. The counts come from the Markdown of the handbook and its copy of `book.json`.
:::

The volumes of the first year are tied, or will be, one chapter at a time, by a Lean follower who writes the Lean after the text. This volume will get its library in the same way.

::: check chk:m3l-book
1. Which Lean declaration and file belong to `thm:rank-nullity-maps`?
2. Why does `checkaxioms` accept the stub but not a solution with `sorry`?
3. Which volumes in @fig:m3l-coverage have statements that are neither tied nor given a reason?
:::
