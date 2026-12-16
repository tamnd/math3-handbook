---
title: Exercises
---

The exercises use math3-lean at the pin of this book, tag v0.2.8. For the exercises with Lean, use Mathlib at the same pin. For those that ask about `book.json`, use the copy in the folder `lean/` of the handbook.

::: exercise exr:m3l-find-ties {level=1}
Use `book.json` to find the Lean declaration, the file and the status of the labels `thm:cauchy-schwarz`, `thm:rank-nullity` and `def:orthogonal` of A1.
:::

::: exercise exr:m3l-read-entry {level=1}
The theorem `Math3Test.double_ne_one` of the test library carries the label `cor:double-ne-one`, and its proof uses the axiom `Math3Test.fixtureAxiom`. What is its status in `book.json`, and which rule of Section 11.2 gives it? Would a declaration like it be allowed in A1?
:::

::: exercise exr:m3l-labels {level=1}
Which of these strings are labels in the sense of @def:m3l-tie, the definition of a book tie? For each one that is not, give the reason: `thm:cauchy-schwarz`, `thm:Cauchy-Schwarz`, `exr:2x2`, `alg:-euclid`, `ex:sum`, `lem:a--b`, `def:`.
:::

::: exercise exr:m3l-extra-axiom {level=2 lean=true}
Write a file with an axiom of your own, a theorem that uses it, and a theorem proved by `native_decide`. Run `#print axioms` on both theorems. Which of them would `checkaxioms` reject in a main library, and why? Prove the second one again so that it passes.
:::

::: exercise exr:m3l-stub {level=2 lean=true}
Write, in the form of math3-lean, an exercise that says that $n(n+1)$ is even for each natural number $n$: a statement of type `Prop` with a label, a stub with `sorry`, and a solution. Prove the solution with `Nat.even_mul_succ_self`. Give the namespace and the file of each part, as if the exercise belonged to Chapter 1 of F1.
:::

::: exercise exr:m3l-imports {level=2}
Use `volumes.json` (Section 11.1) and the rules of `checkimports` to decide which of these imports pass. For each one that fails, give the reason.

1. `Math3/P1/Ch02Random.lean` imports `Math3.A1.Basic`.
2. `Math3/N2/Ch01Paths.lean` imports `Math3.F1.Basic`.
3. `Math3/D1/Ch03Counting.lean` imports `Math3.Exercises.D1.Ch03Counting`.
4. `Math3/Solutions/N1/Ch02Sequences.lean` imports `Math3.Exercises.N1.Ch02Sequences`.
5. `Math3/Core/Order.lean` imports `Mathlib.Order.Basic`.
:::

::: exercise exr:m3l-stated-predicate {level=2}
The label `def:orthogonal` of A1 belongs to `Math3.A1.Orthogonal`, with the status `stated`, while `def:dot-product` belongs to `Math3.A1.dot`, with the status `defined`. Both are definitions. Explain the difference from the rules of Section 11.2. Is a `stated` entry a gap in the library?
:::

::: exercise exr:m3l-solution-form {level=3 lean=true}
State, in the form of the library `Exercises`, that $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ for all real $2 \times 2$ matrices $A$ and $B$, and prove it in the form of `Solutions` with `Matrix.trace_mul_comm`. Which entries does `book.json` get for the label, with which kinds and statuses?
:::

::: exercise exr:m3l-renamed {level=3 lean=true}
At the pin, each of these proofs compiles with a deprecation warning. Fix both, and check the fixes with `#print axioms`.

```text
example : ¬ BddAbove {p | Nat.Prime p} := Nat.not_bddAbove_setOf_prime

example (s : Finset ℕ) (f g : ℕ → ℕ) (h : ∀ i ∈ s, f i ≤ g i) :
    ∏ i ∈ s, f i ≤ ∏ i ∈ s, g i :=
  Finset.prod_le_prod' h
```
:::

::: exercise exr:m3l-golden {level=3}
A pull request changes `bookexport` so that it also writes the date of the run into `book.json`. Which step of `scripts/ci.sh` fails, and why? Suppose the author then updates the golden file. Why is the change still a bad idea for the handbook?
:::

::: exercise exr:m3l-axioms-exercises {level=3}
State and prove the analogue of @prop:m3l-axioms-check, what checkaxioms accepts, for a declaration of the library `Exercises`. Then explain the second line of the output of `checkaxioms` on the test module in Section 11.3: why is `Math3Test.fixtureAxiom` reported, though it is not a theorem?
:::

::: exercise exr:m3l-design {level=4 source=math3lean2026}
In math3-lean a tie joins a label to a declaration. Design a finer tie that joins a proof of the book, step by step, to parts of a Lean proof, for example one tie for each lemma of the proof. Say what the attribute would store, what `book.json` would hold, what `mhb check` could then check, and what would break when Lean or Mathlib changes.
:::
