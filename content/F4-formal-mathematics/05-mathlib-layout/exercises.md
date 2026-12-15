---
title: Exercises
---

::: exercise exr:mlib-guess-ten {level=1 lean=true}
Guess the names of these ten facts from the conventions of Section 5.5, then check each guess with `#check`: $a + b = b + a$; $a \cdot (b \cdot c) = (a \cdot b) \cdot c$; $a + 0 = a$; $a \cdot 0 = 0$; $a - a = 0$; $a < b \to b < c \to a < c$; $a \le b \to b \le a \to a = b$; $0 \le |a|$; $0 < a \to 0 < b \to 0 < a + b$; $\neg (a < a)$.
:::

::: exercise exr:mlib-find-files {level=1 lean=true}
With the function `F4.moduleOf` of Section 5.2, find the modules that declare `Finset.card`, `Real.sqrt`, `Matrix.det`, `Nat.gcd` and `ZMod`. For each one, say whether the top folder is the one you expected.
:::

::: exercise exr:mlib-read-header {level=1}
Here is the header of a file in the style of Mathlib.

```text
module

public import Mathlib.Algebra.Order.Ring.Lemmas
public import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Tactic.NormNum

/-!
# Primes are at least two
-/
```

(a) Which files does this file import? (b) A file `B` imports this file and nothing else. Which of the three files can `B` use? (c) What is the depth of this file if the three imported files have depths 40, 30 and 55?
:::

::: exercise exr:mlib-dot-read {level=1 lean=true}
Let `h : a ≤ b` and `h' : b ≤ c` for real numbers, and let `hp : p.Prime` for a natural number `p`. Say what each term stands for, then check it with `#check`: `h.trans h'`, `h.antisymm`, `hp.two_le`, `hp.pos`, `p.succ`.
:::

::: exercise exr:mlib-names-to-statements {level=2 lean=true}
Write the statements of these five theorems from their names, then compare with `#check`: `mul_self_nonneg`, `Nat.lt_succ_iff`, `neg_add_cancel`, `abs_sub_comm`, `Nat.le_of_lt_succ`.
:::

::: exercise exr:mlib-import-chain {level=2 lean=true}
The file `Mathlib.LinearAlgebra.Dimension.Finrank` imports `Mathlib.Order.Basic` through other files. Find a chain of imports from the first to the second by reading the headers. How long is your chain, and what is the least length that the depths of the two files allow?
:::

::: exercise exr:mlib-namespace-file {level=2 lean=true}
Write a file with a namespace `F4.Seq` that defines `/-- The sum of the first n odd numbers. -/ def oddSum : ℕ → ℕ` by recursion, and proves `oddSum n = n ^ 2` as a theorem `oddSum_eq_sq`. Use the theorem outside the namespace twice: once with its full name, and once after `open F4.Seq in`.
:::

::: exercise exr:mlib-section-variables {level=2 lean=true}
State three facts about a linear order in one section with `variable {α : Type*} [LinearOrder α] (a b c : α)`: `min a b ≤ a`, `min a b = min b a`, and `max a b ≤ c ↔ a ≤ c ∧ b ≤ c`. Prove each with a theorem of Mathlib. Then `#check` each theorem after the end of the section, and say which variables each one took.
:::

::: exercise exr:mlib-lint-repair {level=2 lean=true}
This file has four faults that `#lint` or the linters of Lean find. Find them, and repair the file so that `#lint` passes.

```text
namespace F4

def sq (n : ℕ) : ℕ := n * n

theorem sq_pos (n : ℕ) (h : 0 < n) (m : ℕ) : 0 < sq n := by
  unfold sq
  exact Nat.mul_pos h h

@[simp] theorem sq_add_zero (n : ℕ) : sq (n + 0) = n * n := rfl

theorem sq_le (n : ℕ) (h : 1 ≤ n) : n ≤ sq n := Nat.le_mul_self n

end F4
```
:::

::: exercise exr:mlib-folder-count {level=3 compute=true}
Run `examples/F4/mathlibstats` on a checkout of Mathlib, and count the files and lines of `NumberTheory`. Then count the lines that start with `theorem` or `lemma` in each top folder, and give the five folders with the most theorems for each thousand lines. Why is this not the number of theorems?
:::

::: exercise exr:mlib-rename {level=3 lean=true}
These theorems are correct, but their names break the conventions of Section 5.5. Give each a name that Mathlib would give, and check with `#check` whether Mathlib already has it.

```text
theorem positive_product (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 0 < a * b := mul_pos ha hb
theorem SquareNonneg (a : ℝ) : 0 ≤ a * a := mul_self_nonneg a
theorem le_from_lt (a b : ℕ) (h : a < b) : a ≤ b := le_of_lt h
theorem two_times (n : ℕ) : n + n = 2 * n := (two_mul n).symm
theorem prime_ge_2 (p : ℕ) (hp : p.Prime) : 2 ≤ p := hp.two_le
```
:::

::: exercise exr:mlib-reverse-closure {level=3 compute=true}
Add a function to `examples/F4/mathlibstats` that counts, for a file $b$, the files that import $b$ directly or through other files. Test it on `tiny` (Section 5.3), then on `Mathlib.Order.Basic` and `Mathlib.LinearAlgebra.FiniteDimensional.Lemmas` at the pin; the text gives 7933 and 1673. Why does a change to a file with a large count cost more than a change to a file with a large depth?
:::

::: exercise exr:mlib-depth-proof {level=3}
Let $G$ be a finite directed graph with no cycle. (a) Prove that $G$ has a vertex with no edge out. (b) Prove that the vertices of $G$ can be listed so that each edge goes from a later vertex to an earlier one. (c) Explain how @alg:mlib-count can give such a list, and why this is an order in which the files can be compiled.
:::

::: exercise exr:mlib-one-library {level=4 source=mathlib2020}
Read the paper on Mathlib of 2020 on its community and its design. Write one page with two reasons for one library in place of a core with separate projects, and two costs of it. Use the counts of this chapter as evidence.
:::

::: exercise exr:mlib-port {level=4 source=baanen2025}
Read the account of the port from Lean 3 to Lean 4 in the paper on the maintenance of Mathlib of 2025. Say why the port went in the order of the import graph, and what @fig:mlib-import-depth says about the time it took. Give one change of the naming conventions that came with Lean 4.
:::
