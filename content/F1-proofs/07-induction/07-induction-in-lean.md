---
title: Induction in Lean
---

This section does two proofs of the chapter in Lean: the Gauss sum and the sum of the odd numbers. As in @sec:functions-in-lean, you do not need to run Lean to read it. The aim is that you see the base case and the inductive step in a form that a machine checks. You also learn the shape of the two goals that Lean gives you.

## The natural numbers in Lean

Lean defines the natural numbers as in @def:natural-numbers, by the zero and the successor:

```lean
inductive Nat where
  | zero : Nat
  | succ (n : Nat) : Nat
```

This says: a natural number is either `zero`, or `succ n` for a natural number `n`, and there are no others. Lean writes `ℕ` for `Nat`, `0` for `zero` and `n + 1` for `succ n`. The words "there are no others" are the induction axiom. From this definition Lean makes a principle of induction, `Nat.rec`, by itself, and it accepts definitions by recursion on `ℕ`.

## A sum defined by recursion

Here is the sum $0 + 1 + \dots + n$, defined by recursion as in @def:sum-notation:

```lean
def sumTo : ℕ → ℕ
  | 0 => 0
  | n + 1 => sumTo n + (n + 1)

#eval sumTo 100   -- 5050
```

The two lines with `|` are the two equations of the recursion: the value at 0, and the value at $n + 1$ from the value at $n$. Lean checks that each call of `sumTo` on the right is at a smaller number, so the definition fixes one function, as @prop:recursion-unique says. The command `#eval` computes the value 5050 of the story of @sec:induction-proofs.

## The tactic induction

Now the Gauss sum, @prop:gauss-sum, for this function. We state it without the division, as $2 \cdot \operatorname{sumTo}(n) = n(n + 1)$, since division in `ℕ` rounds down:

```lean
theorem two_mul_sumTo (n : ℕ) : 2 * sumTo n = n * (n + 1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    rw [sumTo, mul_add, ih]
    ring
```

The tactic `induction n` applies @thm:induction to the goal. It leaves two goals, one for each line of the definition of `ℕ`.

- The goal `zero` is the base case: `2 * sumTo 0 = 0 * (0 + 1)`. Both sides compute to 0, and `rfl` (for "reflexivity") checks that they are equal by computing them.
- The goal `succ k ih` is the inductive step. Lean gives it a number `k` and the induction hypothesis `ih : 2 * sumTo k = k * (k + 1)`. The goal is `2 * sumTo (k + 1) = (k + 1) * (k + 1 + 1)`.

The names `k` and `ih` after `succ` are our choice. They play the part of "let $k \in \mathbb{N}$, and assume $P(k)$" in the template of @sec:induction-proofs.

In the inductive step, `rw [sumTo]` rewrites `sumTo (k + 1)` by the second equation of the definition, so the goal becomes `2 * (sumTo k + (k + 1)) = ...`. Then `mul_add` multiplies out the bracket, to `2 * sumTo k + 2 * (k + 1)`. Now `rw [ih]` uses the induction hypothesis, and replaces `2 * sumTo k` by `k * (k + 1)`. What is left is the equation
$$ k(k + 1) + 2(k + 1) = (k + 1)(k + 2) , $$
which is school algebra. The tactic `ring` proves equations that follow from the rules of a commutative ring, and it closes the goal. This is the chain of steps of the proof of @prop:gauss-sum. The sum up to $k + 1$ is the sum up to $k$ plus one term, the hypothesis replaces the sum up to $k$, and algebra does the rest.

## Sums in Mathlib

Mathlib writes the sum $\sum_{i=0}^{n-1} f(i)$ as `∑ i ∈ Finset.range n, f i`. Here `Finset.range n` is the finite set $\{0, 1, \dots, n - 1\}$, with $n$ elements. The lemma `Finset.sum_range_succ` is the recursive rule of @def:sum-notation:
$$ \sum_{i=0}^{n} f(i) = \left( \sum_{i=0}^{n-1} f(i) \right) + f(n) . $$
With it, the proof of the Gauss sum for the Mathlib sum has the same shape:

```lean
theorem gauss_sum (n : ℕ) :
    2 * (∑ i ∈ Finset.range (n + 1), i) = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    ring
```

The base case is now `2 * (∑ i ∈ Finset.range 1, i) = 0 * (0 + 1)`, and the tactic `simp` simplifies both sides to 0. The sum of the odd numbers, @ex:ind-odd-sum, is the same proof with a different term:

```lean
theorem odd_sum (n : ℕ) :
    ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

Here the sum has $n$ terms, $1 + 3 + \dots + (2n - 1)$, so the statement needs no shift by one. In the inductive step, after the two rewrites the goal is $k^2 + (2k + 1) = (k + 1)^2$, and `ring` proves it.

Mathlib has many of the results of this chapter under their own names. The Gauss sum is `Finset.sum_range_id_mul_two`, in the form $(\sum_{i < n} i) \cdot 2 = n(n - 1)$; the geometric sum @prop:finite-geometric-sum is `geom_sum_eq`; the binomial theorem is `add_pow`. The factorial, the Fibonacci numbers and the binomial coefficients are `Nat.factorial`, `Nat.fib` and `Nat.choose`. Mathlib defines `Nat.choose` by Pascal's rule, as @def:binomial-coefficient does, and Pascal's rule is the lemma `Nat.choose_succ_succ`. Induction from a start $m$, as in @cor:ind-start-at-m, is `Nat.le_induction`, and strong induction is `Nat.strong_induction_on`. The least element of @thm:well-ordering, for a property that some natural number has, is `Nat.find`.

::: check chk:ind-lean
1. What are the two goals that `induction n` leaves for the statement `P n`?
2. In the proof `two_mul_sumTo`, what does the goal say after `rw [sumTo, mul_add, ih]`?
3. Why does the statement of `two_mul_sumTo` use $2 \cdot \operatorname{sumTo}(n)$ and not $\operatorname{sumTo}(n) = n(n + 1)/2$?
:::
