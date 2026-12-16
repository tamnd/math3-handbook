---
title: Choice in Lean
---

In ZFC, choice is one axiom among the others (@def:zfc-choice). In Lean, it is one of three axioms that Mathlib adds to the type theory, and most of Mathlib uses it.

## The axiom

The axiom `Classical.choice` takes a proof that a type is not empty and returns a member of the type.

```lean
noncomputable example (α : Sort _) (h : Nonempty α) : α := Classical.choice h
example (p : Prop) : p ∨ ¬ p := Classical.em p

noncomputable def pick (s : Set ℕ) (h : s.Nonempty) : ℕ := h.some
example (s : Set ℕ) (h : s.Nonempty) : pick s h ∈ s := h.some_mem
```

A proof of `Nonempty α` says that `α` has a member, but it does not name one. The axiom names one anyway, and this is the content of choice. The second example is the law of excluded middle. The core library of Lean proves it from choice, with Diaconescu's argument, so classical logic in Lean comes from choice.

A definition that uses choice cannot be computed, and Lean asks you to mark it `noncomputable`, as for the first example and for `pick`. The function `pick` returns some member of a nonempty set of naturals, and the last example says that the value is in the set. Lean cannot evaluate `pick`, but it can prove facts about it.

## The three axioms

The command `#print axioms` lists the axioms that a theorem uses, through all the lemmas that its proof calls.

```lean
theorem two_ne_three : (2 : ℕ) ≠ 3 := by decide
#print axioms two_ne_three

theorem em_example (p : Prop) : p ∨ ¬ p := Classical.em p
#print axioms em_example
```

For `two_ne_three`, Lean answers that the theorem depends on no axioms: `decide` computes the answer. For `em_example`, it lists `propext`, `Classical.choice` and `Quot.sound`. These are the three axioms of Mathlib. The first says that equivalent statements are equal. The third says that related members have the same class in a quotient, and from it Lean proves that functions with equal values are equal. The quotients of Sections 11.2, 11.3 and 11.5 rest on it.

## Zorn's lemma

```lean
example {α : Type} (S : Set (Set α))
    (h : ∀ c ⊆ S, IsChain (· ⊆ ·) c → ∃ ub ∈ S, ∀ s ∈ c, s ⊆ ub) :
    ∃ m, Maximal (· ∈ S) m :=
  zorn_subset S h
#print axioms Function.Embedding.total
```

The first example is Zorn's lemma for families of sets (@thm:cho-zorn). Chapter 7 proved that choice, Zorn's lemma and the well-ordering theorem are equivalent over ZF (@thm:cho-equivalence). Mathlib assumes choice, so it proves the other two and does not state the equivalence. The last line shows that the comparability of types, from Section 11.2, uses all three axioms.

::: check chk:stl-choice
1. Why must the definition of `pick` be marked `noncomputable`?
2. Name the three axioms that `#print axioms` shows for most theorems of Mathlib.
3. Does a proof by `decide` of a statement about natural numbers use choice?
:::
