---
title: Cofinality in Lean
---

Mathlib defines the cofinality of an ordinal, regular and strong limit cardinals, and proves König's theorem and its corollaries. This section states the results of the chapter in Mathlib, and ends with a proof of @cor:cof-continuum-not-aleph-omega in five lines. All the listings were checked with Lean 4 and Mathlib.

## Cofinality of an ordinal

```lean
open Cardinal Ordinal

example : Ordinal.cof 0 = 0 := cof_zero
example (α : Ordinal) : (α + 1).cof = 1 := cof_add_one α
example : Ordinal.cof ω = ℵ₀ := cof_omega0
example (α : Ordinal) : α.cof ≤ α.card := cof_le_card α

theorem cof_aleph_omega : (ℵ_ ω).ord.cof = ℵ₀ := by
  rw [ord_aleph, cof_omega isSuccLimit_omega0, cof_omega0]
```

In Mathlib, `Ordinal.cof α` is a cardinal, not an ordinal: it is the least size of a cofinal subset of `α`. That is the same thing as @def:cof-cofinality, by @prop:cof-cof-cof. The four examples give the cofinality of $0$, of a successor and of $\omega$, and the bound $\operatorname{cf} \alpha \le |\alpha|$. In the theorem, `ord_aleph` turns `(ℵ_ ω).ord` into the initial ordinal $\omega_\omega$, and `cof_omega` says that $\operatorname{cf} \omega_\alpha = \operatorname{cf} \alpha$ for a limit $\alpha$. This is @prop:cof-aleph-omega.

## Regular cardinals

```lean
open Cardinal

example : Cardinal.IsRegular ℵ₀ := isRegular_aleph0
example : (ℵ_ 1).IsRegular := isRegular_aleph_one
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : (Order.succ κ).IsRegular :=
  isRegular_succ h
```

`Cardinal.IsRegular κ` says that $\kappa$ is infinite and $\kappa \le \operatorname{cf} \kappa$, as in @def:cof-regular. The third example is @thm:cof-successor-regular: `Order.succ κ` is the least cardinal above $\kappa$, the successor cardinal $\kappa^+$.

## König's theorem

```lean
open Cardinal

example {ι : Type} (κ μ : ι → Cardinal) (h : ∀ i, κ i < μ i) :
    Cardinal.sum κ < Cardinal.prod μ :=
  sum_lt_prod κ μ h

example (κ : Cardinal) : κ < 2 ^ κ := cantor κ
```

The first example is @thm:cof-konig, with `Cardinal.sum` and `Cardinal.prod` the sum and product of a family of cardinals (@def:crd-family-sum). The second is Cantor's theorem, which @prop:cof-cantor-special derives from König's theorem.

## The corollaries

```lean
open Cardinal

example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ < κ ^ κ.ord.cof :=
  lt_power_cof_ord h

example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ < ((2 : Cardinal) ^ κ).ord.cof :=
  lt_cof_ord_power h one_lt_two
```

The first example is @thm:cof-power-cof. Mathlib takes the cofinality of the initial ordinal `κ.ord`, since `cof` is defined on ordinals. The second is @cor:cof-cof-power for $2^\kappa$: the cofinality of $2^\kappa$ is greater than $\kappa$.

## The continuum is not aleph omega

```lean
open Cardinal

theorem continuum_ne_aleph_omega : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ ω := by
  intro h
  have key := lt_cof_ord_power (a := ℵ₀) (b := 2) le_rfl one_lt_two
  rw [h, cof_aleph_omega] at key
  exact lt_irrefl _ key
```

This is @cor:cof-continuum-not-aleph-omega, and the proof is the one of Section 8.4. Suppose $2^{\aleph_0} = \aleph_\omega$. The corollary of König's theorem gives $\aleph_0 < \operatorname{cf} 2^{\aleph_0}$. The rewrite turns the right side into $\operatorname{cf} \aleph_\omega$ and then into $\aleph_0$, by the theorem `cof_aleph_omega` of the first listing. So $\aleph_0 < \aleph_0$, which is false.
