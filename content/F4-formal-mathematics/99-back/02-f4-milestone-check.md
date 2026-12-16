---
title: Milestone check
---

This check tests the milestone of the book: you can formalize a chapter of A1 end to end, from the definitions to the rank-nullity theorem, in the style of math3-lean. It has 15 questions, one or two for each chapter. Do the questions that ask for Lean in a project with Mathlib at the pin of the book, and do the others with a pencil. Most people need about 90 minutes. The answers are in @sec:f4-milestone-answers, and each answer names the sections to read again.

## The language

1. Put the cursor after the line `intro x hx` in a proof of the goal `∀ x : ℕ, x > 0 → x ≠ 0`. Write what the infoview shows. Which tactic writes a `fun` in the proof term?
2. Lean accepts `example (n : ℕ) : n + 0 = n := rfl`, but it rejects `example (n : ℕ) : 0 + n = n := rfl`. Say why.
3. Write the type `¬p` as a function type. Then give a term proof of `p → ¬¬p`, with no tactic.
4. Prove `∀ (p q : Prop), p ∧ q → q ∧ p` twice: once with the tactics `intro`, `obtain` and `exact`, and once as a term.
5. The linear maps `V →ₗ[K] W` of Mathlib are bundled, but `Continuous f` is a property of a function. Say what "bundled" means here, and why Mathlib bundles linear maps. What does the argument `[Module K V]` in square brackets ask Lean to do?

## The library

6. Guess the Mathlib names of the statements `a < b → a ≤ b` and `a + b = b + a`. For `h : a < b`, what does `h.le` stand for, and why does Lean find it?
7. Write a Loogle pattern that finds the statement "the image of a union is the union of the images". Name the lemma that it finds.
8. Name a tactic that closes each goal. Do not use `exact?`.
    1. `(a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2`, with `a b : ℝ`
    2. `n - 1 ≥ 2`, with `n : ℕ` and `h : n ≥ 3`
    3. `x + y < 5`, with `x y : ℝ`, `h1 : x ≤ 2` and `h2 : y < 3`
    4. `Nat.Prime 97`
    5. `0 < x ^ 2 + 1`, with `x : ℝ`
9. For Goal 3 of Question 8, give the certificate that `linarith` finds: the coefficients of the hypotheses and of the negated goal, and the contradiction that they give.
10. Prove in Lean that `f ⁻¹' (s ∩ t) = f ⁻¹' s ∩ f ⁻¹' t` for `f : α → β` and `s t : Set β`, with `ext` and without `simp`.
11. A function on a quotient type is made with `Quotient.lift`. What proof does Lean ask for, and why? Which axiom of Lean is behind `Quotient.sound`?

## A chapter formalized

12. A reader states the rank-nullity theorem in Lean for `T : V →ₗ[K] W` and forgets the hypothesis `[FiniteDimensional K V]`. Give a space `V` and a map `T` for which the statement is false. Why does the checker not find this fault when the proof is `sorry`?
13. Prove in Lean that each linear map `T : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 2 → ℝ)` has `1 ≤ Module.finrank ℝ (LinearMap.ker T)`. Use the rank-nullity theorem of Mathlib, `LinearMap.finrank_range_add_finrank_ker`, and the bound `Submodule.finrank_le` on a subspace.

## Large projects

14. A blueprint has five nodes. Node B uses A, node C uses A, node D uses B and C, and node E uses D. Nodes A and B are proved. Give a topological order of the nodes, and say which nodes are ready. Can two people work at the same time now?
15. A theorem of math3-lean carries `@[book "thm:fla-rank-nullity"]`. What does the attribute do, and what does `bookexport` write for it? The tool `checkaxioms` rejects the theorem after a change. Name the three axioms that it accepts, and give two causes of the rejection.

## Where to start

If you get 12 or more right, you have reached the milestone. Formalize a chapter of another volume that you know, in the same way as Chapter 9: plan the statements, state them with `sorry`, read each statement against the book, and then prove them. If you missed a question, read the sections that its answer names, and do the question again.
