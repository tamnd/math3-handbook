---
title: The milestone in Lean
---

The milestone of this volume is the theorem that $2^{\aleph_0} \ne \aleph_\omega$ (@cor:cof-continuum-not-aleph-omega). It rests on two results of earlier chapters: $\kappa \cdot \kappa = \kappa$ for infinite $\kappa$ (@thm:crd-hessenberg), and König's theorem (@thm:cof-konig). Mathlib proves all three.

::: theorem thm:stl-milestone (The milestone in Mathlib)
Mathlib proves the following three theorems.

1. For each infinite cardinal $\kappa$, $\kappa \cdot \kappa = \kappa$.
2. If $\kappa_i < \mu_i$ for each $i \in I$, then $\sum_{i \in I} \kappa_i < \prod_{i \in I} \mu_i$.
3. $2^{\aleph_0} \ne \aleph_\omega$.
:::

::: proof
The listings of this section give the proofs: the first two are the Mathlib theorems `Cardinal.mul_eq_self` and `Cardinal.sum_lt_prod`, and the third is the theorem `continuum_ne_aleph_omega` below.
:::

::: lean thm:stl-milestone
:::

## The product of a cardinal with itself

```lean
open Cardinal Ordinal

example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ * κ = κ := mul_eq_self h
example (a b : Cardinal) (ha : ℵ₀ ≤ a) (hb : ℵ₀ ≤ b) : a * b = max a b := mul_eq_max ha hb
example (a b : Cardinal) (ha : ℵ₀ ≤ a) : a + b = max a b := add_eq_max ha
```

The first example is part 1 of @thm:stl-milestone. Mathlib proves it as Chapter 6 did, with a well-order on pairs, and the other two examples are the corollary of that chapter (@prop:crd-max).

## König's theorem

```lean
example {ι : Type} (κ μ : ι → Cardinal) (h : ∀ i, κ i < μ i) :
    Cardinal.sum κ < Cardinal.prod μ := sum_lt_prod κ μ h
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ < ((2 : Cardinal) ^ κ).ord.cof :=
  lt_cof_ord_power h one_lt_two
```

The first example is part 2 of @thm:stl-milestone. The second is its corollary for powers of two (@cor:cof-cof-power): the cofinality of $2^\kappa$ is greater than $\kappa$. Mathlib takes the cofinality of the initial ordinal `(2 ^ κ).ord`, since `cof` is defined on ordinals.

## The cofinality of aleph omega

```lean
theorem cof_aleph_omega : (ℵ_ ω).ord.cof = ℵ₀ := by
  rw [ord_aleph, cof_omega isSuccLimit_omega0, cof_omega0]
```

This is @prop:cof-aleph-omega. The proof rewrites three times. First, `ord_aleph` turns the initial ordinal of $\aleph_\omega$ into $\omega_\omega$. Next, `cof_omega` says that $\operatorname{cf} \omega_\alpha = \operatorname{cf} \alpha$ for a limit $\alpha$, and `isSuccLimit_omega0` says that $\omega$ is a limit. Last, `cof_omega0` says that $\operatorname{cf} \omega = \aleph_0$.

## The continuum is not aleph omega

```lean
theorem continuum_ne_aleph_omega : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ ω := by
  intro h
  have key := lt_cof_ord_power (a := ℵ₀) (b := 2) le_rfl one_lt_two
  rw [h, cof_aleph_omega] at key
  exact lt_irrefl _ key

#print axioms continuum_ne_aleph_omega
```

This is part 3 of @thm:stl-milestone, and @fig:stl-milestone-proof shows its steps. The proof is the one of Chapter 8, line by line.

::: figure fig:stl-milestone-proof {fig=f3-stl-milestone-proof width=0.75}
The chain of Mathlib lemmas that proves $2^{\aleph_0} \ne \aleph_\omega$. Each arrow is one step of the proof, labelled with the lemma or the assumption that gives it. The last step reaches a contradiction.
:::

1. `intro h` assumes $2^{\aleph_0} = \aleph_\omega$, under the name `h`, and leaves the goal `False`.
2. The line `have key` applies the corollary of König's theorem with $\kappa = \aleph_0$. It gives $\aleph_0 < \operatorname{cf}(2^{\aleph_0})$. The argument `le_rfl` proves $\aleph_0 \le \aleph_0$, and `one_lt_two` proves $1 < 2$.
3. The rewrite with `h` turns $2^{\aleph_0}$ into $\aleph_\omega$, and the rewrite with `cof_aleph_omega` turns $\operatorname{cf}(\aleph_\omega)$ into $\aleph_0$. Now `key` says $\aleph_0 < \aleph_0$.
4. `lt_irrefl` says that no cardinal is less than itself, which closes the goal.

The last line asks which axioms the proof uses. Lean lists `propext`, `Classical.choice` and `Quot.sound`. The proof uses choice, as the proof of Chapter 8 did through König's theorem.

::: check chk:stl-milestone
1. What is the goal after `intro h` in `continuum_ne_aleph_omega`?
2. Which lemma of the proof would change if you replaced $\aleph_\omega$ by $\aleph_{\omega_1}$, and what would the proof need instead?
3. Why does the proof of `cof_aleph_omega` need the fact that $\omega$ is a limit?
:::
