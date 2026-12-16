---
title: Solutions
---

## Check yourself

::: answer chk:stl-types-sets
1. Its type is `Set ℕ`, and `6 ∈ {n | n % 3 = 0}` is, by definition, the statement `6 % 3 = 0`.
2. A set `A : Set α` lives inside the type `α`, so its complement is the set of the terms of `α` that are not in `A`. In ZFC there is no fixed type around a set, and the complement of a set would be a proper class.
3. No. The members of `evens : Set ℕ` are natural numbers, and `evens` is not a natural number, so `evens ∈ evens` does not type-check.
:::

::: answer chk:stl-cardinal
1. In `Type 3`, by @prop:stl-cardinal-quotient.
2. `#ℕ` is in `Cardinal.{0}` and `#(ULift.{1} ℕ)` is in `Cardinal.{1}`, and Lean compares only terms of one type. You must lift the left side first: `Cardinal.lift.{1} #ℕ = #(ULift.{1} ℕ)`.
3. The comparability of types, `Function.Embedding.total`, and so the totality of the order on cardinals.
:::

::: answer chk:stl-ordinal
1. The ordinal $5$: the order on `Fin 5` is a finite linear order with five members.
2. That `α` is equivalent to some type in `Type 0`.
3. `Ordinal.univ.{0, 1}` is a term of `Ordinal.{1}`, which lives in `Type 2`. `Ordinal.{0}` lives in `Type 1`.
:::

::: answer chk:stl-choice
1. It uses `h.some`, which comes from `Classical.choice`, and Lean cannot compute a value from that axiom.
2. `propext`, `Classical.choice` and `Quot.sound`.
3. No. `decide` evaluates a decision procedure, and `#print axioms` shows no axioms for such a proof.
:::

::: answer chk:stl-zfset
1. For example `PSet.mk Bool A` with `A false = ∅` and `A true = {∅}`, and `PSet.mk (Fin 3) B` with `B 0 = ∅`, `B 1 = {∅}` and `B 2 = ∅`. The second tree repeats the child $\emptyset$, and both give $\{\emptyset, \{\emptyset\}\}$.
2. Two pre-sets with the same members can differ as trees, for example by their index types. ZFC needs extensionality, so `ZFSet` identifies them.
3. Foundation (@def:zfc-foundation): each nonempty set has a member disjoint from it.
:::

::: answer chk:stl-milestone
1. `False`, with the assumption `h : 2 ^ ℵ₀ = ℵ_ ω`.
2. The lemma `cof_aleph_omega` would change. The cofinality of $\aleph_{\omega_1}$ is $\aleph_1$, so the proof would get $\aleph_0 < \aleph_1$, which is no contradiction. A proof needs other information, and @cor:cof-continuum-not-aleph-omega does not give it.
3. The lemma `cof_omega` says $\operatorname{cf} \omega_\alpha = \operatorname{cf} \alpha$ only for a limit $\alpha$. For a successor $\alpha$, $\omega_\alpha$ is regular.
:::

::: answer chk:stl-comparison
1. The type `Ordinal.{0}`, which lives in `Type 1`.
2. `3 : ℕ` and `π : ℝ` are terms, not sets, and `∈` needs a set on the right whose members have the type of the left side. `ℝ` has no instance of membership.
3. The cardinal of `Cardinal.{0}`, as a cardinal of `Cardinal.{1}`, is uncountable, regular and a strong limit.
:::

## Exercises

::: solution exr:stl-read
1. For all sets $A$ and $B$ of the same type, $A \cap B \subseteq A$. This is a fact of F1, from the definition of intersection.
2. The power set of $\mathbb{N}$ has the cardinal $2^{\aleph_0}$. The proof rewrites $\#\mathcal{P}(\mathbb{N})$ as $2^{\#\mathbb{N}}$, then $\#\mathbb{N}$ as $\aleph_0$; this is @prop:crd-continuum in part.
3. Each cardinal $c$ is less than $2^c$: Cantor's theorem.
:::

::: solution exr:stl-names
```lean
example (c : Cardinal) : c < 2 ^ c := cantor c
example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h := Function.Embedding.schroeder_bernstein hf hg
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ * κ = κ := mul_eq_self h
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
```

These are Cantor's theorem, the Schröder-Bernstein theorem, @thm:crd-hessenberg and the Burali-Forti paradox in the form of @prop:stl-not-small.
:::

::: solution exr:stl-set-ops
```lean
def threes : Set ℕ := {n | n % 3 = 0}
def evens' : Set ℕ := {n | n % 2 = 0}
example : 6 ∈ evens' ∩ threes := ⟨rfl, rfl⟩
example : 4 ∉ evens' ∩ threes := fun h => absurd (show 4 % 3 = 0 from h.2) (by decide)
example : 3 ∈ evens' ∪ threes := Or.inr rfl
```

A member of an intersection is a pair of proofs, so `⟨rfl, rfl⟩` proves `6 % 2 = 0` and `6 % 3 = 0`. For the second, `h.2` would prove `4 % 3 = 0`, which `decide` refutes. A member of a union is a proof of one side; `Or.inr` takes the right side.
:::

::: solution exr:stl-card-bool
```lean
example : #Bool = 2 := by simp
example : #(Fin 2) = #Bool := mk_congr finTwoEquiv
```

`simp` knows the cardinal of a finite type. `finTwoEquiv` is the equivalence between `Fin 2` and `Bool`, and `mk_congr` turns it into an equality of cardinals, by @prop:stl-cardinal-quotient.
:::

::: solution exr:stl-set-ext
```lean
example {α : Type} (A B C : Set α) : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by
  ext x
  simp only [Set.mem_inter_iff, Set.mem_union]
  tauto
example {α : Type} (A B : Set α) : (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ := by
  ext x
  simp
```

After `ext x`, the goal is `x ∈ A ∩ (B ∪ C) ↔ x ∈ A ∩ B ∨ x ∈ A ∩ C`. The `simp only` step turns the memberships into "and" and "or", and `tauto` proves the law of logic that remains. In the second, `simp` does both steps.
:::

::: solution exr:stl-set-diff
```lean
example {α : Type} (A B : Set α) : A \ B ⊆ A := fun _ hx => hx.1
example {α : Type} (A B : Set α) : (A \ B) ∩ B = ∅ := by
  ext x
  simp only [Set.mem_inter_iff, Set.mem_sdiff, Set.mem_empty_iff_false, iff_false]
  tauto
```

A proof of `x ∈ A \ B` is a pair of a proof of `x ∈ A` and a proof of `x ∉ B`, so `hx.1` is the first. In the second, the goal after `simp only` is `¬ ((x ∈ A ∧ x ∉ B) ∧ x ∈ B)`.
:::

::: solution exr:stl-card-fin
```lean
example (n : ℕ) : #(Fin n) = n := by simp
example : #(Fin 3 × Fin 4) = 12 := by simp
```

`simp` uses `mk_fin` and the rule $\#(\alpha \times \beta) = \#\alpha \cdot \#\beta$, and it computes $3 \cdot 4 = 12$ among cardinals.
:::

::: solution exr:stl-aleph0
```lean
example : ℵ₀ + ℵ₀ = ℵ₀ := aleph0_add_aleph0
example : ℵ₀ * ℵ₀ = ℵ₀ := aleph0_mul_aleph0
example : ℵ₀ * ℵ₀ = ℵ₀ := mul_eq_self le_rfl
```

In the third proof, `mul_eq_self` needs $\aleph_0 \le \aleph_0$, and `le_rfl` gives it.
:::

::: solution exr:stl-card-set-nat
```lean
example : #(Set ℕ) = 2 ^ ℵ₀ := by rw [mk_set, mk_nat]
example : #ℕ < #(Set ℕ) := by rw [mk_set]; exact cantor _
```

After `rw [mk_set]`, the goal is $\#\mathbb{N} < 2^{\#\mathbb{N}}$, which is Cantor's theorem.
:::

::: solution exr:stl-continuum-omega-omega
```lean
theorem cof_aleph_omega_add : (ℵ_ (ω + ω)).ord.cof = ℵ₀ := by
  rw [ord_aleph, cof_omega (isSuccLimit_add ω isSuccLimit_omega0),
    cof_add _ omega0_ne_zero, cof_omega0]
example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ (ω + ω) := by
  intro h
  have key := lt_cof_ord_power (a := ℵ₀) (b := 2) le_rfl one_lt_two
  rw [h, cof_aleph_omega_add] at key
  exact lt_irrefl _ key
```

The ordinal $\omega + \omega$ is a limit, by `isSuccLimit_add`, so $\operatorname{cf} \omega_{\omega + \omega} = \operatorname{cf}(\omega + \omega)$. By `cof_add`, $\operatorname{cf}(\omega + \omega) = \operatorname{cf} \omega = \aleph_0$. The rest is the proof of Section 11.6 with $\omega + \omega$ in place of $\omega$.
:::

::: solution exr:stl-omega-transitive
```lean
theorem mem_ofNat_mem_omega (n : ℕ) (z : ZFSet) (hz : z ∈ ZFSet.mk (PSet.ofNat n)) :
    z ∈ ZFSet.omega := by
  induction n generalizing z with
  | zero => exact absurd hz (ZFSet.notMem_empty z)
  | succ n ih =>
    have e : ZFSet.mk (PSet.ofNat (n + 1)) =
        insert (ZFSet.mk (PSet.ofNat n)) (ZFSet.mk (PSet.ofNat n)) := rfl
    rw [e, ZFSet.mem_insert_iff] at hz
    rcases hz with rfl | hz
    · exact ⟨⟨n⟩, PSet.Equiv.rfl⟩
    · exact ih z hz

example : ZFSet.omega.IsTransitive := by
  intro y hy z hz
  induction y using Quotient.inductionOn with
  | h x =>
    obtain ⟨⟨n⟩, h⟩ := hy
    rw [ZFSet.mk_eq, ZFSet.sound h] at hz
    exact mem_ofNat_mem_omega n z hz
```

On paper: the members of $\omega$ are the sets $n$, and the members of $n + 1 = n \cup \{n\}$ are $n$ and the members of $n$. By induction on $n$, each member of $n$ is a member of $\omega$. In Lean, the set of `PSet.ofNat 0` is the empty set, which has no members. In the step, the member is the set of `PSet.ofNat n`, which is in `ZFSet.omega` at the index `n`, or a member of it, by the induction hypothesis. For the theorem, a member `y` of `ZFSet.omega` is extensionally equal to some `PSet.ofNat n`, so a member `z` of `y` is a member of that set.
:::

::: solution exr:stl-not-small
```lean
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
example : ¬ ∃ α : Type, Nonempty (Ordinal.{0} ≃ α) := by
  rintro ⟨α, ⟨e⟩⟩
  exact not_small_ordinal (Small.mk' e)
```

An equivalence with a type of `Type 0` makes `Ordinal.{0}` small, by `Small.mk'`, which contradicts `not_small_ordinal`. In Chapter 3 the contradiction was that the ordinals would form a set. Here the type of all ordinals of `Type 0` exists, but it cannot be a type of `Type 0`, which is the same argument one level up (@prop:stl-not-small).
:::

::: solution exr:stl-pset-equal
```lean
example : ZFSet.mk (PSet.mk Bool (fun _ => ∅)) = {∅} := by
  apply ZFSet.ext
  intro z
  rw [ZFSet.mem_singleton]
  induction z using Quotient.inductionOn with
  | h x =>
    rw [ZFSet.mk_eq, ZFSet.mk_mem_iff]
    constructor
    · rintro ⟨b, h⟩
      exact ZFSet.sound h
    · intro h
      exact ⟨true, ZFSet.exact h⟩
```

By extensionality, it is enough to show that a set `z` is a member of the left side exactly when `z = ∅`. Write `z` as the set of a pre-set `x`. Then `x` is a member of the pre-set when `x` is extensionally equal to one of its two children, and both children are `∅`. So the membership says that `x` is extensionally equal to `∅`, which is the statement `ZFSet.mk x = ∅`. `ZFSet.sound` and `ZFSet.exact` go between the two forms.
:::

::: solution exr:stl-axioms
```lean
theorem pow_example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ₀ := (cantor ℵ₀).ne'
#print axioms pow_example
```

The paper on Mathlib says that the library has dependently typed foundations and a focus on classical mathematics. Lean's logic is a type theory, and the library uses three axioms on top of it. For `pow_example`, Lean lists `propext`, `Classical.choice` and `Quot.sound`. Most theorems about cardinals show all three, since the order on cardinals uses choice: its totality comes from `Function.Embedding.total` (Section 11.2). A theorem proved by `decide` on natural numbers, as `two_ne_three` of Section 11.4, uses no axioms.
:::

::: solution exr:stl-ch-formal
```lean
def CH : Prop := (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1
example : CH ↔ (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1 := Iff.rfl
```

Han and van Doorn define, inside Lean, the formulas of first-order logic and the theory ZFC as a set of such formulas. The continuum hypothesis is one formula of that language. Their theorem says that neither it nor its negation has a formal proof from ZFC, and they show this with Boolean-valued models, built in Lean by forcing. The statement `CH` here is not a formula of that language: it is a statement of Lean about the type `Cardinal.{0}`. So their theorem is about provability in the formal theory ZFC, and it does not by itself settle `CH` in Lean.
:::
