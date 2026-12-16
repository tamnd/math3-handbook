---
title: Well-orders and ordinals in Lean
---

This section shows how Lean and Mathlib state the main results of this chapter. As in F1, you can read it without running Lean, and the text explains each line. All the listings were checked with Lean 4 and Mathlib.

Mathlib works with types where this chapter works with sets, and with a relation `r : α → α → Prop` on a type `α` where we wrote $<$ on $W$. The ordinals of Mathlib are not von Neumann's sets: they are the well-orders up to isomorphism, as in @sec:wo-order-types. Von Neumann's ordinals appear too, inside Mathlib's model of ZFC, at the end of the section.

## Well-orders

The class `IsWellOrder α r` says that `r` is a strict linear order on `α` and is well-founded. A relation is well-founded when each nonempty set has an element with nothing below it. For a linear order this is a least element, so the class says what @def:wo-well-order says.

```lean
example : IsWellOrder ℕ (· < ·) := inferInstance

example : ¬ WellFounded ((· < ·) : ℤ → ℤ → Prop) := by
  intro h
  obtain ⟨m, -, hm⟩ := h.has_min Set.univ ⟨0, trivial⟩
  exact hm (m - 1) trivial (by omega)
```

The first line asks Lean to find the proof that `<` well-orders $\mathbb{N}$, and `inferInstance` finds it in the library. This is the well-ordering principle of F1. The second listing is part 1 of @ex:wo-not-well, in a form with no subset: the whole of $\mathbb{Z}$ has no least element. Suppose `h` says that `<` is well-founded on `ℤ`. The lemma `h.has_min` applied to the set of all integers, which is nonempty as it contains 0, gives an integer `m` and a proof `hm` that no element of the set is below `m`. But `m - 1` is in the set and below `m`, and the tactic `omega` proves `m - 1 < m`. So `hm` gives a contradiction.

## Comparison of well-orders

Mathlib writes an initial segment embedding as `InitialSeg r s`, or `r ≼i s`. It is an increasing injection of `α` into `β` whose image is an initial segment of `β`, which may be all of `β`. So `Nonempty (InitialSeg r s)` is the relation $A \preceq B$ of @sec:wo-comparison. Mathlib proves @thm:wo-comparison through the order on ordinals, and the listing below recovers the theorem from it.

```lean
open Ordinal in
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    Nonempty (InitialSeg r s) ∨ Nonempty (InitialSeg s r) := by
  rcases le_total (type r) (type s) with h | h
  · exact Or.inl (type_le_iff.mp h)
  · exact Or.inr (type_le_iff.mp h)

example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] (f g : InitialSeg r s) : f = g :=
  Subsingleton.elim f g
```

Here `type r` is the ordinal of the well-order `r`, its order type in the sense of @def:wo-order-type. The ordinals are linearly ordered in Mathlib, and `le_total` gives $\operatorname{type}(r) \le \operatorname{type}(s)$ or the reverse. The lemma `type_le_iff` says that $\operatorname{type}(r) \le \operatorname{type}(s)$ holds exactly when there is an initial segment embedding of `r` into `s`. The command `rcases` splits the two cases, and `Or.inl` and `Or.inr` pick the side.

The second example is the uniqueness part of the theorem, which contains @prop:wo-iso-unique. Mathlib proves that the type of initial segment embeddings of `r` into `s` has at most one element. The name for such a type is `Subsingleton`, and `Subsingleton.elim` says that any two of its elements are equal.

## Order types, segments and limits

```lean
open Ordinal in
example : type ((· < ·) : ℕ → ℕ → Prop) = ω := type_nat_lt

open Ordinal in
example {α : Type} (r : α → α → Prop) [IsWellOrder α r] (a : α) :
    typein r a < type r :=
  typein_lt_type r a

open Ordinal in
example (o : Ordinal) : o = 0 ∨ o ∈ Set.range Order.succ ∨ Order.IsSuccLimit o :=
  zero_or_succ_or_isSuccLimit o

open Ordinal in
example : Order.IsSuccLimit ω := isSuccLimit_omega0
```

The first line says that the type of $\mathbb{N}$ is $\omega$, as in @ex:wo-order-types. The function `typein r a` is the order type of the segment below `a`, the ordinal $\operatorname{type}(W_a)$ of @eq:wo-typein, and the second example says that it is below the type of the whole order. Its inverse is `Ordinal.enum r`, which takes an ordinal below `type r` to the element of `α` at that place.

The third example is @prop:wo-three-kinds. An ordinal is `0`, or it is in the range of the successor function `Order.succ`, or it is a limit. Mathlib's name for a limit is `Order.IsSuccLimit`, which it defines for any order: an element that is not minimal and has no element immediately below it. The fourth example says that $\omega$ is a limit, part 1 of @ex:wo-limits.

## Von Neumann ordinals and Burali-Forti

Mathlib has a model of ZFC inside Lean, the type `ZFSet`, and in it `ZFSet.IsOrdinal x` says that `x` is a von Neumann ordinal as in @def:wo-ordinal. The map `Ordinal.toZFSet` sends each ordinal of Mathlib to its von Neumann set.

```lean
example (x y : ZFSet) (hx : x.IsOrdinal) (hy : y ∈ x) : y.IsOrdinal :=
  hx.mem hy

example (x : ZFSet) (hx : x.IsOrdinal) : x.IsTransitive :=
  hx.isTransitive

example (a b : Ordinal) : a.toZFSet ∈ b.toZFSet ↔ a < b :=
  Ordinal.toZFSet_mem_toZFSet_iff

example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
```

The first example is part 1 of @prop:wo-ordinal-elements: an element of an ordinal is an ordinal. The second says that an ordinal is a transitive set. The third says that the order on Mathlib's ordinals is membership between their von Neumann sets, the statement $\alpha < \beta \iff \alpha \in \beta$ of @prop:wo-ordinal-trichotomy.

The last line is the Burali-Forti paradox, @thm:wo-burali-forti. Lean has no proper classes. It has a hierarchy of universes instead: the types of universe 0 play the part of the sets, and `Ordinal.{0}`, the ordinals of the well-orders on such types, is a type of universe 1. `Small.{0} Ordinal.{0}` would say that these ordinals are in bijection with some type of universe 0. The lemma `not_small_ordinal` says that they are not: the ordinals of the sets do not form a set.
