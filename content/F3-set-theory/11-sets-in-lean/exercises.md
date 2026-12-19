---
title: Exercises
---

Each exercise is a piece of Lean with `sorry` in the places to fill. The solutions compile with Lean 4 and Mathlib, with `open Cardinal Ordinal` at the top.

::: exercise exr:stl-read {level=1 lean=true compute=true}
State each Lean statement in words, and name the theorem of this volume that it is.

```lean
example (α : Type) (A B : Set α) : A ∩ B ⊆ A := Set.inter_subset_left
example : #(Set ℕ) = 2 ^ ℵ₀ := by rw [mk_set, mk_nat]
example : ∀ c : Cardinal, c < 2 ^ c := cantor
```
:::

::: lean exr:stl-read
:::

::: exercise exr:stl-names {level=1 lean=true compute=true}
Find the Mathlib name of each result, and replace each `sorry` with it. Use the Lean sections of Chapters 3, 6 and 8, or a search of Mathlib as in F1, Chapter 12.

```lean
example (c : Cardinal) : c < 2 ^ c := sorry
example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h := sorry
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ * κ = κ := sorry
example : ¬ Small.{0} Ordinal.{0} := sorry
```
:::

::: lean exr:stl-names
:::

::: exercise exr:stl-set-ops {level=1 lean=true compute=true}
Define the set `threes` of the multiples of $3$ in $\mathbb{N}$, with set-builder notation. Then prove the three statements, where `evens'` is the set of even numbers.

```lean
def threes : Set ℕ := sorry
def evens' : Set ℕ := {n | n % 2 = 0}
example : 6 ∈ evens' ∩ threes := sorry
example : 4 ∉ evens' ∩ threes := sorry
example : 3 ∈ evens' ∪ threes := sorry
```
:::

::: lean exr:stl-set-ops
:::

::: exercise exr:stl-card-bool {level=1 lean=true compute=true}
Prove that `Bool` has the cardinal $2$, and that `Fin 2` and `Bool` have the same cardinal. For the second, find an equivalence in Mathlib.

```lean
example : #Bool = 2 := sorry
example : #(Fin 2) = #Bool := sorry
```
:::

::: lean exr:stl-card-bool
:::

::: exercise exr:stl-set-ext {level=2 lean=true compute=true}
Prove the distributive law and one of De Morgan's laws with `ext` and `simp`. If `simp` leaves a goal in pure logic, `tauto` closes it.

```lean
example {α : Type} (A B C : Set α) : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by
  sorry
example {α : Type} (A B : Set α) : (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ := by
  sorry
```
:::

::: lean exr:stl-set-ext
:::

::: exercise exr:stl-set-diff {level=2 lean=true compute=true}
Prove two facts about the difference of sets: the first with a term, the second with `ext`.

```lean
example {α : Type} (A B : Set α) : A \ B ⊆ A := sorry
example {α : Type} (A B : Set α) : (A \ B) ∩ B = ∅ := by
  sorry
```
:::

::: lean exr:stl-set-diff
:::

::: exercise exr:stl-card-fin {level=2 lean=true compute=true}
Prove that `Fin n` has $n$ members, as a cardinal, and compute the cardinal of `Fin 3 × Fin 4`.

```lean
example (n : ℕ) : #(Fin n) = n := sorry
example : #(Fin 3 × Fin 4) = 12 := sorry
```
:::

::: lean exr:stl-card-fin
:::

::: exercise exr:stl-aleph0 {level=2 lean=true compute=true}
Prove that $\aleph_0 + \aleph_0 = \aleph_0$ and $\aleph_0 \cdot \aleph_0 = \aleph_0$ with Mathlib. Give two proofs of the second: one with a lemma about $\aleph_0$, and one with part 1 of @thm:stl-milestone.

```lean
example : ℵ₀ + ℵ₀ = ℵ₀ := sorry
example : ℵ₀ * ℵ₀ = ℵ₀ := sorry
example : ℵ₀ * ℵ₀ = ℵ₀ := sorry
```
:::

::: lean exr:stl-aleph0
:::

::: exercise exr:stl-card-set-nat {level=2 lean=true compute=true}
Prove that $\#\mathcal{P}(\mathbb{N}) = 2^{\aleph_0}$, and that $\mathbb{N}$ is smaller than its power set.

```lean
example : #(Set ℕ) = 2 ^ ℵ₀ := sorry
example : #ℕ < #(Set ℕ) := sorry
```
:::

::: lean exr:stl-card-set-nat
:::

::: exercise exr:stl-continuum-omega-omega {level=3 lean=true compute=true}
Prove that $2^{\aleph_0} \ne \aleph_{\omega + \omega}$. First compute the cofinality of $\aleph_{\omega + \omega}$, then follow the proof of `continuum_ne_aleph_omega`. The lemma `Ordinal.cof_add` may help.

```lean
theorem cof_aleph_omega_add : (ℵ_ (ω + ω)).ord.cof = ℵ₀ := by
  sorry
example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ (ω + ω) := by
  sorry
```
:::

::: lean exr:stl-continuum-omega-omega
:::

::: exercise exr:stl-omega-transitive {level=3 lean=true compute=true}
Prove that `ZFSet.omega` is transitive. Mathlib defines it as the class of the pre-set `PSet.omega`, whose member at the index `n` is `PSet.ofNat n`, with `PSet.ofNat (n + 1) = insert (PSet.ofNat n) (PSet.ofNat n)`. First prove the lemma by induction on `n`.

```lean
theorem mem_ofNat_mem_omega (n : ℕ) (z : ZFSet) (hz : z ∈ ZFSet.mk (PSet.ofNat n)) :
    z ∈ ZFSet.omega := by
  sorry
example : ZFSet.omega.IsTransitive := by
  sorry
```
:::

::: lean exr:stl-omega-transitive
:::

::: exercise exr:stl-not-small {level=3 lean=true compute=true}
Prove that `Ordinal.{0}` is not small, and then that no type of `Type 0` is equivalent to it. Explain why the second statement is the Burali-Forti paradox of Chapter 3.

```lean
example : ¬ Small.{0} Ordinal.{0} := sorry
example : ¬ ∃ α : Type, Nonempty (Ordinal.{0} ≃ α) := by
  sorry
```
:::

::: lean exr:stl-not-small
:::

::: exercise exr:stl-pset-equal {level=3 lean=true compute=true}
The pre-set `PSet.mk Bool (fun _ => ∅)` has two children. Prove that it gives the `ZFSet` $\{\emptyset\}$, with extensionality.

```lean
example : ZFSet.mk (PSet.mk Bool (fun _ => ∅)) = {∅} := by
  sorry
```
:::

::: lean exr:stl-pset-equal
:::

::: exercise exr:stl-axioms {level=4 source=mathlib2020 lean=true compute=true}
Read the account of Lean and its logic in the paper on Mathlib. Then run `#print axioms` on the theorem below, and on two theorems of your choice from the Lean sections of this volume. Which of them use `Classical.choice`? For one that does, find where the proof uses it.

```lean
theorem pow_example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ₀ := (cantor ℵ₀).ne'
#print axioms pow_example
```
:::

::: lean exr:stl-axioms
:::

::: exercise exr:stl-ch-formal {level=4 source=han2020 lean=true compute=true}
The continuum hypothesis for `Cardinal.{0}` is a statement of Lean. Write it as a definition, and check the second line. Then read the paper of Han and van Doorn on their formal proof of the independence of the continuum hypothesis. Explain why that result is about ZFC as a theory in first-order logic, and not about the statement `CH` below.

```lean
def CH : Prop := (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1
example : CH ↔ (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1 := Iff.rfl
```
:::

::: lean exr:stl-ch-formal
:::
