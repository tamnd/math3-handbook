---
title: Ordinals as a quotient of well-orders
---

Mathlib builds the ordinals the way it builds the cardinals, and the way Chapter 3 defined order types (@def:wo-order-type). An ordinal is what isomorphic well-orders have in common.

## The type of a well-order

A well-order on a type `α` is a relation `r` with an instance `IsWellOrder α r`. Its ordinal is `Ordinal.type r`.

::: proposition prop:stl-ordinal-quotient (Ordinals as a quotient)
Two well-orders `r` on `α` and `s` on `β`, with `α` and `β` in `Type u`, have the same ordinal if and only if there is an order isomorphism `r ≃r s`. The type `Ordinal.{u}` is the quotient of the well-orders in `Type u` by order isomorphism, and it lives in `Type (u + 1)`.
:::

::: proof
Isomorphism of well-orders is reflexive, symmetric and transitive, as for equivalences of types. Mathlib defines `Ordinal.{u}` as the quotient by this relation, and `type r` as the class of `r`. Two classes are equal exactly when their well-orders are isomorphic. The quotient is built from all the types of `Type u`, so it lives in `Type (u + 1)`.
:::

::: lean prop:stl-ordinal-quotient
:::

```lean
open Ordinal

example {α : Type} (r : α → α → Prop) [IsWellOrder α r] : Ordinal.{0} := type r
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    type r = type s ↔ Nonempty (r ≃r s) := type_eq
example : type ((· < ·) : ℕ → ℕ → Prop) = ω := type_nat_lt
```

The second example is @prop:stl-ordinal-quotient. The third says that the usual order on $\mathbb{N}$ has the type $\omega$.

## Initial segments

In Chapter 3, each ordinal is the set of the smaller ordinals, and an element $a$ of a well-order gives the order type of the segment below $a$. Mathlib calls this ordinal `typein r a`. The map `enum r` goes the other way: it takes an ordinal below `type r` to the element at that place.

```lean
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (a : α) :
    typein r a < type r := typein_lt_type r a
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (a b : α) :
    typein r a < typein r b ↔ r a b := typein_lt_typein r
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (o : Ordinal) (h : o < type r) :
    typein r (enum r ⟨o, h⟩) = o := typein_enum r h
```

The first example says that a proper initial segment has a smaller type, as in @prop:wo-no-segment-iso. The second says that `typein r` is an embedding of the order `r` into the ordinals, and the third that `enum r` is its inverse.

## The Burali-Forti paradox

In ZFC, the ordinals do not form a set (@thm:wo-burali-forti). In Lean, the ordinals of `Type 0` form a type, `Ordinal.{0}`, but it lives in `Type 1`. The paradox becomes a statement about universes. A type is `Small.{u}` when it is equivalent to some type in `Type u`.

::: proposition prop:stl-not-small (Burali-Forti in Lean)
The type `Ordinal.{u}` is not equivalent to any type in `Type u`.
:::

::: proof
Suppose that `e : Ordinal.{u} ≃ α`, with `α` in `Type u`. Move the order of the ordinals to `α` along `e`. This gives a well-order on `α`, and so an ordinal $o$ in `Ordinal.{u}`, the type of all the ordinals of `Ordinal.{u}`. The ordinals below $o$ form a proper initial segment of this order, and its type is $o$ itself, as in the proof of @thm:wo-burali-forti. So the order is isomorphic to a proper initial segment of itself, which @prop:wo-no-segment-iso forbids.
:::

::: lean prop:stl-not-small
:::

```lean
example : Type 1 := Ordinal.{0}
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
example : Ordinal.univ.{0, 1} = type ((· < ·) : Ordinal.{0} → Ordinal.{0} → Prop) :=
  type_lt_ordinal.symm
example (c : Cardinal.{0}) : Cardinal.lift.{1} c < Cardinal.univ.{0, 1} := Cardinal.lift_lt_univ c
```

The second example is @prop:stl-not-small for $u = 0$. The last two examples look at the order of all of `Ordinal.{0}` from `Type 1`. Its type is an ordinal of `Ordinal.{1}`, called `Ordinal.univ.{0, 1}`. In the same way, the cardinal `Cardinal.univ.{0, 1}` of `Cardinal.{1}` is the cardinal of `Cardinal.{0}`, and each cardinal of `Cardinal.{0}`, lifted to `Cardinal.{1}`, lies below it. The proof of Chapter 3 found a contradiction; Lean finds a larger universe instead.

::: check chk:stl-ordinal
1. What is `type ((· < ·) : Fin 5 → Fin 5 → Prop)`?
2. What does `Small.{0} α` say about a type `α`?
3. In which universe does `Ordinal.univ.{0, 1}` live, and in which `Ordinal.{0}`?
:::
