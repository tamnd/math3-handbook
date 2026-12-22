---
title: "Univalence and Lean"
---

Section 11.6 counted two equivalences from `Bool` to itself. In Lean with Mathlib the count is a theorem. Let `notEquiv` be the equivalence whose two functions are `not`.

::: proposition prop:idty-bool-equivs (The equivalences of Bool)
The type `Bool ≃ Bool` has exactly two elements, `Equiv.refl Bool` and `notEquiv`, and they are different.
:::

::: proof
Two equivalences are equal when their functions agree at each point, by `Equiv.ext`. An equivalence `e` is injective, so `e true` and `e false` differ, and the four cases of these two values leave two. If `e true = true` and `e false = false`, then `e` agrees with the identity at both points. If `e true = false` and `e false = true`, then `e` agrees with `not`. The two are different, since they differ at `true`. ∎
:::

::: lean prop:idty-bool-equivs
:::

Lean 4.36.0 with Mathlib checks this proof:

```lean
def notEquiv : Bool ≃ Bool := ⟨not, not, Bool.not_not, Bool.not_not⟩

theorem refl_ne_not : Equiv.refl Bool ≠ notEquiv := fun h =>
  Bool.noConfusion (congrArg (fun e : Bool ≃ Bool => e true) h)

theorem bool_equivs (e : Bool ≃ Bool) : e = Equiv.refl Bool ∨ e = notEquiv := by
  cases ht : e true <;> cases hf : e false
  · exact absurd (e.injective (ht.trans hf.symm)) Bool.noConfusion
  · exact Or.inr (Equiv.ext fun b => by cases b <;> simp [notEquiv, ht, hf])
  · exact Or.inl (Equiv.ext fun b => by cases b <;> simp [ht, hf])
  · exact absurd (e.injective (ht.trans hf.symm)) Bool.noConfusion
```

Mathlib also computes the number: `Fintype.card (Bool ≃ Bool) = 2` holds by `rfl`. With univalence, the two equivalences give two paths $\mathrm{ua}(\mathrm{id})$ and $\mathrm{ua}(\mathrm{not})$ from $\mathrm{Bool}$ to itself, and they differ, since $\mathrm{idtoeqv}$ sends them to different equivalences. @fig:idty-bool draws them.

::: figure fig:idty-bool {fig=f7-idty-bool width=1.0}
The two equivalences of $\mathrm{Bool}$ and the two loops they give. On the left the identity and the negation as arrows between two copies of $\{\mathrm{false}, \mathrm{true}\}$. On the right the universe near $\mathrm{Bool}$, with the loop $\mathrm{ua}(\mathrm{id})$, which is $\mathrm{refl}$, and the loop $\mathrm{ua}(\mathrm{not})$.
:::

In Lean, `Bool = Bool` is a proposition, so it cannot hold two different proofs. Lean has `Equiv.cast : α = β → α ≃ β`, the map $\mathrm{idtoeqv}$, and `Equiv.cast rfl` is `Equiv.refl` by definition. So an inverse of `Equiv.cast` at `Bool` contradicts Lean.

::: theorem thm:idty-not-lean (Univalence is inconsistent with Lean)
Let `ua : (Bool ≃ Bool) → Bool = Bool` satisfy `Equiv.cast (ua e) = e` for every `e`. Then `False`.
:::

::: proof
By proof irrelevance, `ua notEquiv` and `rfl` are the same proof of `Bool = Bool` (@prop:idty-lean-uip). So the hypothesis at `notEquiv` says `Equiv.cast rfl = notEquiv`, that is `Equiv.refl Bool = notEquiv`, against @prop:idty-bool-equivs. In Lean:

```lean
theorem not_univalence_bool (ua : (Bool ≃ Bool) → Bool = Bool)
    (h : ∀ e, Equiv.cast (ua e) = e) : False :=
  refl_ne_not ((proof_irrel (ua notEquiv) rfl ▸ h notEquiv : Equiv.cast rfl = notEquiv))
```

∎
:::

::: lean thm:idty-not-lean
:::

The theorem needs only the half of univalence that makes $\mathrm{idtoeqv}$ onto at `Bool`. The command `#print axioms not_univalence_bool` lists `propext`, `Classical.choice` and `Quot.sound`, the three axioms of Lean that Chapter 12 studies. The argument of the proof uses none of them: the step that matters is proof irrelevance, a rule of the kernel. @fig:idty-lean shows where `Eq` sits.

::: figure fig:idty-lean {fig=f7-idty-lean width=1.0}
Where Lean's `Eq` sits. The universe `Prop` holds `a = b` for each pair of terms, and its terms are proofs with no content, so `Eq` satisfies UIP and axiom K by definition. Above it the universes `Type u` hold `α ≃ β`, a type with many terms. Univalence would join `Bool = Bool` in `Prop` to `Bool ≃ Bool` in `Type`, and the two sizes differ.
:::

So Lean and homotopy type theory part at the first choice of Section 11.4. Lean puts `Eq` in `Prop` and gets UIP, function extensionality from quotients, and a simpler kernel. Homotopy type theory keeps the paths and gets univalence. Mathlib reaches part of what univalence gives by other means. A statement about one type is moved to an equivalent type by hand, with `Equiv` as the data. Mathlib has functions that move a structure along an equivalence, such as `Equiv.group`, which gives `α` a group structure from a group on `β` and `α ≃ β`. Univalence would give all such transfers by transport.

::: check chk:idty-lean
1. Why does the proof of @thm:idty-not-lean fail for a hypothesis about `ua (Equiv.refl Bool)`?
2. Is `Fintype.card (Bool ≃ Bool) = 2` consistent with univalence?
:::
