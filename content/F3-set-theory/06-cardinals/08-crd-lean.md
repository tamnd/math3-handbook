---
title: Cardinals in Lean
---

This section shows how Mathlib states the facts of this chapter. As before, you can read it without running Lean, and the text explains each line. All the listings were checked with Lean 4 and Mathlib.

Mathlib does not build cardinals as initial ordinals. Its type `Cardinal` is the type of all types up to equinumerosity, and `#α` is the class of the type `α`. Mathlib then proves that each cardinal is the size of an initial ordinal, with `Cardinal.ord`. So it goes from the classes to the ordinals, the reverse of our order. It writes `ℵ_ o` and `ℶ_ o` for $\aleph_o$ and $\beth_o$, `ℵ₀` for $\aleph_0$, `ω_ o` for the initial ordinal $\omega_o$, and `𝔠` for $\mathfrak{c}$. Each listing opens the namespace `Cardinal`, so that the short names work.

## Sizes and comparison

```lean
open Cardinal in
example (α β : Type) (f : α → β) (hf : Function.Injective f) : #α ≤ #β :=
  mk_le_of_injective hf

example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h :=
  Function.Embedding.schroeder_bernstein hf hg

open Cardinal in
example (a : Cardinal) : a < 2 ^ a := cantor a
```

The first example is half of part 2 of @prop:crd-compare: an injection gives $|A| \le |B|$. The second is the Schröder-Bernstein theorem, @thm:schroeder-bernstein, with two injections in opposite directions and a bijection as the result. The third is Cantor's theorem in the form $\kappa < 2^\kappa$ of @sec:crd-exponentiation. In Lean, the order on `Cardinal` is total, as Mathlib assumes the axiom of choice throughout.

## Hartogs and the alephs

```lean
open Cardinal in
example (α : Type) : ∃ o : Ordinal.{0}, ¬ (o.card ≤ #α) :=
  ⟨(Order.succ #α).ord, by rw [card_ord]; exact not_le.mpr (Order.lt_succ #α)⟩

open Cardinal in
example : ℵ_ 0 = ℵ₀ := aleph_zero

open Cardinal in
example (o₁ o₂ : Ordinal) : ℵ_ o₁ < ℵ_ o₂ ↔ o₁ < o₂ := aleph_lt_aleph

open Cardinal in
example (o : Ordinal) : ℵ_ (o + 1) = Order.succ (ℵ_ o) := (succ_aleph o).symm

open Cardinal Ordinal in
example (o : Ordinal) : (ℵ_ o).ord = ω_ o := ord_aleph o
```

The first example is an ordinal that does not inject into `α`, as in @thm:crd-hartogs. The term `Order.succ #α` is the successor cardinal $|A|^+$, and `.ord` is its initial ordinal. The lemma `card_ord` turns the size of that ordinal back into $|A|^+$, and `Order.lt_succ` says that $|A| < |A|^+$. The proof uses Mathlib's successor cardinal, which Mathlib builds with choice. Our proof of @thm:crd-hartogs uses no choice. The next three examples are @def:crd-aleph and part 1 of @prop:crd-alephs, with the successor case. The last says that the initial ordinal of $\aleph_o$ is $\omega_o$, as in our definition.

## Sums and products

```lean
open Cardinal in
example (α β : Type) : #(α ⊕ β) = #α + #β := by simp

open Cardinal in
example (α β : Type) : #(α × β) = #α * #β := by simp

open Cardinal in
example (c : Cardinal) (h : ℵ₀ ≤ c) : c * c = c := mul_eq_self h

open Cardinal in
example (a b : Cardinal) (ha : ℵ₀ ≤ a) (hb : b ≤ a) : a + b = a := by
  rw [add_eq_max ha, max_eq_left hb]

open Cardinal in
example (a b : Cardinal) (ha : ℵ₀ ≤ a) (hb : ℵ₀ ≤ b) : a * b = max a b := mul_eq_max ha hb
```

The type `α ⊕ β` holds a copy of `α` and a copy of `β`, so the first example is @def:crd-sum. The second is @def:crd-product. The tactic `simp` finds the Mathlib lemmas `mk_sum` and `mk_prod`. The third example, `mul_eq_self`, is @thm:crd-hessenberg. The last two are @prop:crd-max. The lemma `add_eq_max` gives $a + b = \max(a, b)$, and `max_eq_left` turns $\max(a, b)$ into $a$ when $b \le a$.

## Powers and the continuum

```lean
open Cardinal in
example (α β : Type) : #α ^ #β = #(β → α) := power_def α β

open Cardinal in
example (α : Type) : #(Set α) = 2 ^ #α := mk_set

open Cardinal in
example (a b c : Cardinal) : a ^ (b + c) = a ^ b * a ^ c := power_add a b c

open Cardinal in
example (a b c : Cardinal) : a ^ (b * c) = (a ^ b) ^ c := power_mul

open Cardinal in
example : #ℝ = 𝔠 := mk_real

open Cardinal in
example : ℵ₀ ^ ℵ₀ = 𝔠 := by
  rw [power_self_eq le_rfl]; rfl
```

The first example is @def:crd-power, with the functions from `β` to `α`. The second is $|\mathcal{P}(A)| = 2^{|A|}$, as `Set α` is the type of the subsets of `α`. The next two are parts 1 and 2 of @prop:crd-power-laws. The last two are @prop:crd-continuum. The lemma `power_self_eq` says that $\kappa^\kappa = 2^\kappa$ for infinite $\kappa$. The goal becomes $2^{\aleph_0} = \mathfrak{c}$, which holds by the definition of `𝔠`, so `rfl` closes it.

## Unions and the beth numbers

```lean
open Cardinal in
example {α ι : Type} (f : ι → Set α) : #(⋃ i, f i) ≤ #ι * ⨆ i, #(f i) := mk_iUnion_le f

open Cardinal in
example : ℶ_ 0 = ℵ₀ := beth_zero

open Cardinal in
example (o : Ordinal) : ℶ_ (o + 1) = 2 ^ ℶ_ o := beth_add_one o

open Cardinal in
example : ℶ_ 1 = 𝔠 := by
  rw [← zero_add (1 : Ordinal), beth_add_one, beth_zero, two_power_aleph0]
```

The first example is @thm:crd-union-bound, with `⨆ i, #(f i)` for the supremum of the sizes. The next two are cases 1 and 2 of @def:crd-beth. In the last, `rw` writes $1$ as $0 + 1$, applies the two cases, and ends with `two_power_aleph0`, which says that $2^{\aleph_0} = \mathfrak{c}$. Mathlib has no lemma for $|C(\mathbb{R})| = \mathfrak{c}$, @prop:crd-continuous-functions, and we give no listing for it.
