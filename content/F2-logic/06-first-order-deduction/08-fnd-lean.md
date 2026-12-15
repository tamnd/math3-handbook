---
title: Quantifiers in Lean
---

## The quantifier rules as tactics {#sec:fnd-lean-link link=F4}

This section links the chapter to F4, and the rest of the book does not depend on it. In Lean a statement $\forall x \, P(x)$ about a type `α` is the [[dependent-function-type|dependent function type]] `∀ x : α, P x` (@def:typ-dependent-function-type): a proof is a function that takes an element `x` and returns a proof of `P x`. A proof of `∃ x, P x` is a pair of an element and a proof for it. The rules of this chapter become ways to build such terms, as the rules of Chapter 3 did in its Lean section. The table gives the term (@def:tac-term-proof) and the tactic (@def:tac-tactic-proof) for each rule.

| Rule | Lean term | Lean tactic |
| --- | --- | --- |
| ${\forall}\mathrm{I}$ | `fun x => ...` | `intro x` |
| ${\forall}\mathrm{E}$ | `h t` for `h : ∀ x, P x` | `exact h t`, `specialize h t` |
| ${\exists}\mathrm{I}$ | `⟨t, hp⟩` for `hp : P t` | `exact ⟨t, hp⟩`, `use t` (Mathlib) |
| ${\exists}\mathrm{E}$ | `Exists.elim h fun x hx => ...` | `obtain ⟨x, hx⟩ := h` |
| ${=}\mathrm{I}$ | `rfl` | `rfl` |
| ${=}\mathrm{E}$ | `h ▸ hp` for `h : t = u` | `rw [h]` |

Here are the derivation of @fig:fnd-opening and the derivation of @prop:fnd-exchange, the first as a term and the second as a tactic proof:

```lean
theorem forall_and_left' (α : Type) (P Q : α → Prop) : (∀ x, P x ∧ Q x) → ∀ x, P x :=
  fun h1 x => (h1 x).left

theorem exchange (α : Type) (R : α → α → Prop) : (∃ x, ∀ y, R x y) → ∀ y, ∃ x, R x y := by
  intro h y
  obtain ⟨x, hx⟩ := h
  exact ⟨x, hx y⟩
```

In the first term, `fun h1` is ${\to}\mathrm{I}$ with the label 1, `fun x` is ${\forall}\mathrm{I}$, `h1 x` is ${\forall}\mathrm{E}$ with the term $x$, and `.left` is ${\wedge}\mathrm{E}$. In the second proof, `intro h y` gives ${\to}\mathrm{I}$ and ${\forall}\mathrm{I}$, `obtain` is ${\exists}\mathrm{E}$, `hx y` is ${\forall}\mathrm{E}$, and the pair is ${\exists}\mathrm{I}$. The command `#print axioms` reports that neither proof depends on an axiom.

## Why Lean has no eigenvariable test

Lean checks these proofs without a separate test of the eigenvariable condition, because the condition holds by the way the terms are built. Each term is formed in a context, a list of the variables and hypotheses in scope. The term `fun x => b` adds a new variable `x` to the context of `b`. The hypotheses that were in the context before were formed before `x` existed, so they cannot mention it: an open assumption cannot have $x$ free. If the context already has a variable named `x`, the new one is a different variable with the same name, and Lean shows the old one as `x✝`.

For ${\exists}\mathrm{E}$, the type of `Exists.elim` is `(∃ x, p x) → (∀ a, p a → b) → b`. The goal `b` is fixed before the witness `a` exists, so `b` cannot mention it, which is the condition that $x$ is not free in $\psi$. A tactic proof that tries to let the witness escape fails, because `obtain` introduces the witness only for the rest of the current goal.

## The drinker in Lean

The drinker formula of @prop:fnd-drinker needs two things that the calculus has built in. A Lean type may be empty, and for the empty type the formula is false, so the statement assumes `[Nonempty α]`. The proof is classical, and `Classical.not_forall` is part 1 of @prop:fnd-quantifier-negation for Lean's own logic:

```lean
theorem drinker (α : Type) [Nonempty α] (D : α → Prop) : ∃ x, D x → ∀ y, D y := by
  by_cases h : ∀ y, D y
  · obtain ⟨a⟩ := ‹Nonempty α›
    exact ⟨a, fun _ => h⟩
  · obtain ⟨y, hy⟩ := Classical.not_forall.mp h
    exact ⟨y, fun hd => absurd hd hy⟩
```

The two cases of `by_cases` are the two trees of @fig:fnd-drinker, and `#print axioms drinker` lists `Classical.choice`. These are theorems about Lean's propositions, not about the formulas of this chapter, as in the Lean section of Chapter 3. A proof in Lean that a formula is derivable in our calculus needs the calculus as an inductive definition on formulas, which F4 does not give.
