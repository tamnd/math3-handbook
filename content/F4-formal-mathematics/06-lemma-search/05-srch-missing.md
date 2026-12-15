---
title: When the lemma is not there
---

Mathlib is large, but it does not have every fact. A search that fails can mean that the lemma is there in another form, or that it is not there at all. This section treats the second case with one example: prove the fact, make it general, give it a name, and put it in its place.

## A fact that is missing

A proof about the polynomial $x^2 - x + 1$ needs the fact that it is positive for each real $x$. The searches of the previous sections all fail.

```text
example (x : ℝ) : 0 < x ^ 2 - x + 1 := by exact?
```

```text
error: `exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

On Loogle, the query `⊢ 0 < _ ^ 2 - _ + 1` found none of the 143 declarations that use these constants, and `⊢ 0 < ?x * ?x - ?x + 1` found none of 200. The fact is too special to be a lemma of Mathlib. Mathlib has the general facts from which it follows, and expects you to combine them.

## Prove it

First find a proof on paper. The polynomial is a sum of squares plus a positive number:
$$
2(x^2 - x + 1) = (x - 1)^2 + x^2 + 1 .
$$
Both squares are not negative, so the right side is at least $1$. In Lean, the tactic `nlinarith` of Chapter 7 multiplies and adds hypotheses to find such a sum. The hints in the brackets are the two squares:

```lean
example (x : ℝ) : 0 < x ^ 2 - x + 1 := by
  nlinarith [sq_nonneg (x - 1), sq_nonneg x]
```

This closes the goal. If the fact is needed only once, the proof can stay a `have` inside the larger proof, as F1 advised. If it is needed again, make it a lemma.

## Make it general

Before you state the lemma, ask which properties of $\mathbb{R}$ the proof used. The identity is true in each commutative ring. The rest needs an order in which squares are not negative and $0 < 1$. So the fact holds in each commutative ring with a strict order that respects the operations, which in Mathlib is the class `IsStrictOrderedRing` on top of `CommRing` and `LinearOrder` (Chapter 4). @fig:srch-generalize shows the special fact and the general one.

```lean
theorem F4.sq_sub_self_add_one_pos {α : Type*} [CommRing α] [LinearOrder α]
    [IsStrictOrderedRing α] (x : α) : 0 < x ^ 2 - x + 1 := by
  nlinarith [sq_nonneg (x - 1), sq_nonneg x]

example (x : ℝ) : 0 < x ^ 2 - x + 1 := F4.sq_sub_self_add_one_pos x
example (n : ℤ) : 0 < n ^ 2 - n + 1 := F4.sq_sub_self_add_one_pos n
example (q : ℚ) : 0 < q ^ 2 - q + 1 := F4.sq_sub_self_add_one_pos q
```

::: figure fig:srch-generalize {fig=f4-srch-generalize width=0.9}
A special fact and the general lemma that gives it. The proof of the special fact uses only the laws of a commutative ring and an order in which squares are not negative, so the lemma is stated for each type $\alpha$ with these classes. Instances for $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ then give the fact for each of them at no cost.
:::

The general lemma costs nothing more to prove, and it gives the fact for the integers and the rationals too. This is the rule of Section 5.6: state each fact once, in its most general form. Do not go further than the proof allows. The fact is false in $\mathbb{Z}/3$, where $x = 2$ gives $4 - 2 + 1 = 3 = 0$, and that ring has no order of this class.

## Give it a name

Name the lemma by the conventions of Section 5.5. The conclusion is `0 < x ^ 2 - x + 1`. A conclusion `0 < a` gives the word `pos` at the end, as in `add_pos` and `Real.exp_pos`. The term reads `sq`, `sub`, `self` (the same variable again), `add` and `one`. So the name is `sq_sub_self_add_one_pos`. In your project it goes in your own namespace, here `F4`, so that it cannot clash with a name that Mathlib adds later.

Then search once more with the name. A name that follows the conventions is the name that Mathlib would give, so `#check sq_sub_self_add_one_pos` tells you whether a newer Mathlib has added it. At the pin it reports `Unknown constant`.

## Put it in its place

In a project of your own, put the lemma in a file of lemmas that the main file imports, or above the proof that uses it. Give it a docstring that says what it states.

To add it to Mathlib, find the lowest file where it makes sense, by Section 5.6. The lemma `sq_nonneg` is in `Mathlib.Algebra.Order.Ring.Unbundled.Basic`, so a file near it is the place. A file that low does not import `nlinarith`. So the proof there must use the lemmas themselves, and the reviewers will also ask whether the fact is worth a lemma at all. For a fact this special, the answer is often no, and the proof stays in your project. @exr:srch-missing-style asks you to write such a lemma in full.

::: check chk:srch-missing
1. Why is the lemma stated with `[CommRing α]` and not with `[Ring α]`? Is the commutative law needed by the identity?
2. Give the name by the conventions of the fact $0 < x^2 + 1$, and check whether Mathlib has it.
3. Why must a lemma in a low file of Mathlib be proved without `nlinarith`?
:::
