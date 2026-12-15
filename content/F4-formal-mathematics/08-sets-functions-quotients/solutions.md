---
title: Solutions
---

## Answers to the checks

::: answer chk:sfq-sets
1. Its type is `Set ℕ`. By definition, `3 ∈ {x : ℕ | x < 5}` is the statement `3 < 5`.
2. Each set lives in one type, and all its elements are terms of that type. The terms `1 : ℕ` and `{1} : Set ℕ` have different types, so no type holds both.
3. The goal `x ∈ s ↔ x ∈ t` for a new variable `x : α`.
:::

::: answer chk:sfq-images
1. It introduces `y` and a proof of `y ∈ f '' s`, takes that proof apart into `x` and `hx : x ∈ s`, and replaces `y` by `f x`. The goal becomes `f x ∈ t`.
2. Both sides unfold to the predicate `fun x => f x ∈ t₁ ∧ f x ∈ t₂`, so they are the same term after computation. The two sides of the law for the image have the forms `∃ a, (a ∈ s₁ ∨ a ∈ s₂) ∧ f a = y` and `(∃ a ∈ s₁, f a = y) ∨ (∃ a ∈ s₂, f a = y)`. They are equivalent, but different terms, and the equivalence needs a proof.
3. The constant map `fun _ : ℕ => 0` with `{0}` and `{1}`, as in Section 8.2. Another is squaring on `ℝ` with `{-1}` and `{1}`, as in @ex:fun-image-intersection of F1.
:::

::: answer chk:sfq-functions
1. `2 = 5`. Since this is false in `ℕ`, a function with `f 2 = f 5` is not injective.
2. `F4.ofBij` takes its inverse from `Classical.choose`, which has no code to run. `F4.shift` gives its inverse as the formula `x - 1`.
3. It is injective, since $2a = 2b$ gives $a = b$. It is not surjective: the value $1$ has no input, since $2n$ is even.
:::

::: answer chk:sfq-finite
1. It prints `2`. The finset `{3, 1, 3}` is `{1, 3}`, since a second insertion of `3` changes nothing.
2. The sum is a fold of `+` through a list of the elements. Each order of the list gives the same result, since `+` is associative and commutative, so the sum does not depend on the list. Section 8.6 shows this as a lift from lists to multisets.
3. `Finset ℕ` is a type of data. `Fintype ℕ` is a class, also a type of data, and it has no term, since `ℕ` is infinite. `Set.Finite s` is a proposition.
:::

::: answer chk:sfq-subtypes
1. `x.val : ℝ` is the number, and `x.2 : x.val ∈ s` is the proof that it is in `s`.
2. A value of `F4.sq` is a term of the subtype, so it is a pair of a number and a proof that the number is nonnegative. The function on `ℝ` returns a real number without a proof.
3. The second. The first is false, since $(-1)^2 = 1^2$.
:::

::: answer chk:sfq-quotients
1. `Quotient.sound` gives `⟦a⟧ = ⟦b⟧` from `a ≈ b`. `Quotient.exact` goes the other way and gives `a ≈ b` from `⟦a⟧ = ⟦b⟧`.
2. The lift needs a proof of `a % 5 = b % 5 → a = b`, and this is false for $a = 0$ and $b = 5$. The map `fun a => a % 5` lifts, and `a % 5` is in the class of `a`, since `(a % 5) % 5 = a % 5`.
3. No. The pairs `⟨1, 2, _⟩` and `⟨2, 4, _⟩` are related, and their denominators differ.
:::

::: answer chk:sfq-extensionality
1. The addition recurses on its second argument. So `x + 0` computes to `x`, and the two terms become the same. In `0 + x` the second argument is the variable `x`, and the computation stops.
2. `Quot.sound`, since `funext` is proved from it.
3. Two sets with the same members have predicates that agree at each `x` up to `↔`. `propext` turns each `↔` into `=`, and then `funext` gives the equation of the predicates.
:::

## Solutions

::: solution exr:sfq-membership
The first statement is `6 % 3 = 0`, which holds by `rfl`. The second is the negation of `7 % 2 = 0`. For the third, the hypothesis `x < 3` gives `x < 5`.

```lean
example : (6 : ℕ) ∈ {x : ℕ | x % 3 = 0} := rfl
example : (6 : ℕ) ∈ {x : ℕ | x % 3 = 0} := by decide
example : (7 : ℕ) ∉ {x : ℕ | x % 2 = 0} := fun h => absurd h (by decide)
example : (7 : ℕ) ∉ {x : ℕ | x % 2 = 0} := by decide
example : {x : ℕ | x < 3} ⊆ {x : ℕ | x < 5} := by
  intro x hx
  have hx' : x < 3 := hx
  show x < 5
  omega
example : {x : ℕ | x < 3} ⊆ {x : ℕ | x < 5} := by
  intro x hx
  simp only [Set.mem_ofPred_eq] at hx ⊢
  omega
```

`decide` does not work on the third statement, since it quantifies over all of `ℕ`.
:::

::: solution exr:sfq-set-identities
```lean
example (α : Type) (s t : Set α) : s ∩ (s ∪ t) = s := by
  ext x
  constructor
  · rintro ⟨hs, _⟩
    exact hs
  · intro hs
    exact ⟨hs, Or.inl hs⟩

example (α : Type) (s t : Set α) : (s ∩ t)ᶜ = sᶜ ∪ tᶜ := by
  ext x
  simp only [Set.mem_compl_iff, Set.mem_inter_iff, Set.mem_union]
  tauto

example (α : Type) (s t : Set α) : s \ t = s ∩ tᶜ := rfl
```

The last identity holds by definition: both sides are `{x | x ∈ s ∧ x ∉ t}`. The second identity needs the excluded middle, and `tauto` uses it.
:::

::: solution exr:sfq-finset-eval
```lean
#eval ({5, 1, 5, 2} : Finset ℕ)
#eval ({5, 1, 5, 2} : Finset ℕ).card
#eval (Finset.range 6).filter (fun n => n % 2 = 1)
#eval ∑ i ∈ Finset.range 4, i ^ 2
#eval (Finset.univ : Finset (Fin 3))
```

```text
{1, 5, 2}
3
{1, 3, 5}
14
{0, 1, 2}
```

The order in which a finset prints is the order of an internal list, and it carries no meaning. The sum is $0 + 1 + 4 + 9 = 14$.
:::

::: solution exr:sfq-image-laws
```lean
example (α β : Type) (f : α → β) (s₁ s₂ : Set α) :
    f '' (s₁ ∩ s₂) ⊆ f '' s₁ ∩ f '' s₂ := by
  rintro y ⟨x, ⟨h1, h2⟩, rfl⟩
  exact ⟨⟨x, h1, rfl⟩, ⟨x, h2, rfl⟩⟩

example (α β : Type) (f : α → β) (s : Set α) (t : Set β) :
    f '' s ⊆ t ↔ s ⊆ f ⁻¹' t := by
  constructor
  · intro h x hx
    exact h ⟨x, hx, rfl⟩
  · rintro h y ⟨x, hx, rfl⟩
    exact h hx

example (α β : Type) (f : α → β) (s : Set α) (t : Set β) :
    f '' s ⊆ t ↔ s ⊆ f ⁻¹' t := Set.image_subset_iff
```

The name `Set.image_subset_iff` reads the left side: the image of a set is a subset.
:::

::: solution exr:sfq-interval-images
```lean
example : (fun x : ℝ => x + 1) '' Set.Icc 0 1 = Set.Icc 1 2 := by
  ext y
  simp only [Set.mem_image, Set.mem_Icc]
  constructor
  · rintro ⟨x, ⟨h0, h1⟩, rfl⟩
    constructor <;> linarith
  · rintro ⟨h0, h1⟩
    exact ⟨y - 1, ⟨by linarith, by linarith⟩, by ring⟩

example : (fun x : ℝ => x ^ 2) '' Set.Icc (-1) 1 = Set.Icc 0 1 := by
  ext y
  simp only [Set.mem_image, Set.mem_Icc]
  constructor
  · rintro ⟨x, ⟨h0, h1⟩, rfl⟩
    constructor <;> nlinarith
  · rintro ⟨h0, h1⟩
    refine ⟨Real.sqrt y, ⟨?_, ?_⟩, Real.sq_sqrt h0⟩
    · linarith [Real.sqrt_nonneg y]
    · rw [Real.sqrt_le_one]
      exact h1
```

In the second proof, `nlinarith` proves $x^2 \le 1$ from $-1 \le x \le 1$ with the product $(1 - x)(1 + x) \ge 0$.
:::

::: solution exr:sfq-comp-injective
```lean
example (α β γ : Type) (f : β → γ) (g : α → β)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective (f ∘ g) := by
  intro c
  obtain ⟨b, rfl⟩ := hf c
  obtain ⟨a, rfl⟩ := hg b
  exact ⟨a, rfl⟩

example (α β γ : Type) (f : α → β) (g : β → γ)
    (h : Function.Injective (g ∘ f)) : Function.Injective f := by
  intro a₁ a₂ hf
  apply h
  show g (f a₁) = g (f a₂)
  rw [hf]
```

For the example, let `f` send the one element of a type with one term to `0 : ℕ`, and let `g : ℕ → ℕ` be constant. Then `g ∘ f` has a domain with one element, so it is injective, and `g` is not.
:::

::: solution exr:sfq-bool-equiv
```lean
def F4.boolFin : Bool ≃ Fin 2 where
  toFun b := if b then 1 else 0
  invFun k := decide (k = 1)
  left_inv b := by cases b <;> rfl
  right_inv k := by fin_cases k <;> rfl

#eval F4.boolFin true
#eval F4.boolFin.symm 0
```

```text
1
false
```

Each case is a computation with closed terms, so `rfl` proves it.
:::

::: solution exr:sfq-odd-sum
```lean
theorem F4.odd_sum (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

After the rewrite, the goal is `k ^ 2 + (2 * k + 1) = (k + 1) ^ 2`, an identity of commutative rings.
:::

::: solution exr:sfq-finite-set
```lean
example : {n : ℕ | n ^ 2 < 50}.Finite := by
  apply (Set.finite_lt_nat 8).subset
  intro n hn
  have hn' : n ^ 2 < 50 := hn
  show n < 8
  by_contra h
  have h8 : 8 ≤ n := not_lt.mp h
  nlinarith
```

If $n \ge 8$, then $n^2 \ge 64$, and `nlinarith` finds this product of `h8` with itself.
:::

::: solution exr:sfq-subtype-injon
```lean
example : Set.InjOn (fun x : ℝ => x ^ 2) {x | x ≤ 0} := by
  intro x hx y hy h
  have hx' : x ≤ 0 := hx
  have hy' : y ≤ 0 := hy
  simp only at h
  nlinarith [sq_nonneg (x - y), sq_nonneg (x + y)]

example : Set.MapsTo (fun x : ℝ => x ^ 2) {x | x ≤ 0} {x | 0 ≤ x} := by
  intro x _
  show (0 : ℝ) ≤ x ^ 2
  positivity
```

The example of Section 8.5 is about the set `{x | 0 ≤ x}`, and `Set.InjOn` on one set says nothing about another set. Both proofs use the same idea: $x^2 = y^2$ gives $(x - y)(x + y) = 0$, and $x + y$ is zero only when $x = y = 0$.
:::

::: solution exr:sfq-propext
```lean
theorem F4.or_false' (p : Prop) : (p ∨ False) = p :=
  propext ⟨fun h => h.elim id False.elim, fun h => Or.inl h⟩

theorem F4.or_false'' (p : Prop) : (p ∨ False) = p := by simp

#print axioms F4.or_false'
#print axioms F4.or_false''
```

```text
'F4.or_false'' depends on axioms: [propext]
'F4.or_false''' depends on axioms: [propext]
```

Both proofs use `propext`: the first by name, the second inside the lemma `or_false` of the simp set, which is an equation of propositions.
:::

::: solution exr:sfq-mod-add
The definitions of Section 8.6 come first.

```lean
def F4.modRel (n : ℤ) : Setoid ℤ where
  r a b := a % n = b % n
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h1 h2 => h1.trans h2⟩

def F4.Mod (n : ℤ) : Type := Quotient (F4.modRel n)

def F4.Mod.mk (n : ℤ) (a : ℤ) : F4.Mod n := Quotient.mk (F4.modRel n) a

def F4.Mod.add {n : ℤ} : F4.Mod n → F4.Mod n → F4.Mod n :=
  Quotient.lift₂ (fun a b => F4.Mod.mk n (a + b)) (by
    intro a₁ b₁ a₂ b₂ ha hb
    apply Quotient.sound
    exact Int.ModEq.add ha hb)

def F4.Mod.mul {n : ℤ} : F4.Mod n → F4.Mod n → F4.Mod n :=
  Quotient.lift₂ (fun a b => F4.Mod.mk n (a * b)) (by
    intro a₁ b₁ a₂ b₂ ha hb
    apply Quotient.sound
    exact Int.ModEq.mul ha hb)

example : F4.Mod.add (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2 :=
  Quotient.sound rfl
example : F4.Mod.mul (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2 :=
  Quotient.sound rfl
```

The hypothesis of `Quotient.lift₂` takes two pairs of related elements, `a₁ ≈ a₂` and `b₁ ≈ b₂`. In the examples, `Quotient.sound` needs `7 % 5 = 2 % 5` and `12 % 5 = 2 % 5`, and `rfl` computes both.
:::

::: solution exr:sfq-frac-add
```lean
structure F4.Frac where
  num : ℤ
  den : ℤ
  den_ne : den ≠ 0

def F4.fracRel : Setoid F4.Frac where
  r p q := p.num * q.den = q.num * p.den
  iseqv := by
    refine ⟨fun p => rfl, fun h => h.symm, ?_⟩
    intro p q r h1 h2
    have hq := q.den_ne
    have : (p.num * r.den) * q.den = (r.num * p.den) * q.den := by
      linear_combination r.den * h1 + p.den * h2
    exact mul_right_cancel₀ hq this

def F4.Q : Type := Quotient F4.fracRel

def F4.Q.add : F4.Q → F4.Q → F4.Q :=
  Quotient.lift₂
    (fun p q => Quotient.mk F4.fracRel
      ⟨p.num * q.den + q.num * p.den, p.den * q.den, mul_ne_zero p.den_ne q.den_ne⟩)
    (by
      intro p₁ q₁ p₂ q₂ hp hq
      apply Quotient.sound
      change (p₁.num * q₁.den + q₁.num * p₁.den) * (p₂.den * q₂.den)
        = (p₂.num * q₂.den + q₂.num * p₂.den) * (p₁.den * q₁.den)
      have hp' : p₁.num * p₂.den = p₂.num * p₁.den := hp
      have hq' : q₁.num * q₂.den = q₂.num * q₁.den := hq
      linear_combination (q₁.den * q₂.den) * hp' + (p₁.den * p₂.den) * hq')
```

F1 changes one pair at a time, and `Quotient.lift₂` asks for both changes at once. The `change` line states the goal as an equation of integers. The two hypotheses, multiplied by the right products of denominators, add up to it, and `linear_combination` checks this with `ring`.
:::

::: solution exr:sfq-pigeonhole
```lean
open Finset in
example (s : Finset ℕ) (hs : s.card = 6) :
    ∃ x ∈ s, ∃ y ∈ s, x ≠ y ∧ (5 : ℤ) ∣ (x : ℤ) - y := by
  have hc : (range 5).card < s.card := by simp [hs]
  have hmap : ∀ a ∈ s, a % 5 ∈ range 5 := by
    intro a _
    exact mem_range.2 (Nat.mod_lt a (by norm_num))
  obtain ⟨x, hx, y, hy, hne, hxy⟩ := exists_ne_map_eq_of_card_lt_of_maps_to hc hmap
  have h' : x % 5 = y % 5 := hxy
  exact ⟨x, hx, y, hy, hne, by omega⟩

example : ¬ ∃ x ∈ Finset.range 5, ∃ y ∈ Finset.range 5, x ≠ y ∧ x % 5 = y % 5 := by
  decide
```

The holes are the five remainders. `omega` turns the equation of remainders into the divisibility, since it knows `%` and `∣` by a numeral. In (b), each number below 5 is its own remainder, and `decide` checks the 25 pairs.
:::

::: solution exr:sfq-parity-equiv
This uses the definitions from the solution of @exr:sfq-mod-add.

```lean
def F4.parity : F4.Mod 2 ≃ Bool where
  toFun := Quotient.lift (fun a => decide (a % 2 = 1)) (by
    intro a b h
    have h' : a % 2 = b % 2 := h
    simp only [h'])
  invFun b := F4.Mod.mk 2 (if b then 1 else 0)
  left_inv q := by
    induction q using Quotient.ind with
    | _ a =>
      apply Quotient.sound
      show (if decide (a % 2 = 1) then (1 : ℤ) else 0) % 2 = a % 2
      rcases Int.emod_two_eq_zero_or_one a with h | h <;> simp [h]
  right_inv b := by
    cases b <;> rfl
```

For `left_inv`, the class of `a` must come back. `Quotient.sound` reduces this to an equation of remainders, and the two cases of `a % 2` finish it. For `right_inv`, the lift computes on the classes of `0` and `1`.
:::

::: solution exr:sfq-multiset-sum
```lean
def F4.mlen : Multiset ℕ → ℕ :=
  Quotient.lift (fun l : List ℕ => l.length) (by
    intro l₁ l₂ h
    exact List.Perm.length_eq h)

example : F4.mlen ([3, 1, 4] : Multiset ℕ) = 3 := rfl

example : ¬ ∀ l₁ l₂ : List ℕ, l₁.Perm l₂ → l₁.head? = l₂.head? := by
  intro h
  have := h [1, 2] [2, 1] (List.Perm.swap 2 1 [])
  simp at this
```

The lists `[1, 2]` and `[2, 1]` give one multiset, and their first entries are `1` and `2`. So there is no proof for `Quotient.lift`, and Mathlib has no function "first element" on multisets.
:::

::: solution exr:sfq-funext
```lean
theorem F4.funext' {α : Type} {β : α → Type} {f g : (x : α) → β x}
    (h : ∀ x, f x = g x) : f = g := by
  let r : ((x : α) → β x) → ((x : α) → β x) → Prop := fun f g => ∀ x, f x = g x
  let app (q : Quot r) (x : α) : β x := Quot.lift (fun f => f x) (fun _ _ h => h x) q
  show app (Quot.mk r f) = app (Quot.mk r g)
  exact congrArg app (Quot.sound h)

#print axioms F4.funext'
```

```text
'F4.funext'' depends on axioms: [Quot.sound]
```

The `show` line is accepted since `app (Quot.mk r f)` computes to `fun x => f x`, which is `f`. The proof is the proof of `funext` in Lean core, printed in Section 8.7, and the chapter on quotients of *Theorem Proving in Lean 4* explains it.
:::

::: solution exr:sfq-cantor
```lean
theorem F4.cantor {α : Type} (f : α → Set α) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf {x | x ∉ f x}
  have h1 : a ∈ f a ↔ a ∉ f a := by
    constructor
    · intro h
      rw [ha] at h
      exact h
    · intro h
      rw [ha]
      exact h
  by_cases h : a ∈ f a
  · exact (h1.1 h) h
  · exact h (h1.2 h)

#check @Function.cantor_surjective
```

```text
@Function.cantor_surjective : ∀ {α : Type u_1} (f : α → Set α), ¬Function.Surjective f
```

The set `{x | x ∉ f x}` is the set $D$ of F1. If `f a` is that set, then `a ∈ f a` is equivalent to its negation, and both cases give a contradiction. The statement in Mathlib is the same, for a type in any universe.
:::
