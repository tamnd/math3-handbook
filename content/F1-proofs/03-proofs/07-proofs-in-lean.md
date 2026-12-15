---
title: Proofs in Lean
---

This section writes some proofs of the chapter in Lean. Read the listings slowly, and compare each line with the proof on paper. You do not need to run them now. In Lean, a proof in tactic mode is a list of commands, the tactics, after the word `by`. Each tactic changes what is left to prove.

## The goal and the context

At each point of a proof Lean shows two things: the context, which is the list of objects and hypotheses that you have, and the goal, which is what you must still prove. The goal comes after the sign `⊢`. @fig:pf-lean-goal shows them for the sum of two even integers.

::: figure fig:pf-lean-goal {fig=f1-lean-goal-view width=0.9}
The context and the goal in Lean. (a) After `intro`: two integers, two hypotheses, and the goal `Even (m + n)`. (b) After `rcases` on both hypotheses: the integers $r$ and $s$, and the goal with $m$ and $n$ replaced.
:::

Mathlib, the library of mathematics for Lean, has the words `Even` and `Odd`. It writes `Even n` as "there is an $r$ with $n = r + r$", which is $n = 2r$ in another form. It writes `Odd n` as "there is a $k$ with $n = 2k + 1$", as @def:odd does.

## intro, rcases and exact

Here is @prop:sum-of-odds-even in Lean.

```lean
example : ∀ m n : ℤ, Odd m → Odd n → Even (m + n) := by
  intro m n hm hn
  rcases hm with ⟨k, hk⟩
  rcases hn with ⟨l, hl⟩
  exact ⟨k + l + 1, by omega⟩
```

Line by line:

1. `intro m n hm hn` is "let $m$ and $n$ be integers, and assume that they are odd". It moves the "for all" and the hypotheses of the goal into the context.
2. `rcases hm with ⟨k, hk⟩` takes apart the hypothesis "$m$ is odd". It gives a witness `k` and the fact `hk : m = 2 * k + 1`. This is "by @def:odd there is an integer $k$ with $m = 2k + 1$".
3. The next line does the same for $n$, with the letter `l`. Lean, too, needs two letters (@pit:pf-same-letter).
4. `exact ⟨k + l + 1, by omega⟩` gives the witness $k + l + 1$ for "$m + n$ is even", and a proof of the equation $m + n = (k + l + 1) + (k + l + 1)$. The tactic `omega` proves equations and inequalities of this kind about integers, from the hypotheses `hk` and `hl`.

The word `exact` says: here is a complete proof of the goal. If the proof does not fit the goal, Lean reports an error, and the proof is not accepted.

## apply

The tactic `apply` uses a theorem whose conclusion matches the goal. The goals that remain are the hypotheses of the theorem. In Mathlib, `Odd.mul` says that the product of two odd numbers is odd, as @prop:pf-odd-product does.

```lean
example (n : ℤ) (h : Odd n) : Odd (n * n) := by
  apply Odd.mul
  · exact h
  · exact h
```

After `apply Odd.mul` there are two goals, `Odd n` and `Odd n`, one for each factor. Each dot `·` starts the proof of one goal.

## Cases

The tactic `rcases` also splits an "or" into cases. Mathlib proves @prop:even-or-odd as `Int.even_or_odd`. Here is @prop:pf-consecutive-product, with the two cases of @fig:pf-cases-tree.

```lean
example (n : ℤ) : Even (n * (n + 1)) := by
  rcases Int.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · exact ⟨k * (2 * k + 1), by rw [hk]; ring⟩
  · exact ⟨(2 * k + 1) * (k + 1), by rw [hk]; ring⟩
```

The bar `|` separates the two cases. In the first case `hk : n = k + k`, and in the second case `hk : n = 2 * k + 1`. The tactic `rw [hk]` puts the right side of `hk` in place of $n$, and `ring` proves the equation by the rules of algebra.

## Contrapositive and contradiction

The tactic `by_contra h` starts a proof by contradiction. It adds the negation of the goal to the context as `h`, and the new goal is `False`. Here is the hard direction of @prop:square-even-iff.

```lean
example (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  rw [Int.not_even_iff_odd] at hn
  have h2 : Odd (n ^ 2) := hn.pow
  rw [← Int.not_even_iff_odd] at h2
  exact h2 h
```

The second line turns "$n$ is not even" into "$n$ is odd", as @prop:even-or-odd does on paper. The third line says that the square of an odd number is odd. The fourth line turns this into "$n^2$ is not even", and the last line puts it together with `h`, which says that $n^2$ is even. A statement and its negation together prove `False`.

The theorem of @sec:proof-by-contradiction is in Mathlib as `irrational_sqrt_two`. Its statement is `Irrational √2`, where `Irrational x` means that $x$ is not equal to any rational number. Its proof in Mathlib uses more general facts about prime numbers.

## A counterexample

A counterexample in Lean is a proof of a negation. The goal `¬ ∀ n, ...` means "if this holds for all $n$, then `False`". So we assume the statement, and we apply it to the counterexample.

```lean
example : ¬ ∀ n : ℕ, Nat.Prime (n ^ 2 + n + 41) := by
  intro h
  have h40 := h 40
  norm_num at h40
```

Here `h 40` says that $40^2 + 40 + 41$ is prime. The tactic `norm_num` computes this number, finds the factor 41, and so turns `h40` into `False`. This is @ex:pf-euler-fails in three lines.

::: check chk:pf-lean
1. In the first listing, what are the context and the goal after the line `rcases hn with ⟨l, hl⟩`?
2. In the first listing, change the statement to `Even (m - n)`. Which line must also change, and how?
3. In the listing with `apply`, why are there two goals after `apply Odd.mul`?
:::
