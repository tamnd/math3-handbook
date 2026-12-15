---
title: Sets as predicates
---

F1, Chapter 4 treated a set as a collection of objects, with the element relation as the basic notion. Lean has no separate notion of a set. A set of natural numbers is a property of natural numbers: it holds of the elements and fails for the others. This section shows how Mathlib builds sets on this idea, and how the identities of F1 become short proofs.

## A set is a predicate on a type

At the pin of this book, Mathlib defines `Set` as a structure with one field:

```lean
#print Set
```

```text
structure Set.{u} (α : Type u) : Type u
number of parameters: 1
fields:
  Set.Mem : α → Prop
constructor:
  Set.ofPred.{u} {α : Type u} (Mem : α → Prop) : Set α
```

::: definition def:sfq-set-as-predicate (Set as a predicate) {lean="none: the structure Set of Mathlib, printed above"}
For a type `α`, a **set as a predicate** on `α` is a term `s : Set α`. It holds one predicate `s.Mem : α → Prop`, and `x ∈ s` means `s.Mem x`. The set-builder term `{x | p x}` is `Set.ofPred p`.
:::

Each set lives in one type. The set of even numbers is a term of `Set ℕ`, and all its elements are natural numbers. There is no set that holds both the number 1 and the set $\{1\}$, as in F1, since `1 : ℕ` and `{1} : Set ℕ` have different types. F3 builds mathematics on sets in the other way, with the element relation as the only basic notion.

@fig:sfq-opening at the start of this chapter draws one set in three ways: as a region of the type, as a predicate, and as a type of its own (Section 8.5).

Older versions of Mathlib, and many texts on Lean, define `Set α` as the function type `α → Prop` itself. Then a set can be applied to an element, and `s x` is the same as `x ∈ s`. At the pin, `s x` is an error:

```text
error: Function expected at
  s
but this term has type
  Set α

Note: Expected a function because this term is being applied to the argument
  x
```

Write `x ∈ s` in place of `s x`. The idea is the same in both versions: a set is a predicate, and to give a set is to give the property of its elements.

## Membership and set-builder notation

Membership in `{x | p x}` is `p x` by definition, so a proof of `p x` is a proof of membership:

```lean
example : (4 : ℕ) ∈ {x : ℕ | Even x} := ⟨2, rfl⟩
example : (4 : ℕ) ∈ {x : ℕ | Even x} := by decide
example (p : ℕ → Prop) (x : ℕ) : (x ∈ {y | p y}) = p x := rfl
```

The first proof uses the definition of `Even 4` as `∃ r, 4 = r + r`. The lemma that turns membership in a set-builder set into the property is `Set.mem_ofPred_eq`. Its old name `Set.mem_setOf_eq` still works at the pin, with a warning that it is deprecated:

```text
warning: `Set.mem_setOf_eq` has been deprecated: Use `Set.mem_ofPred_eq` instead
```

This is the situation of Section 6.6: a tool or a book that uses another version of Mathlib can give a name that differs from the pin. Here the warning names the new lemma.

## Inclusion, union, intersection

The operations of F1 are defined by the logic of their members. Each line below is proved by `Iff.rfl`, so each holds by definition:

```lean
example (α : Type) (s t : Set α) (x : α) : x ∈ s ∪ t ↔ x ∈ s ∨ x ∈ t := Iff.rfl
example (α : Type) (s t : Set α) (x : α) : x ∈ s ∩ t ↔ x ∈ s ∧ x ∈ t := Iff.rfl
example (α : Type) (s : Set α) (x : α) : x ∈ sᶜ ↔ x ∉ s := Iff.rfl
example (α : Type) (s t : Set α) : s ⊆ t ↔ ∀ x, x ∈ s → x ∈ t := Iff.rfl
```

The complement `sᶜ` is taken in the type `α`. In F1 a complement needs a universe set; here the type is the universe. The whole type is `Set.univ : Set α`, and the empty set is `∅`.

To prove `s ⊆ t`, take an element and a proof that it is in `s`:

```lean
example (α : Type) (s t : Set α) : s ∩ t ⊆ s ∪ t := by
  intro x hx
  exact Or.inl hx.1
```

The proof `hx : x ∈ s ∩ t` is a proof of a conjunction, so `hx.1 : x ∈ s`. Then `Or.inl` gives the left side of the disjunction `x ∈ s ∨ x ∈ t`.

## Extensionality and the identities of F1

Two sets are equal when they have the same elements. In Lean this is the lemma `Set.ext`:

```lean
#check @Set.ext
```

```text
@Set.ext : ∀ {α : Type u_1} {a b : Set α}, (∀ (x : α), x ∈ a ↔ x ∈ b) → a = b
```

The tactic `ext x` applies it and introduces `x`. Then the goal is an equivalence about one element, and the logic of Chapter 3 proves it. Here is the distributive law @prop:distributive-sets of F1, proved first by hand:

```lean
example (α : Type) (s t u : Set α) : s ∩ (t ∪ u) = (s ∩ t) ∪ (s ∩ u) := by
  ext x
  constructor
  · rintro ⟨hs, ht | hu⟩
    · exact Or.inl ⟨hs, ht⟩
    · exact Or.inr ⟨hs, hu⟩
  · rintro (⟨hs, ht⟩ | ⟨hs, hu⟩)
    · exact ⟨hs, Or.inl ht⟩
    · exact ⟨hs, Or.inr hu⟩
```

The patterns of `rintro` take the proofs apart: `⟨hs, ht | hu⟩` splits a conjunction and then a disjunction into two cases. The proof follows the proof of F1 line by line. When the logic is routine, the tactics of Chapter 7 do it:

```lean
example (α : Type) (s t u : Set α) : s ∩ (t ∪ u) = (s ∩ t) ∪ (s ∩ u) := by
  ext x
  simp only [Set.mem_inter_iff, Set.mem_union]
  tauto

example (α : Type) (s t : Set α) : (s ∪ t)ᶜ = sᶜ ∩ tᶜ := by
  ext x
  simp
```

The first `simp only` turns the memberships into `∧` and `∨`, and `tauto` proves the statement of propositional logic that is left. The law of De Morgan needs only `simp`. Mathlib has each of these laws as a lemma, for example `Set.inter_union_distrib_left` and `Set.compl_union`, and Chapter 6 shows how to find them.

Why does `Set.ext` hold? A set is a structure with one field, so two sets are equal when their predicates are equal. Two predicates are equal when they are equal at each `x`, and two statements at `x` are equal when they are equivalent. These two steps are the extensionality of functions and of propositions, the topic of Section 8.7. Lean finds that `Set.ext` uses two axioms:

```lean
#print axioms Set.ext
```

```text
'Set.ext' depends on axioms: [propext, Quot.sound]
```

::: check chk:sfq-sets
1. What is the type of `{x : ℕ | x < 5}`, and what is the statement `3 ∈ {x : ℕ | x < 5}` by definition?
2. Why is there no set that holds both `1` and `{1}` in Lean?
3. After `ext x` on a goal `s = t` with `s t : Set α`, what is the new goal?
:::
