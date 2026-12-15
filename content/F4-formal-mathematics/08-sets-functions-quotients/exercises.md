---
title: Exercises
---

::: exercise exr:sfq-membership {level=1 lean=true}
Prove each statement twice: once with a term or `intro`, and once with `decide` or `simp` where they work.

```text
example : (6 : ℕ) ∈ {x : ℕ | x % 3 = 0} := sorry
example : (7 : ℕ) ∉ {x : ℕ | x % 2 = 0} := sorry
example : {x : ℕ | x < 3} ⊆ {x : ℕ | x < 5} := sorry
```
:::

::: exercise exr:sfq-set-identities {level=1 lean=true}
For sets `s t : Set α`, prove `s ∩ (s ∪ t) = s` with `ext` and `rintro`, without `simp`. Then prove `(s ∩ t)ᶜ = sᶜ ∪ tᶜ` and `s \ t = s ∩ tᶜ` in any way.
:::

::: exercise exr:sfq-finset-eval {level=1 lean=true}
Guess what each line prints. Then run it and compare.

```text
#eval ({5, 1, 5, 2} : Finset ℕ)
#eval ({5, 1, 5, 2} : Finset ℕ).card
#eval (Finset.range 6).filter (fun n => n % 2 = 1)
#eval ∑ i ∈ Finset.range 4, i ^ 2
#eval (Finset.univ : Finset (Fin 3))
```
:::

::: exercise exr:sfq-image-laws {level=2 lean=true}
Prove part 5 of @thm:sfq-image-preimage, `f '' (s₁ ∩ s₂) ⊆ f '' s₁ ∩ f '' s₂`. Then prove `f '' s ⊆ t ↔ s ⊆ f ⁻¹' t`, and find its name in Mathlib.
:::

::: exercise exr:sfq-interval-images {level=2 lean=true}
Prove `(fun x : ℝ => x + 1) '' Set.Icc 0 1 = Set.Icc 1 2`. Then prove `(fun x : ℝ => x ^ 2) '' Set.Icc (-1) 1 = Set.Icc 0 1`. For the second, the input of `y` is `Real.sqrt y`, and you need `Real.sq_sqrt`, `Real.sqrt_nonneg` and `Real.sqrt_le_one`.
:::

::: exercise exr:sfq-comp-injective {level=2 lean=true}
Prove @prop:comp-surjective of F1 in Lean: a composite of surjections is surjective. Then prove that `f` is injective when `g ∘ f` is injective, and give an example in words where `g ∘ f` is injective and `g` is not.
:::

::: exercise exr:sfq-bool-equiv {level=2 lean=true}
Build an equivalence `F4.boolFin : Bool ≃ Fin 2` that sends `false` to `0` and `true` to `1`. Prove `left_inv` by cases on the Boolean, and `right_inv` with `fin_cases`. Check `F4.boolFin true` and `F4.boolFin.symm 0` with `#eval`.
:::

::: exercise exr:sfq-odd-sum {level=2 lean=true}
Prove `∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2` by induction on `n`.
:::

::: exercise exr:sfq-finite-set {level=2 lean=true}
Prove that the set `{n : ℕ | n ^ 2 < 50}` is finite. Show first that it is a subset of `{n : ℕ | n < 8}`, and then use `Set.Finite.subset` with `Set.finite_lt_nat`.
:::

::: exercise exr:sfq-subtype-injon {level=2 lean=true}
Prove `Set.InjOn (fun x : ℝ => x ^ 2) {x | x ≤ 0}` and `Set.MapsTo (fun x : ℝ => x ^ 2) {x | x ≤ 0} {x | 0 ≤ x}`. Then explain why the first statement does not follow from the example of Section 8.5 without a new proof.
:::

::: exercise exr:sfq-propext {level=2 lean=true}
Prove `(p ∨ False) = p` for `p : Prop` with `propext`, and once more with `simp`. Check with `#print axioms` which axioms each proof uses.
:::

::: exercise exr:sfq-mod-add {level=3 lean=true}
With the definitions of Section 8.6, define `F4.Mod.add` and `F4.Mod.mul` with `Quotient.lift₂`. Prove that they are well defined with `Int.ModEq.add` and `Int.ModEq.mul`. Then prove `F4.Mod.add (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2` and `F4.Mod.mul (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2`.
:::

::: exercise exr:sfq-frac-add {level=3 lean=true}
With the definitions of Section 8.6, define the addition `F4.Q.add` on `F4.Q` by the rule $\frac{a}{b} + \frac{c}{d} = \frac{ad + cb}{bd}$, and prove that it is well defined. Compare the proof with the proof of part 1 of @prop:rat-pair-field-ops in F1.
:::

::: exercise exr:sfq-pigeonhole {level=3 lean=true}
(a) Let `s : Finset ℕ` have 6 elements. Prove that there are `x ≠ y` in `s` with `(5 : ℤ) ∣ (x : ℤ) - y`. (b) Show that 5 elements are not enough: prove that no two different elements of `Finset.range 5` have the same remainder modulo 5.
:::

::: exercise exr:sfq-parity-equiv {level=3 lean=true}
With the definitions of Section 8.6, build an equivalence `F4.Mod 2 ≃ Bool`. The map to `Bool` is a lift of `fun a => decide (a % 2 = 1)`, and the inverse sends `false` to the class of `0` and `true` to the class of `1`. Use `Quotient.ind` and `Int.emod_two_eq_zero_or_one` for `left_inv`.
:::

::: exercise exr:sfq-multiset-sum {level=3 lean=true}
(a) Define the number of elements of a multiset, `F4.mlen : Multiset ℕ → ℕ`, as a lift of `List.length`, and prove `F4.mlen [3, 1, 4] = 3`. (b) Show that the first entry `List.head?` is not well defined on multisets: give two lists that are permutations of each other and have different first entries.
:::

::: exercise exr:sfq-funext {level=4 source=avigad2024tpil lean=true}
Prove function extensionality from `Quot.sound` in Lean, following the proof of @prop:sfq-funext-from-quot. State it as `F4.funext'` for `f g : (x : α) → β x` with `α : Type` and `β : α → Type`, and do not use `funext` or the tactic `funext`. Check with `#print axioms` that your proof uses only `Quot.sound`.
:::

::: exercise exr:sfq-cantor {level=4 source=mathlib2020 lean=true}
Prove @thm:cantor-power-set of F1 for types: no function `f : α → Set α` is surjective. Use the set `{a | a ∉ f a}`. Then find the theorem in Mathlib, and compare its statement with yours.
:::
