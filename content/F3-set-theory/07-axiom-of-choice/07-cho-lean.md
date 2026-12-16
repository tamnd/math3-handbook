---
title: Choice in Lean
---

Lean is a different foundation from ZF, and choice enters it in a different way. The logic of Lean has the axiom `Classical.choice`, which takes a proof that a type is nonempty and returns an element of it. Mathlib uses it freely. So in Mathlib each of the statements of @thm:cho-equivalence is a theorem, and the equivalence has no content to state: Mathlib does not prove the equivalence over a theory without choice. This section shows how Mathlib states the facts of this chapter. All the listings were checked with Lean 4 and Mathlib.

## Choice functions and right inverses

```lean
example (ι α : Type) (A : ι → Set α) (h : ∀ i, (A i).Nonempty) :
    ∃ f : ι → α, ∀ i, f i ∈ A i :=
  ⟨fun i => (h i).some, fun i => (h i).some_mem⟩

example (α β : Type) (f : α → β) (hf : Function.Surjective f) :
    ∃ g : β → α, ∀ b, f (g b) = b :=
  ⟨Function.surjInv hf, Function.rightInverse_surjInv hf⟩
```

The first example is part 1 of @prop:cho-forms for a family indexed by `ι`. The term `(h i).some` is an element of `A i`, chosen with `Classical.choice`, and `(h i).some_mem` says that it lies in `A i`. The second is part 3: `Function.surjInv` is a right inverse of a surjection, built from the same axiom.

## Zorn's lemma

```lean
example (α : Type) [PartialOrder α]
    (h : ∀ c : Set α, IsChain (· ≤ ·) c → BddAbove c) :
    ∃ m : α, IsMax m :=
  zorn_le h

example (α : Type) (S : Set (Set α))
    (h : ∀ c ⊆ S, IsChain (· ⊆ ·) c → ∃ ub ∈ S, ∀ s ∈ c, s ⊆ ub) :
    ∃ m, Maximal (· ∈ S) m :=
  zorn_subset S h
```

The first example is @thm:cho-zorn. `IsChain (· ≤ ·) c` says that $c$ is a chain, `BddAbove c` that it has an upper bound, and `IsMax m` that $m$ is maximal. The second is the form for families of sets that Sections 7.4 and 7.5 use. If each chain of members of $S$ has an upper bound in $S$, then $S$ has a maximal member.

## Well-orders and comparability

```lean
example (α : Type) : IsWellOrder α WellOrderingRel := inferInstance

example (α β : Type) : Nonempty (α ↪ β) ∨ Nonempty (β ↪ α) :=
  Function.Embedding.total α β
```

`WellOrderingRel` is a well-order on each type, so the first example is @thm:cho-well-ordering. The second example is part 4 of @thm:cho-equivalence: `α ↪ β` is the type of the injections from `α` to `β`.

## Linear extensions and countable unions

```lean
example (α : Type) (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s :=
  extend_partialOrder r

example (α : Type) (A : ℕ → Set α) (h : ∀ n, (A n).Countable) :
    (⋃ n, A n).Countable :=
  Set.countable_iUnion h
```

The first example is @thm:cho-szpilrajn: `extend_partialOrder` gives a total order `s` that contains `r`, where `r ≤ s` says that each pair of `r` is a pair of `s`. The second is @prop:cho-countable-union. Mathlib proves it with full choice, so it does not show the weaker axiom that the proof needs.
