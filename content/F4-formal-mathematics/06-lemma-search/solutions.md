---
title: Solutions
---

## Answers to the checks

::: answer chk:srch-guess
1. The function applied last comes first in the name, so $e^{\ln x} = x$ is `Real.exp_log`. Its hypothesis $0 < x$ is not in the name.

```text
Real.exp_log {x : ℝ} (hx : 0 < x) : Real.exp (Real.log x) = x
```

2. The lemma gives $\ln 3 \le 3 - 1$, and `linarith` computes $3 - 1 = 2$.

```lean
example : Real.log 3 ≤ 2 := by
  have h := Real.log_le_sub_one_of_pos (x := 3) three_pos
  linarith
```

3. Change `le` to `lt` or back, and add or remove a tail such as `_of_pos`. Also check the namespace: try the name with the prefix `Real.` and without it.
:::

::: answer chk:srch-library-search
1. The lemma `Nat.lt_two_pow_self` states $n < 2^n$ for all $n$, with no hypothesis. Its conclusion unifies with the goal, and no new goal is left, so the search closes the goal without `h`.
2. `apply?` checks only that the conclusion of the lemma unifies with the goal. It does not check that the new goals are true, so a suggestion can leave a false goal such as `1 < 1`.
3. The heuristics choose which terms the search tries. The term that it keeps goes through the kernel like each other term, so a wrong term is rejected. A proof found by `exact?` is as reliable as a proof that you typed.
:::

::: answer chk:srch-pattern
1. The query `Real.sqrt (?x ^ 2) = |?x|` finds `Real.sqrt_sq_eq_abs`, the one match among 8 declarations with these constants (on 2026-12-15).
2. Yes, it can. Each `_` is a hole of its own, so the pattern also matches $\ln a \le b - 1$ with $a \ne b$. The two holes `?x` must take the same term. On 2026-12-15 both queries found the same single lemma, because Mathlib has no lemma of the wider form.
3. The service runs a newer Mathlib than the pin of your project, so the lemma can be new or renamed. Or your file does not import the module of the lemma, which Loogle shows under its name.
:::

::: answer chk:srch-words
1. The engine compares the meaning of the query with informal statements that a language model wrote for each lemma. The name of the lemma takes no part in this comparison.
2. The file opens `namespace Real` before the lemma, so the lemma gets the prefix `Real.` in its full name. The documentation shows full names.
3. The tactics `exact?`, `apply?` and `rw?` in your editor, and a `grep` on the source of Mathlib in the folder `.lake/packages/mathlib` of your project. Both run on your machine.
:::

::: answer chk:srch-missing
1. The identity uses only the powers of one element $x$, and these commute in each ring. So the mathematics does not need the commutative law. The proof does: `nlinarith` works only in commutative rings, and with `[Ring α]` it fails at the pin with `linarith failed to find a contradiction`. A version for `Ring` needs a proof by hand.
2. By the conventions the name is `sq_add_one_pos`. At the pin, `#check sq_add_one_pos` gives `Unknown identifier`, and on 2026-12-15 the Loogle query `⊢ 0 < _ ^ 2 + 1` found no match among 447 declarations. The tactic `positivity` proves the fact.
3. The files that define `nlinarith` import the low files of order and of rings. If a low file imported `nlinarith`, the import graph would have a cycle, and Lean rejects a cycle.
:::

::: answer chk:srch-worked
1. Unification does not do algebra. In `Real.log ?y < ?y - 1` the left side gives `?y := 1 + x`, and then the right side is the term `1 + x - 1`, which is not the term `x`. In the second goal the right side is `1 + x - 1` as written, so the terms are the same.
2. It uses the hypothesis `h3 : Real.log (1 + x) < 1 + x - 1`. It treats `Real.log (1 + x)` as one unknown, and $1 + x - 1 = x$ is linear arithmetic.
3. It states $\ln(1 + x) \le x$, with `≤` and not `<`. The goal needs the strict inequality. Also, the pin does not have it.
:::

## Solutions

::: solution exr:srch-exact-ten
Each `exact?` printed one line on the server, and these lines replace it.

```lean
example (a b : ℝ) : |a * b| = |a| * |b| := abs_mul a b
example (a : ℝ) : a ≤ |a| := le_abs_self a
example (x : ℝ) : 0 < Real.exp x := Real.exp_pos x
example (a b : ℝ) (h : a < b) : Real.exp a < Real.exp b := Real.exp_lt_exp.mpr h
example (x : ℝ) : 0 ≤ Real.sqrt x := Real.sqrt_nonneg x
example : Real.log 1 = 0 := Real.log_one
example (n : ℕ) : n < n + 1 := lt_add_one n
example (m n : ℕ) : Nat.gcd m n ∣ m := Nat.gcd_dvd_left m n
example (s t : Finset ℕ) (h : s ⊆ t) : s.card ≤ t.card := Finset.card_le_card h
example (a b : ℝ) : min a b ≤ a := Std.min_le_left
```

The answer to (j) is in the namespace `Std` of the core library, not in Mathlib. The search tries all the imported names.
:::

::: solution exr:srch-loogle-five
On 2026-12-15 the service gave these answers.

| Fact | Query | First step | Name |
| --- | --- | --- | --- |
| (a) | `Real.exp (_ + _) = _` | 40 | `Real.exp_add` |
| (b) | `Real.log ?a < Real.log ?b ↔ _` | 25 | `Real.log_lt_log_iff` |
| (c) | `Nat.Prime ?p → ?p ∣ _ * _ → _` | 35 | `Nat.Prime.dvd_or_dvd` |
| (d) | `|?a - ?b| = |?b - ?a|` | 118 | `abs_sub_comm` |
| (e) | `?a ∣ ?b → 0 < ?b → ?a ≤ ?b` | 60 | `Nat.le_of_dvd`, `Int.le_of_dvd` |

In (b) the lemma has the hypotheses $0 < x$ and $0 < y$, and the pattern does not mention them. In (e) the pattern finds the lemma also when the hypotheses come in another order, since Loogle matches a hypothesis anywhere in the statement.
:::

::: solution exr:srch-guess-family
```lean
#check Real.add_one_lt_exp
#check Real.exp_pos
#check Real.exp_le_exp
#check Real.exp_lt_exp
```

```text
Real.add_one_lt_exp {x : ℝ} (hx : x ≠ 0) : x + 1 < Real.exp x
Real.exp_pos (x : ℝ) : 0 < Real.exp x
Real.exp_le_exp {x y : ℝ} : Real.exp x ≤ Real.exp y ↔ x ≤ y
Real.exp_lt_exp {x y : ℝ} : Real.exp x < Real.exp y ↔ x < y
```

In (a) the strict form adds `lt` and keeps the hypothesis out of the name. In (c) and (d) the `↔` has the name of its left side.
:::

::: solution exr:srch-rw-choose
On the server, `rw?` printed this:

```text
Try this:
  [apply] rw [NonUnitalNormedCommRing.mul_comm]
  -- no goals
```

The lemma is the commutative law for normed rings. It applies because $\mathbb{R}$ is such a ring, but norms have nothing to do with the goal. The general law `mul_comm` does the same rewrite:

```lean
example (a b c : ℝ) : (a + b) * c = c * (a + b) := by rw [mul_comm]
```

The rewrite turns the left side into `c * (a + b)`, and `rw` then closes the goal by `rfl`.
:::

::: solution exr:srch-f1-steps
The search `exact?` finds four of the five lemmas. On the second goal it fails, since the fact needs one step of arithmetic after `Nat.factorial_pos`.

```lean
open Nat

example (n : ℕ) : 0 < n ! := factorial_pos n
example (n : ℕ) : n ! + 1 ≠ 1 := by have := factorial_pos n; omega
example (m : ℕ) (h : m ≠ 1) : (Nat.minFac m).Prime := Nat.minFac_prime h
example (m : ℕ) : Nat.minFac m ∣ m := Nat.minFac_dvd m
example (p n : ℕ) (hp : 0 < p) (h : p ≤ n) : p ∣ n ! := dvd_factorial hp h
```

For the third goal `exact?` printed `Nat.minFac_prime_iff.mpr h`. The name `Nat.minFac_prime` follows from the conventions and is shorter.
:::

::: solution exr:srch-missing-style
At the pin, `exact?` on the goal reports that it could not close it. On 2026-12-15 the Loogle query `⊢ 0 < _ ^ 2 + _ + 1` found no match among 447 declarations. The sum of squares is $2(x^2 + x + 1) = (x + 1)^2 + x^2 + 1$, and `nlinarith` finds it from the two hints.

```lean
example (x : ℝ) : 0 < x ^ 2 + x + 1 := by
  nlinarith [sq_nonneg (x + 1), sq_nonneg x]

namespace F4

/-- In a strictly ordered commutative ring, `x ^ 2 + x + 1` is positive. -/
theorem sq_add_self_add_one_pos {α : Type*} [CommRing α] [LinearOrder α]
    [IsStrictOrderedRing α] (x : α) : 0 < x ^ 2 + x + 1 := by
  nlinarith [sq_nonneg (x + 1), sq_nonneg x]

end F4
```

The name reads the conclusion from left to right, as for `F4.sq_sub_self_add_one_pos` of Section 6.5.
:::

::: solution exr:srch-apply-read
The first ten suggestions on the server leave these goals, with `a < b`:

| | Suggestion | Goals left | True? |
| --- | --- | --- | --- |
| 1 | `Nat.add_lt_add` | `a ^ 2 < b ^ 2`, `1 < 1` | no |
| 2 | `Nat.add_lt_add_right` | `a ^ 2 < b ^ 2` | yes |
| 3 | `Nat.add_lt_add_iff_right.mpr` | `a ^ 2 < b ^ 2` | yes |
| 4 | `Nat.add_lt_add_of_lt_of_le` | `a ^ 2 < b ^ 2`, `1 ≤ 1` | yes |
| 5 | `Nat.add_lt_add_of_le_of_lt` | `a ^ 2 ≤ b ^ 2`, `1 < 1` | no |
| 6 | `Nat.add_lt_of_lt_sub` | `a ^ 2 < b ^ 2 + 1 - 1` | yes |
| 7 | `Nat.add_lt_of_lt_sub'` | `1 < b ^ 2 + 1 - a ^ 2` | yes |
| 8 | `Nat.lt_sub_iff_add_lt.mp` | `a ^ 2 < b ^ 2 + 1 - 1` | yes |
| 9 | `Nat.add_lt_iff_lt_sub_right.mpr` | `a ^ 2 < b ^ 2 + 1 - 1` | yes |
| 10 | `Nat.lt_sub_iff_add_lt'.mp` | `1 < b ^ 2 + 1 - a ^ 2` | yes |

Suggestions 1 and 5 leave the false goal `1 < 1`. Suggestion 2 leaves the easiest true goal.

```lean
example (a b : ℕ) (h : a < b) : a ^ 2 + 1 < b ^ 2 + 1 := by
  refine Nat.add_lt_add_right ?_ 1
  exact Nat.pow_lt_pow_left h two_ne_zero
```
:::

::: solution exr:srch-worked-exp
With $1 + x > 0$ in the context and the hypothesis $1 + x < e^x$, `exact?` printed `exact (Real.log_lt_iff_lt_exp h1).mpr h`. The lemma states $\ln a < b \leftrightarrow a < e^b$ for $a > 0$.

```lean
example {x : ℝ} (hx : -1 < x) (h0 : x ≠ 0) : Real.log (1 + x) < x := by
  have h1 : 0 < 1 + x := by linarith
  have h := Real.add_one_lt_exp h0
  exact (Real.log_lt_iff_lt_exp h1).mpr (by linarith)
```

The proof has three steps, against five in Section 6.6, because $x \ne 0$ is already the hypothesis of `Real.add_one_lt_exp`. The `linarith` turns $x + 1 < e^x$ into $1 + x < e^x$.
:::

::: solution exr:srch-unify
(a) `?a := a`, `?b := b`, `?c := c`.

(b) `?a := x`.

(c) None. The left side of the goal is a sum and the left side of the conclusion is a product. With the two sides swapped, the goal is `2 * x = x + x`, and `?a := x`.

(d) `?a := x`, `?b := y`.

(e) None. The left sides give `?y := 1 + x`, and then `?y - 1` is the term `1 + x - 1`, which is not the term `x`.

The search can close (a), (b) and (d), and (c) with the swap, when the context has the hypotheses that each lemma needs. It cannot close (e).
:::

::: solution exr:srch-words-translate
```lean
example {α β γ : Type*} (f : β → γ) (g : α → β) (hf : Function.Injective f)
    (hg : Function.Injective g) : Function.Injective (f ∘ g) :=
  Function.Injective.comp hf hg
example (p m n : ℕ) (hp : p.Prime) : p ∣ m * n ↔ p ∣ m ∨ p ∣ n :=
  Nat.Prime.dvd_mul hp
example (x : ℝ) : Real.sqrt (x ^ 2) = |x| := Real.sqrt_sq_eq_abs x
example (f g : ℝ → ℝ) (hf : Continuous f) (hg : Continuous g) :
    Continuous (fun x => f x + g x) :=
  Continuous.fun_add hf hg
```

All four names came from `exact?`. In (d) the form `fun x => f x + g x` gives the name `Continuous.fun_add`. The lemma `Continuous.add` states the same fact for `f + g`.
:::

::: solution exr:srch-a1-fact
The first query, `Function.Injective ⇑?f ↔ Function.Surjective ⇑?f`, gave the error `cannot coerce to function ?f`: the pattern does not say what `?f` is. The query by constants, `LinearMap, Function.Injective, Function.Surjective, FiniteDimensional`, found 10 declarations on 2026-12-15, and the second of them is the fact. The search `exact?` on the statement found the same lemma.

```lean
example {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (f : V →ₗ[K] V) : Function.Injective f ↔ Function.Surjective f :=
  LinearMap.injective_iff_surjective
```

The lemma asks only for a division ring `K`, so it is more general than the statement of A1.
:::

::: solution exr:srch-time-imports
The command `#f4time` below measures the time of one command inside the process. We put it in a file with three searches, once with each import.

```text
import Mathlib.Order.Basic
open Lean Elab Command in
elab "#f4time " c:command : command => do
  let t0 ← IO.monoMsNow
  elabCommand c
  let t1 ← IO.monoMsNow
  logInfo m!"{t1 - t0} ms"

#f4time example (a b c : ℕ) (h : a ≤ b) : a + c ≤ b + c := by exact?
#f4time example (a b : ℕ) (h : a < b) : a ≤ b := by exact?
#f4time example (a b : ℕ) : a + b = b + a := by exact?
```

On the server, under load, the three searches took these times:

| Import | First search | Second | Third |
| --- | --- | --- | --- |
| `Mathlib.Order.Basic` | 4.7 s | 0.08 s | 0.15 s |
| `Mathlib` | 120.9 s | 0.37 s | 2.6 s |

The first search builds the tree of step 1 from all the imported declarations, and a reference global to the process keeps it. The later searches use the same tree, so they pay only for the steps 2 and 3. The third search of the second file costs more than the second. A likely cause is that many lemmas of Mathlib have a conclusion of the form `_ + _ = _ + _`, and the search tests each of them, also with the two sides swapped.
:::

::: solution exr:srch-generalize
The search on $\mathbb{R}$ printed `two_mul_le_add_sq a b`. The proof needs only $(a - b)^2 \ge 0$ and the ring laws, so it works in a strictly ordered commutative ring.

```lean
theorem F4.two_mul_le_add_sq {α : Type*} [CommRing α] [LinearOrder α]
    [IsStrictOrderedRing α] (a b : α) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  nlinarith [sq_nonneg (a - b)]

#check two_mul_le_add_sq
```

```text
two_mul_le_add_sq.{u} {R : Type u} [CommSemiring R] [LinearOrder R] [ExistsAddOfLE R] [MulPosStrictMono R]
  [AddLeftReflectLE R] [AddLeftMono R] (a b : R) : 2 * a * b ≤ a ^ 2 + b ^ 2
```

Mathlib has the lemma under the same name, without the prefix `F4`. Its classes are weaker than ours: a commutative semiring, so with no negation, and a few order classes. So it also holds in $\mathbb{N}$, where our proof fails, since $a - b$ is not the difference there. The proof of Mathlib cannot use $(a - b)^2$. A general version costs more work, and this is why the library states it once, for all these types.
:::

::: solution exr:srch-discrimination-tree
The search opens the type of each imported declaration with `forallTelescope`, so that the hypotheses become local variables, and keeps only the conclusion. The function `InitEntry.fromExpr` turns the conclusion into a list of labels: the head constant with its number of arguments, then the labels of the arguments in order. Each variable or unknown becomes the label `*`, which matches each term. The tree is lazy: it is built in tasks of 6500 declarations when the first search needs it, and a reference global to the process keeps it for later searches.

A lemma whose conclusion is only `?p` has the single label `*`, and an equation with three unknowns has the labels `Eq * * *`. Such a lemma would be a candidate for every goal. The source drops these two forms from the tree. It keeps them in a separate list and tries them only when the first pass finds nothing.

A lemma whose conclusion is an `↔` goes into the tree three times. It goes in once as it is, for goals that are an `↔`, and once with each of `Iff.mp` and `Iff.mpr`, for goals that are one side of it. The answer then shows `.mp` or `.mpr`, as in `Real.exp_lt_exp.mpr h` of @exr:srch-exact-ten. The search also leaves out deprecated names and the names of metaprogramming.
:::

::: solution exr:srch-history
The paper says that variants of `tidy` and `simp` in Lean 3 could list the script and the lemmas that they used. The trace is faster and less fragile than the search, so the call could replace itself in the file [@mathlib2020].

In Lean 4 this is the rule for all search tactics. The tactic `exact?` prints one `exact` line, and `apply?` prints a `refine` line with the goals that remain. The tactic `simp?` prints a `simp only` call with the list of lemmas it used:

```lean
example (a b : ℝ) : (a + b) * 0 + a = a := by simp?
```

```text
Try this:
  [apply] simp only [mul_zero, zero_add]
```

The gain is the same as in Lean 3: the printed line costs little to check, and it does not depend on the search. A later change of the library cannot make the search pick another lemma in your file. The limit is that the line is tied to the names of the library. When a lemma is renamed or deprecated, the line breaks, while the call `simp` might still work. Also, a `simp only` list can be long and hard to read. Mathlib keeps `simp` without a list as the last step of a proof, and asks for `simp only` elsewhere, so that a change of the set of simp lemmas breaks fewer proofs.
:::
