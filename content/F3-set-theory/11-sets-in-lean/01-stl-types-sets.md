---
title: Types and sets
---

In ZFC, everything is a set, and each two sets $x$ and $y$ give a statement $x \in y$. Lean works another way. Each term has one type, and a statement about a term must fit its type. The number `3 : ℕ` and the real number `π : ℝ` are terms of different types, and `3 ∈ π` is not a statement at all. So a type is not a set of ZFC. It is closer to a sort of objects, as "natural number" or "real number" is in daily mathematics.

## Sets as predicates

Lean still needs sets of natural numbers, sets of reals, and so on. Mathlib defines `Set α`, for a type `α`, as a structure with one field: a predicate on `α`, that is, a function from `α` to `Prop`, the type of statements. The constructor `Set.ofPred` makes a set from a predicate `p`, and `x ∈ A` is the statement that the predicate of `A` gives at `x`. @fig:stl-set-as-predicate shows the set of even numbers as such a function.

::: figure fig:stl-set-as-predicate {fig=f3-stl-set-as-predicate width=0.6}
A subset of $\mathbb{N}$ as a function to `Prop`. The set of even numbers sends $n$ to the statement `n % 2 = 0`. The members, in colour, are the numbers whose statement is true.
:::

```lean
example (p : ℕ → Prop) (n : ℕ) : n ∈ Set.ofPred p ↔ p n := Iff.rfl

def evens : Set ℕ := {n | n % 2 = 0}

example : 4 ∈ evens := show 4 % 2 = 0 from rfl

example : 3 ∉ evens := by simp [evens]
```

The first line says that the members of `Set.ofPred p` are the `n` with `p n`; the proof `Iff.rfl` asks Lean to unfold the definitions. The set-builder notation `{n | n % 2 = 0}` is `Set.ofPred` of the predicate that sends `n` to `n % 2 = 0`. So `4 ∈ evens` is the statement `4 % 2 = 0`, and `rfl` proves it by computation. For `3 ∉ evens`, the tactic `simp` unfolds `evens` and computes `3 % 2`.

## The operations

The operations on sets are the operations on statements, one point at a time.

```lean
variable {α : Type} (A B C : Set α) (x : α)

example : x ∈ A ∩ B ↔ x ∈ A ∧ x ∈ B := Iff.rfl
example : x ∈ A ∪ B ↔ x ∈ A ∨ x ∈ B := Iff.rfl
example : x ∈ A \ B ↔ x ∈ A ∧ x ∉ B := Iff.rfl
example : x ∈ Aᶜ ↔ x ∉ A := Iff.rfl
example : A ⊆ B ↔ ∀ y, y ∈ A → y ∈ B := Iff.rfl
```

Each proof is `Iff.rfl`: the two sides are equal by definition. Intersection is "and", union is "or", difference is "and not", and the complement `Aᶜ` is "not". The complement makes sense here, unlike in ZFC, because a set of type `Set α` lives inside the fixed type `α`.

## Extensionality and the power set

```lean
example (h : ∀ y, y ∈ A ↔ y ∈ B) : A = B := Set.ext h
example : A ∈ 𝒫 B ↔ A ⊆ B := Set.mem_powerset_iff A B
example : A ∩ (B ∪ C) = A ∩ B ∪ A ∩ C := Set.inter_union_distrib_left A B C
```

The first example is the axiom of extensionality (@def:zfc-extensionality) for `Set α`. In Lean it is a theorem, `Set.ext`, which follows from two axioms of Lean: functions with equal values are equal, and equivalent statements are equal. The power set `𝒫 B` has the type `Set (Set α)`. The last example is a distributive law, which Mathlib proves once for all types.

## Typed membership

```lean
example : evens ∈ ({evens, Set.univ} : Set (Set ℕ)) := Or.inl rfl
example (s : Set ℕ) : s ∈ (Set.univ : Set (Set ℕ)) := trivial
```

A set of sets of natural numbers has the type `Set (Set ℕ)`, and its members are sets of natural numbers. The types keep the levels apart. A set of type `Set ℕ` contains numbers, and never a set of numbers, so a question such as "is $3 \in 3$?" cannot come up. F1, Chapter 12 proved facts about `Set α` with `intro`, `exact` and `ext`; this section explains what those sets are. The price is that the universal set `Set.univ : Set α` exists for each type `α`, while ZFC has no universal set (@thm:zfc-no-universal-set). The two facts do not conflict: `Set.univ` contains only the terms of `α`.

::: check chk:stl-types-sets
1. What is the type of `{n | n % 3 = 0}`, and what is the statement `6 ∈ {n | n % 3 = 0}` by definition?
2. Why can Lean form the complement `Aᶜ` of a set, while ZFC has no complement of a set?
3. Can you write `evens ∈ evens` in Lean? Say why or why not.
:::
