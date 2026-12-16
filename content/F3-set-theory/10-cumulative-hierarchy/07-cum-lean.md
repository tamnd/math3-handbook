---
title: The hierarchy in Lean
---

Mathlib builds the cumulative hierarchy inside its model `ZFSet` of ZFC, which Chapter 11 describes. The stage $V_\alpha$ is `ZFSet.vonNeumann α`, with the notation `V_ α`, and the rank of a set is `ZFSet.rank`. All the listings were checked with Lean 4 and Mathlib.

## Stages

```lean
example : V_ 0 = ∅ := ZFSet.vonNeumann_zero

example (o : Ordinal) : V_ (o + 1) = ZFSet.powerset (V_ o) := ZFSet.vonNeumann_add_one o

example (o : Ordinal) (h : IsSuccPrelimit o) : V_ o = ⋃ a : Set.Iio o, V_ a.1 :=
  ZFSet.vonNeumann_of_isSuccPrelimit h

example (o : Ordinal) : (V_ o).IsTransitive := ZFSet.isTransitive_vonNeumann o

example (a b : Ordinal) (h : a ≤ b) : V_ a ⊆ V_ b := ZFSet.vonNeumann_subset_of_le h
```

The first three examples are the three cases of @eq:cum-stages. Mathlib states the limit case for each `o` with `IsSuccPrelimit o`, which includes $0$. The last two are parts 1 and 2 of @prop:cum-stage-transitive.

## Rank

```lean
example (x : ZFSet) (o : Ordinal) : x ⊆ V_ o ↔ ZFSet.rank x ≤ o := ZFSet.subset_vonNeumann

example (x : ZFSet) (o : Ordinal) : x ∈ V_ o ↔ ZFSet.rank x < o := ZFSet.mem_vonNeumann

example (x : ZFSet) : ∃ o, x ∈ V_ o := ZFSet.exists_mem_vonNeumann x

example (x : ZFSet) : ZFSet.rank (ZFSet.powerset x) = succ (ZFSet.rank x) := ZFSet.rank_powerset x

example (x y : ZFSet) (h : y ∈ x) : ZFSet.rank y < ZFSet.rank x := ZFSet.rank_lt_of_mem h
```

Mathlib defines `ZFSet.rank` by $\in$-recursion, as @prop:cum-rank-properties, part 3. The first example then says that our @def:cum-rank gives the same rank. The second is part 1 of @prop:cum-rank-properties, and the third is @thm:cum-foundation-hierarchy. The fourth example is @exr:cum-rank-powerset.

## Foundation and ∈-induction

```lean
example (x : ZFSet) (h : x ≠ ∅) : ∃ y ∈ x, x ∩ y = ∅ := ZFSet.regularity x h

example (p : ZFSet → Prop) (h : ∀ x, (∀ y ∈ x, p y) → p x) (x : ZFSet) : p x :=
  ZFSet.inductionOn x h

example (x : ZFSet) : x ∉ x := fun h => lt_irrefl _ (ZFSet.rank_lt_of_mem h)
```

`ZFSet.regularity` is the axiom of foundation, a theorem about the model `ZFSet`. `ZFSet.inductionOn` is @thm:cum-epsilon-induction for a predicate `p`. The last example is @ex:cum-no-cycles, proved with the rank in one line.

## Inaccessible cardinals

```lean
example (κ : Cardinal) : κ.IsInaccessible ↔ ℵ₀ < κ ∧ κ.IsRegular ∧ κ.IsStrongLimit :=
  Cardinal.isInaccessible_def

example (κ : Cardinal) (h : κ.IsInaccessible) (μ : Cardinal) (hμ : μ < κ) : 2 ^ μ < κ :=
  h.isStrongLimit.isStrongPrelimit hμ

example (κ : Cardinal.{0}) (h : κ.IsInaccessible) : ZFSet.card (V_ κ.ord) = κ := by
  rw [ZFSet.card_vonNeumann, h.preBeth_ord]

example : Cardinal.IsInaccessible Cardinal.univ.{0, 1} := Cardinal.IsInaccessible.univ
```

The first example is @def:cum-inaccessible. The third computes $|V_\kappa| = \kappa$, as in Section 10.5; `κ.ord` is the initial ordinal of $\kappa$. The last example shows a feature of Lean. The cardinal `Cardinal.univ.{0, 1}` is the size of the type of all cardinals of the universe `Type 0`. It lives in the next universe, and there it is inaccessible. So the universes of Lean play the part of the inaccessible cardinals of Section 10.5. Chapter 11 returns to this point.

The reflection principle is a schema of theorems, one for each formula, and Mathlib does not state it. A statement would need a type of formulas and a definition of truth in `V_ o`, as F2 gives for first-order logic.
