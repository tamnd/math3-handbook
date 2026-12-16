---
title: Answers to the milestone check
---

These are the answers to @sec:f4-milestone-check. The Lean answers were checked at the pin of the book. After each answer, the brackets name the sections to read again. Another proof that Lean accepts is also right.

## The language

1. The infoview shows the context `x : ℕ` and `hx : x > 0`, then the turnstile and the target: `⊢ x ≠ 0`. The tactic `intro` writes a `fun` in the proof term, one `fun` for each name. (@sec:ide-infoview and @sec:tac-basic.)
2. Addition on `ℕ` is defined by recursion on the second argument, so `n + 0` computes to `n`, and the two sides are definitionally equal. The term `0 + n` does not compute, since `n` is a variable and the recursion cannot take a step on it. So `0 + n = n` needs a proof by induction, as `Nat.zero_add`. (@sec:typ-recursion and @sec:typ-defeq.)
3. The type `¬p` is `p → False`. A term proof of `p → ¬¬p` is `fun hp hnp => hnp hp`: it takes a proof `hp : p` and a proof `hnp : p → False`, and applies `hnp` to `hp` to get a term of `False`. (@sec:typ-propositions and @sec:tac-terms.)
4. Here are the two proofs.

    ```lean
    example : ∀ (p q : Prop), p ∧ q → q ∧ p := by
      intro p q h
      obtain ⟨hp, hq⟩ := h
      exact ⟨hq, hp⟩

    example : ∀ (p q : Prop), p ∧ q → q ∧ p :=
      fun _ _ ⟨hp, hq⟩ => ⟨hq, hp⟩
    ```

    The term is the proof term that the tactics build, written by hand. (@sec:tac-basic, @sec:tac-terms and @sec:tac-translate.)
5. A bundled linear map is one value of a structure that holds the function and the proofs of the two laws. Mathlib bundles the maps that it composes often. Then `f.comp g` and `f + g` are again bundled maps, with the proofs made once in the library, and a lemma takes one argument where the unbundled form needs two. The argument `[Module K V]` asks Lean to find an instance of the class `Module K V` by instance search. (@sec:cls-subtypes, @sec:cls-classes and @sec:cls-search.)

## The library

6. The names are `le_of_lt` and `add_comm`: the conclusion comes first, then `_of_` and the hypothesis. The term `h.le` stands for `LT.lt.le h`. The head of the type of `h` is `LT.lt`, so dot notation looks for `le` in the namespace `LT.lt`, and Mathlib puts `le_of_lt` there under the name `LT.lt.le`. (@sec:mlib-naming and @sec:mlib-namespaces.)
7. The query `⊢ ?f '' (?s ∪ ?t) = ?f '' ?s ∪ ?f '' ?t` asks for this conclusion, with the same map and the same sets in all places. Among its answers is `Set.image_union`. Check the name with `#check` in your project. (@sec:srch-pattern and @sec:srch-guess.)
8. These tactics close the five goals. (@sec:auto-numbers, @sec:auto-algebra and @sec:auto-inequalities.)
    1. `ring`, since both sides have the same normal form in a commutative ring.
    2. `omega`, which knows the subtraction of `ℕ`.
    3. `linarith`.
    4. `norm_num`.
    5. `positivity`.
9. The negated goal is $x + y \ge 5$. Add $1$ times $2 - x \ge 0$, $1$ times $3 - y > 0$ and $1$ times $x + y - 5 \ge 0$. The sum is $0 > 0$, a contradiction. So the coefficients are $1$, $1$ and $1$. (@sec:auto-inequalities.)
10. A preimage is defined by membership of `f x`, so both sides of the membership are pairs of the same two proofs.

    ```lean
    example {α β : Type*} (f : α → β) (s t : Set β) :
        f ⁻¹' (s ∩ t) = f ⁻¹' s ∩ f ⁻¹' t := by
      ext x
      constructor
      · intro h
        exact ⟨h.1, h.2⟩
      · rintro ⟨hs, ht⟩
        exact ⟨hs, ht⟩
    ```

    (@sec:sfq-sets and @sec:sfq-images.)
11. Lean asks for a proof that the function has the same value on two related elements. Without it the value on a class would depend on the element that we choose from the class, and the function would not be well defined. `Quotient.sound` comes from `Quot.sound`, one of the three axioms of Lean. (@sec:sfq-quotients and @sec:tac-kernel.)

## A chapter formalized

12. Take for `V` the product `K × (ℕ → K)`, of infinite dimension, and for `T` the projection to the second factor. In Mathlib `Module.finrank` is $0$ for a space of infinite dimension. The kernel `K × {0}` has `finrank` $1$, the image `ℕ → K` has `finrank` $0$, and `V` has `finrank` $0$, so the statement says $0 = 1 + 0$. The checker accepts each statement whose proof is `sorry`, true or false. Only a reader who compares the statement with A1 finds the fault. (@sec:fla-plan and @sec:fla-dimension.)
13. The theorem of Mathlib gives `finrank (range T) + finrank (ker T) = 3`. The image is a subspace of `Fin 2 → ℝ`, so `Submodule.finrank_le` bounds its `finrank` by 2. Then `omega` finishes.

    ```lean
    example (T : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 2 → ℝ)) :
        1 ≤ Module.finrank ℝ (LinearMap.ker T) := by
      have h := LinearMap.finrank_range_add_finrank_ker T
      have h2 := Submodule.finrank_le (LinearMap.range T)
      simp only [Module.finrank_fin_fun] at h h2
      omega
    ```

    So the kernel is not zero, and no linear map of $\mathbb{R}^3$ to $\mathbb{R}^2$ is injective. (@sec:fla-rank-nullity and @sec:fla-corollaries.)

## Large projects

14. One topological order is A, B, C, D, E. Node C is ready, since it uses only A, and A is proved. Nodes D and E are not ready, since D uses C and E uses D. So only one node is ready, and only one person can work now. When C is proved, D is ready. (@sec:blue-blueprint.)
15. The attribute ties the declaration to the label `thm:fla-rank-nullity` of the handbook, and checks that the label has the form `kind:slug`. `bookexport` writes an entry with the label, the name, the file, the lines, the statement, the axioms, the kind and the status. `checkaxioms` accepts only `propext`, `Classical.choice` and `Quot.sound`. A `sorry` in the proof adds `sorryAx`, and a proof by `native_decide` adds an axiom that trusts the compiler. Each of them makes `checkaxioms` reject the theorem. (@sec:m3l-attribute and @sec:m3l-checks.)
