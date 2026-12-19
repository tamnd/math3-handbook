---
title: Cardinals as a quotient of types
---

In Chapter 6, the cardinal of a set is an initial ordinal (@def:crd-cardinal). Mathlib takes another route, close to Cantor's own idea: a cardinal is what equinumerous types have in common. It groups the types into classes, and the class of a type is its cardinal. @fig:stl-cardinal-quotient shows three of the classes.

::: figure fig:stl-cardinal-quotient {fig=f3-stl-cardinal-quotient width=0.9}
Types grouped into classes by equivalences. The types in one oval have equivalences between them, the dashed lines, so they have the same cardinal. The ovals here are the classes of $2$, $\aleph_0$ and $2^{\aleph_0}$.
:::

## Universes

The types themselves are terms, so they have types too. Lean has a sequence of universes for this.

::: definition def:stl-universe-level (Universe level)
Lean has a universe `Type u` for each **universe level** `u`, where the levels are $0, 1, 2, \dots$ and the variables that stand for them. Each universe is a type in the next one: `Type u : Type (u + 1)`. A type that quantifies over all the types of `Type u` lives in `Type (u + 1)`.
:::

The universe `Type 0`, also written `Type`, holds the types of daily mathematics, as `ℕ`, `ℝ` and `Set ℕ`. The rule that `Type u` is not a member of itself plays the part of the rule of ZFC that the class of all sets is not a set. @fig:stl-universes shows the first three universes.

::: figure fig:stl-universes {fig=f3-stl-universes width=0.85}
The universes `Type 0`, `Type 1` and `Type 2`. The types in colour, `Ordinal.{0}`, `Cardinal.{0}` and `ZFSet.{0}`, are built from all the types of `Type 0`, so they live in `Type 1`.
:::

```lean
universe u v
open Cardinal

example : Type (u + 1) := Type u
example : Type (u + 1) := Cardinal.{u}
example (α : Type u) : Cardinal.{u} := #α
```

## The cardinal of a type

The cardinal of a type `α` is `Cardinal.mk α`, written `#α`.

::: proposition prop:stl-cardinal-quotient (Cardinals as a quotient)
For types `α` and `β` in `Type u`, the relation "there is an equivalence `α ≃ β`" is an equivalence relation, and `Cardinal.{u}` is the quotient of `Type u` by it. So $\#\alpha = \#\beta$ if and only if there is a bijection from `α` to `β`. The type `Cardinal.{u}` lives in `Type (u + 1)`.
:::

::: proof
An equivalence `α ≃ β` is a bijection given with its inverse. The identity is an equivalence, the inverse of an equivalence is one, and two equivalences compose. So the relation is reflexive, symmetric and transitive. Mathlib defines `Cardinal.{u}` as the quotient of `Type u` by this relation, and `#α` as the class of `α`. Two classes are equal exactly when their types are related, which is the claim. The quotient is built from all the types of `Type u`, so it lives in `Type (u + 1)`.
:::

::: lean prop:stl-cardinal-quotient
:::

```lean
example (α β : Type) (e : α ≃ β) : #α = #β := mk_congr e
example (α β : Type) : #α = #β ↔ Nonempty (α ≃ β) := Cardinal.eq
example (n : ℕ) : #(Fin n) = n := mk_fin n
example : #ℕ = ℵ₀ := mk_nat
```

The second example is @prop:stl-cardinal-quotient. The statement `Nonempty (α ≃ β)` says that there is an equivalence, without naming one. The type `Fin n` has the $n$ members $0, \dots, n - 1$, so its cardinal is the natural number $n$, seen as a cardinal.

## Lifting

A cardinal of `Cardinal.{0}` and a cardinal of `Cardinal.{1}` have different types, so Lean cannot compare them directly. The map `Cardinal.lift` moves a cardinal up to a higher universe. It sends `#α` to the cardinal of `ULift α`, a copy of `α` in the higher universe.

```lean
example (α : Type u) : Cardinal.lift.{v} #α = #(ULift.{v} α) := (mk_uLift α).symm
example (α : Type u) (β : Type v) :
    Cardinal.lift.{v} #α = Cardinal.lift.{u} #β ↔ Nonempty (α ≃ β) := lift_mk_eq'
example : Cardinal.lift.{1} ℵ₀ = ℵ₀ := lift_aleph0
```

The second example compares types in two universes: lift both cardinals to a common universe. The third says that $\aleph_0$ is the same in each universe.

## Comparing cardinals

```lean
example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h :=
  Function.Embedding.schroeder_bernstein hf hg
example (α β : Type) : Nonempty (α ↪ β) ∨ Nonempty (β ↪ α) := Function.Embedding.total α β
example (a b : Cardinal) : a ≤ b ∨ b ≤ a := le_total a b
```

Mathlib orders the cardinals by $\#\alpha \le \#\beta$ when there is an injection from `α` to `β`. The first example is the Schröder-Bernstein theorem, so this order is antisymmetric. The second is the comparability of sets, which needs choice (@thm:cho-equivalence). With it, the order on cardinals is total, as the third example says.

::: check chk:stl-cardinal
1. In which universe does `Cardinal.{2}` live?
2. Why can Lean not state `#ℕ = #(ULift.{1} ℕ)` with the two sides as they are?
3. Which theorem of this section uses choice?
:::
