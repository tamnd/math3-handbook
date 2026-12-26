---
title: Extensionality
---

In F1, two functions with the same values at each point are equal (@prop:fun-equal-functions), and two statements that imply each other are equivalent. In type theory neither fact comes free: two terms are equal by computation when they reduce to the same term, and two functions with the same values can be different terms. This section shows the two principles that close the gap, and why Lean has them.

## Function extensionality

The terms `fun x : ℕ => 0 + x` and `fun x => x` have the same value at each number. They are not equal by computation. As @sec:typ-defeq showed, the addition of `ℕ` recurses on its second argument, so `0 + x` does not reduce when `x` is a variable:

```text
example : (fun x : ℕ => 0 + x) = (fun x => x) := rfl
```

```text
error: Type mismatch
  rfl
has type
  ?m.11 = ?m.11
but is expected to have type
  (fun x => 0 + x) = fun x => x
```

::: definition def:sfq-funext (Function extensionality) {lean="none: the theorem funext of Lean core, printed below"}
**Function extensionality** is the principle that two functions `f g : (x : α) → β x` are equal when `f x = g x` for each `x : α`.
:::

In Lean it is the theorem `funext`, and the tactic `funext x` applies it:

```lean
example : (fun x : ℕ => 0 + x) = (fun x => x) := by
  funext x
  simp
```

After `funext x`, the goal is `0 + x = x` for one `x`, and `simp` proves it with the lemma `zero_add`. @fig:sfq-funext shows the two terms and their values.

::: figure fig:sfq-funext {fig=f4-sfq-funext width=1.0}
Two terms and one function. The terms `fun x => 0 + x` and `fun x => x` differ, and `rfl` does not prove them equal. Their tables of values agree at each number, and `funext` concludes that the terms are equal.
:::

In many type theories, function extensionality is an axiom. In Lean it is a theorem, and the proof uses the quotient types of Section 8.6:

```lean
#print funext
```

```text
theorem funext.{u, v} : ∀ {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}, (∀ (x : α), f x = g x) → f = g :=
fun {α} {β} {f g} h =>
  let eqv := fun f g => ∀ (x : α), f x = g x;
  let extfunApp := fun f x => f.liftOn (fun f => f x) fun x_1 x_2 h => h x;
  congrArg extfunApp (Quot.sound h)
```

::: proposition prop:sfq-funext-from-quot (Function extensionality from quotients)
`Quot.sound` and the rule of computation of `Quot.lift` prove function extensionality.
:::

::: proof
Let `f` and `g` agree at each point. Let `r` be the relation "agree at each point" on the type of functions, and form the quotient `Quot r`. Define `app : Quot r → (x : α) → β x` by `app q x = Quot.lift (fun h => h x) _ q`. The lift is allowed, since related functions have the same value at `x`. By the rule of computation, `app (Quot.mk r f) = fun x => f x`, and Lean treats this term and `f` as equal by computation (the rule η). In the same way, `app (Quot.mk r g)` is `g`. Now `Quot.sound` gives `Quot.mk r f = Quot.mk r g`, since `f` and `g` are related, so `app` of the two sides gives `f = g`. ∎
:::

::: lean prop:sfq-funext-from-quot
:::

The proof uses `Quot.sound` and no other axiom. So `#print axioms` of a theorem that uses `funext` lists `Quot.sound`, as for `F4.lift_unique` in Section 8.6. @exr:sfq-funext asks for the proof in Lean.

## Propositional extensionality

The second principle is about propositions.

::: definition def:sfq-propext (Propositional extensionality) {lean="none: the axiom propext of Lean core, checked by #check in Section 3.7"}
**Propositional extensionality** is the principle that two propositions `a b : Prop` with `a ↔ b` are equal: `a = b`.
:::

In Lean it is the axiom `propext`, the first of the three of Section 3.7. With it, an equivalence can replace one statement by another in any context:

```lean
theorem F4.and_true' (p : Prop) : (p ∧ True) = p :=
  propext ⟨fun h => h.1, fun h => ⟨h, trivial⟩⟩
```

The tactic `rw` uses `propext` when it rewrites with an equivalence. In the example below, `not_lt` is the statement `¬ a < b ↔ b ≤ a`:

```lean
theorem F4.rw_iff (a b : ℕ) (h : b ≤ a) : ¬ a < b := by
  rw [not_lt]
  exact h

#print axioms F4.rw_iff
```

```text
'F4.rw_iff' depends on axioms: [propext]
```

The proof of `Set.ext` in Section 8.1 used both principles. Two sets with the same members have predicates that agree at each `x` up to `↔`. `propext` turns each `↔` into `=`, and `funext` turns the equations at each point into an equation of predicates. Since `Set` is a structure with one field, the two sets are equal. The axioms that `#print axioms Set.ext` listed are these two.

## Why the principles are not free

In the type theory of Chapter 2 with no axioms, function extensionality is not provable. The same holds in the intensional type theory of Martin-Löf [@martinlof1984]. There are models of that theory in which two functions with the same values are not equal. So each proof assistant must choose. Lean adds quotient types with `Quot.sound` to the kernel, and function extensionality follows. Other systems add function extensionality as an axiom, or take a theory in which it is a theorem for other reasons.

The price is a loss of computation. A proof of an equation that uses `Quot.sound` or `propext` does not reduce to `rfl`, so in rare cases `decide` and `#reduce` stop on such a proof. For mathematics this price is small, and Mathlib uses both principles everywhere. For example, `Equiv.ext` proves two equivalences equal from their values, by `funext` on the maps and proof irrelevance for the proofs.

::: check chk:sfq-extensionality
1. Why does `rfl` prove `(fun x : ℕ => x + 0) = (fun x => x)` but not `(fun x : ℕ => 0 + x) = (fun x => x)`?
2. Which axiom does `#print axioms` list for a theorem whose proof uses `funext` and no other axiom?
3. How does the proof of `Set.ext` use `propext`?
:::
