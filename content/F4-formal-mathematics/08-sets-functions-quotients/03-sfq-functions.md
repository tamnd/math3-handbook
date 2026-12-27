---
title: Injections, surjections and equivalences
---

A function in Lean is a term of a type `α → β`, as in Chapter 1. This section states the properties of F1, Section 5.4 in Lean, and then meets the structure `Equiv`, which F1, Section 10.9 used to give bijections as data. The new point is the step from a bijective function to an `Equiv`: it needs the axiom of choice.

## Three properties

Mathlib defines the three properties in the namespace `Function`:

```lean
#print Function.Injective
#print Function.Surjective
#print Function.Bijective
```

```text
def Function.Injective.{u_1, u_2} : {α : Sort u_1} → {β : Sort u_2} → (α → β) → Prop :=
fun {α} {β} f => ∀ ⦃a₁ a₂ : α⦄, f a₁ = f a₂ → a₁ = a₂
def Function.Surjective.{u_1, u_2} : {α : Sort u_1} → {β : Sort u_2} → (α → β) → Prop :=
fun {α} {β} f => ∀ (b : β), ∃ a, f a = b
def Function.Bijective.{u₁, u₂} : {α : Sort u₁} → {β : Sort u₂} → (α → β) → Prop :=
fun {α} {β} f => Function.Injective f ∧ Function.Surjective f
```

They are @def:injective, @def:surjective and @def:bijective of F1. The brackets `⦃a₁ a₂⦄` make the two arguments strict implicit: Lean fills them in only when the proof of the equation `f a₁ = f a₂` follows. So for `hf : Function.Injective f` and `h : f x = f y`, the term `hf h` proves `x = y`.

Here is @prop:comp-injective of F1, that a composite of injections is injective:

```lean
example (α β γ : Type) (f : β → γ) (g : α → β)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    Function.Injective (f ∘ g) := by
  intro a₁ a₂ h
  exact hg (hf h)
```

The hypothesis `h : (f ∘ g) a₁ = (f ∘ g) a₂` is `f (g a₁) = f (g a₂)` by definition. Then `hf h : g a₁ = g a₂`, and `hg` of that is `a₁ = a₂`. Mathlib calls this lemma `Function.Injective.comp`.

To prove injectivity of a concrete map, assume the equation and solve it. To prove surjectivity, name the input, as F1 did in @ex:fun-surjective-linear:

```lean
example : Function.Injective (fun x : ℤ => x + 1) := by
  intro a b h
  simpa using h

example : Function.Surjective (fun x : ℤ => x + 1) := by
  intro b
  exact ⟨b - 1, by simp⟩

example : ¬ Function.Surjective (fun n : ℕ => n + 1) := by
  intro h
  obtain ⟨n, hn⟩ := h 0
  simp at hn
```

In the last proof, `h 0` gives an `n` with `n + 1 = 0`, and `simp` knows that this equation is false in `ℕ`. The same map is surjective on `ℤ` and not on `ℕ`: the type of the map is part of the statement, as in @pit:fun-domain-codomain-matter of F1.

## Equivalences

A proof of `Function.Bijective f` says that each `b` has an input, but it does not give the inputs as a function. Mathlib keeps a bijection as a structure that holds both directions.

::: definition def:sfq-equiv (Bundled bijection) {lean="none: the structure Equiv of Mathlib, printed below"}
For types `α` and `β`, a **bundled bijection** `e : α ≃ β` is a term of the structure `Equiv α β`. It holds a map `e.toFun : α → β`, a map `e.invFun : β → α`, and proofs `left_inv` and `right_inv` that each map undoes the other.
:::

```lean
#print Equiv
```

```text
structure Equiv.{u_1, u_2} (α : Sort u_1) (β : Sort u_2) : Sort (max (max 1 u_1) u_2)
number of parameters: 2
fields:
  Equiv.toFun : α → β
  Equiv.invFun : β → α
  Equiv.left_inv : Function.LeftInverse self.invFun self.toFun := by
    intro;
      first
      | rfl
      | ext <;> rfl
  Equiv.right_inv : Function.RightInverse self.invFun self.toFun := by
    intro;
      first
      | rfl
      | ext <;> rfl
constructor:
  Equiv.mk.{u_1, u_2} {α : Sort u_1} {β : Sort u_2} (toFun : α → β) (invFun : β → α)
    (left_inv : Function.LeftInverse invFun toFun := by intro;
      first
      | rfl
      | ext <;> rfl)
    (right_inv : Function.RightInverse invFun toFun := by intro;
      first
      | rfl
      | ext <;> rfl) :
    α ≃ β
```

The fields after `:=` have default proofs: when you omit them, Lean tries `rfl`. Here is the shift of the integers by one, with its inverse:

```lean
def F4.shift : ℤ ≃ ℤ where
  toFun x := x + 1
  invFun x := x - 1
  left_inv x := by simp
  right_inv x := by simp

#eval F4.shift 5
#eval F4.shift.symm 5
#eval (F4.shift.trans F4.shift) 5
```

```text
6
4
7
```

An `Equiv` coerces to a function, so `F4.shift 5` applies `toFun`. The inverse is `F4.shift.symm`, and `F4.shift.trans F4.shift` is the composite. @fig:sfq-equiv draws the two maps and the two proofs.

::: figure fig:sfq-equiv {fig=f4-sfq-equiv width=1.0}
The equivalence `F4.shift : ℤ ≃ ℤ`. The solid arrows are `toFun`, which adds 1, and the dashed arrows are `invFun`, which subtracts 1. The field `left_inv` says that a trip right and then back returns to the start, and `right_inv` says the same for a trip back and then right.
:::

An `Equiv` is data and not a proposition. Two terms of `α ≃ β` can differ: `ℤ ≃ ℤ` holds the identity, the shift and the negation, and all of them are different equivalences. The lemma `Equiv.ext` says that two equivalences are equal when their maps `toFun` are equal at each point.

## From a bijection to an equivalence

F1 proved @thm:bijective-iff-inverse: a function is bijective exactly when it has an inverse. In Lean the direction from an inverse to a bijection is a proof about the given maps. The other direction must build the inverse map.

::: theorem thm:sfq-bijective-equiv (A bijection gives an equivalence)
Let `f : α → β` be bijective. Then there is an `e : α ≃ β` with `e a = f a` for all `a`.
:::

::: proof
For each `b`, surjectivity gives a proof of `∃ a, f a = b`. The axiom of choice, as `Classical.choose`, takes an input from this proof. Let `invFun b` be that input. Then `f (invFun b) = b` by `Classical.choose_spec`, which is `right_inv`. For `left_inv`, the input `invFun (f a)` has the same image as `a`, so it is `a` by injectivity. ∎
:::

::: lean thm:sfq-bijective-equiv
:::

In Lean the proof is the definition:

```lean
noncomputable def F4.ofBij {α β : Type} (f : α → β) (hf : Function.Bijective f) :
    α ≃ β where
  toFun := f
  invFun b := Classical.choose (hf.2 b)
  left_inv a := hf.1 (Classical.choose_spec (hf.2 (f a)))
  right_inv b := Classical.choose_spec (hf.2 b)

example {α β : Type} (f : α → β) (hf : Function.Bijective f) (a : α) :
    F4.ofBij f hf a = f a := rfl

#print axioms F4.ofBij
```

```text
'F4.ofBij' depends on axioms: [Classical.choice]
```

The word `noncomputable` is necessary. Without it, Lean refuses the definition:

```text
error(lean.dependsOnNoncomputable): failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Classical.choose', which is 'noncomputable'
```

The statement `∃ a, f a = b` is a proposition, and by proof irrelevance (Section 3.7) all its proofs are equal. So no program can read the witness out of it, and `Classical.choose` has no code that `#eval` could run. Mathlib has this construction as `Equiv.ofBijective`. When you can write the inverse as a formula, as for `F4.shift`, write the `Equiv` by hand: then it computes, and `#eval` works.

Mathlib also has the inverse of an injective map on its range, `Function.invFun`, again by choice. For a nonempty `α` and an injective `f`, the lemma `Function.leftInverse_invFun` says `Function.invFun f (f a) = a`.

The pair of types `Fin 2 × Fin 3` and `Fin 6` both have six terms. An explicit equivalence writes a pair `(a, b)` as the number `3a + b`, and a number `k` as the pair of its quotient and its remainder by 3:

```lean
def F4.e : Fin 2 × Fin 3 ≃ Fin 6 where
  toFun p := ⟨3 * p.1.val + p.2.val, by omega⟩
  invFun k := (⟨k.val / 3, by omega⟩, ⟨k.val % 3, by omega⟩)
  left_inv p := by
    obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := p
    ext <;> simp <;> omega
  right_inv k := by
    obtain ⟨k, hk⟩ := k
    ext
    simp
    omega

#eval F4.e (1, 2)
#eval F4.e.symm 4
```

```text
5
(1, 1)
```

Each `by omega` proves a bound, such as `3 * a + b < 6` from `a < 2` and `b < 3`. Mathlib has the same equivalence for all sizes as `finProdFinEquiv`.

::: check chk:sfq-functions
1. For `hf : Function.Injective f` and `h : f 2 = f 5`, what does `hf h` prove?
2. Why must `F4.ofBij` be `noncomputable`, while `F4.shift` is not?
3. Is the map `fun n : ℕ => 2 * n` injective? Is it surjective? Give the input that a proof of surjectivity would need, or the value that has no input.
:::
