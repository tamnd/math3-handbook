---
title: Summary
---

- A set `s : Set α` is a predicate on the type `α` (@def:sfq-set-as-predicate), and `x ∈ s` is that predicate at `x`. Prove identities of sets with `ext`, then with `rintro` and anonymous constructors, or with `simp` and `tauto`.
- The image `f '' s` and the preimage `f ⁻¹' t` are sets defined by `∃` and by membership of `f x`. The pattern `⟨x, hx, rfl⟩` takes apart and builds memberships in an image (@thm:sfq-image-preimage).
- `Function.Injective`, `Function.Surjective` and `Function.Bijective` are propositions. An `Equiv` (@def:sfq-equiv) is data: a map, its inverse and two proofs. A bijective map gives an `Equiv` only with `Classical.choice` (@thm:sfq-bijective-equiv), and the result is `noncomputable`.
- A `Finset` (@def:sfq-finset) is a multiset without repetition, and a multiset is a quotient of lists. Finsets compute, and they carry sums, sizes and the pigeonhole principle (@prop:sfq-pigeonhole). A `Fintype` is a type with a finset of all its terms, and `Set.Finite` is a proposition.
- A set becomes a type by the coercion `↥s`, whose terms are pairs of a value and a proof of membership. State properties on a set with `Set.InjOn` and `Set.MapsTo`, and use the subtype where a type is needed.
- A setoid (@def:sfq-setoid) gives a quotient type (@def:sfq-quotient-type) with `Quotient.mk` and `Quotient.sound`. A function on a quotient is a lift (@def:sfq-quotient-lift), and Lean asks for the proof that it is well defined. The lift is the only map with its values on classes (@thm:sfq-lift).
- Function extensionality (@def:sfq-funext) is a theorem of Lean, proved from `Quot.sound` (@prop:sfq-funext-from-quot). Propositional extensionality (@def:sfq-propext) is the axiom `propext`. `Set.ext` uses both.
