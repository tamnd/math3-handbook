---
title: Equality and rewriting
---

Most steps of a computation replace a term by an equal one. In Lean these steps are rewrites, and `rw` is the tactic that you use most. This section opens it: it shows that equality is an inductive type of Chapter 2, and that a rewrite is one use of its eliminator.

## The type Eq

The statement `a = b` is the type `Eq a b`. Lean defines it as an inductive type with one constructor:

```lean
#print Eq
```

```text
inductive Eq.{u_1} : {α : Sort u_1} → α → α → Prop
number of parameters: 2
constructors:
Eq.refl : ∀ {α : Sort u_1} (a : α), a = a
```

The one constructor `Eq.refl a` proves `a = a`, and nothing else. So the only way to build a proof of an equation is `rfl`, up to the computation of @sec:typ-defeq: `rfl : 2 + 2 = 4` checks because `2 + 2` computes to `4`. Every other proof of an equation, by a lemma or by `ring`, is in the end a term built from `rfl` and the eliminator.

The eliminator says how to use a proof of `a = b`. In words: if a property holds of `a`, and `a = b`, then it holds of `b`. This is the rule that F1 calls the substitution of equals. Lean has it in several forms. The one that `rw` uses is `Eq.mpr`, together with `congrArg`:

```lean
#check @Eq.mpr
#check @congrArg
```

```text
@Eq.mpr : {α β : Sort u_1} → α = β → β → α
@congrArg : ∀ {α : Sort u_1} {β : Sort u_2} {a₁ a₂ : α} (f : α → β), a₁ = a₂ → f a₁ = f a₂
```

`congrArg f h` turns `h : a₁ = a₂` into `f a₁ = f a₂`: equal inputs give equal outputs. `Eq.mpr` takes an equation between two types `α = β` and turns a term of `β` into a term of `α`. With `α` and `β` statements, it turns a proof of the new statement into a proof of the old one.

## What rw builds

Take the goal `a + 1 = b + 1` with `h : a = b`. The tactic `rw [h]` replaces each `a` in the goal by `b`. Then the goal is `b + 1 = b + 1`, and `rw` closes it with `rfl`, which it tries after each rewrite. `show_term` shows the term:

```lean
example (a b : ℕ) (h : a = b) : a + 1 = b + 1 := by
  show_term rw [h]
```

```text
Try this:
  [apply] exact Eq.mpr (id (congrArg (fun _a => _a + 1 = b + 1) h)) (Eq.refl (b + 1))
```

Read the term from the inside. The function `fun _a => _a + 1 = b + 1` is the goal with a hole where the `a` was; it is the *motive* of the rewrite. `congrArg` applies it to `h`, which gives a proof of `(a + 1 = b + 1) = (b + 1 = b + 1)`. The `id` changes nothing. Then `Eq.mpr` turns the proof `Eq.refl (b + 1)` of the new goal into a proof of the old goal. @fig:tac-rewrite shows the steps.

::: figure fig:tac-rewrite {fig=f4-tac-rewrite width=1.0}
What `rw [h]` does with `h : a = b`. The goal is made into a motive by abstracting `a`, and the motive applied to `b` is the new goal, which `rfl` closes. In the term, `congrArg` of the motive and `h` is an equation between the old goal and the new one. Then `Eq.mpr` turns a proof of the new goal into a proof of the old goal.
:::

::: proposition prop:tac-rw-is-eq-rec (A rewrite is an application of the eliminator of Eq) {lean="none: a fact about the terms that a tactic builds; the show_term run above shows one case"}
Let `h : a = b`, and let the goal be `P a`, where `P` is the goal with each `a` abstracted. Then `rw [h]` changes the goal to `P b`, and the term that it puts in the place of the old goal is `Eq.mpr (congrArg P h) ?new`, where `?new : P b` is the new goal. With `rw [← h]` the roles of `a` and `b` change places.
:::

::: proof
`congrArg P h` has the type `P a = P b`, and `Eq.mpr` with this equation turns a term of `P b` into a term of `P a`. So the term has the type of the old goal, and its one hole is the new goal. `Eq.mpr` is itself defined with `▸`, and the triangle stands for an application of the recursor `Eq.rec` of the inductive type `Eq`. For `rw [← h]`, the tactic uses the equation `h.symm : b = a` in the place of `h`.
:::

You can write the same term by hand. With the motive `P` given as a variable, the term needs no `id`:

```lean
theorem F4.rw_term (P : ℕ → Prop) (a b : ℕ) (h : a = b) (hb : P b) : P a :=
  Eq.mpr (congrArg P h) hb
```

A list of rewrites is a chain of these terms, one for each equation. The arrow `←` uses an equation from right to left:

```lean
example (a b c : ℕ) (h1 : a = b) (h2 : c = b) : a = c := by
  rw [h1, ← h2]
```

After `rw [h1]` the goal is `b = c`. After `rw [← h2]` each `b` is replaced by `c`, so the goal is `c = c`, and `rfl` closes it. A rewrite fails when the left side of the equation does not appear in the goal. It also rewrites every place where the left side appears, which can be more places than you want. `nth_rw` and `conv` choose the places, when this matters.

## Equal functions and equal sets

Two functions are equal when they agree at each point. This is the rule of *function extensionality*, and the tactic `funext x` applies it: it changes the goal `f = g` into `f x = g x` for a new variable `x`.

```lean
example : (fun x : ℕ => x + 0) = (fun x => x) := by
  funext x
  rfl
```

In Lean 4 function extensionality is a theorem, `funext`. It is proved from the axiom `Quot.sound` of Section 3.7. In the type theory of Chapter 2 with no axioms, it cannot be proved.

For sets, the tactic `ext x` does the same thing: two sets are equal when they have the same elements. It turns `A = B` into `x ∈ A ↔ x ∈ B`, which is the proof of F1 by "each element of one is an element of the other".

```lean
example (A B : Set ℕ) : A ∩ B = B ∩ A := by
  ext x
  constructor
  · rintro ⟨ha, hb⟩
    exact ⟨hb, ha⟩
  · rintro ⟨hb, ha⟩
    exact ⟨ha, hb⟩
```

After `ext x` the goal is:

```text
A B : Set ℕ
x : ℕ
⊢ x ∈ A ∩ B ↔ x ∈ B ∩ A
```

The tactic `rintro` is `intro` followed by `rcases` on the new hypothesis: `x ∈ A ∩ B` is a pair, so the pattern `⟨ha, hb⟩` names its two parts. The tactic `ext` works for any type with an extensionality lemma in Mathlib: functions, sets, pairs, matrices, linear maps.

The tactic `congr` goes the other way. It turns the goal `f x = f y` into `x = y`, by `congrArg`. With a number it goes that many levels down:

```lean
example (f : ℕ → ℕ) (a b : ℕ) (h : a = b) : f (a + 1) = f (b + 1) := by
  congr 1
  rw [h]
```

After `congr 1` the goal is `a + 1 = b + 1`. A bare `congr` goes further, to `a = b`, and closes it with the hypothesis `h`. Take care with `congr` when the functions are not the same: from `f x = g y` it makes the goals `f = g` and `x = y`, and the first can be false when the equation is true.

## Chains with calc

A computation on paper is a chain $a = b \le c = d$, with a reason for each step. In Lean the same chain is a `calc` block. Each line gives the next term, the relation, and a proof of the step:

```lean
example (a b : ℝ) : 2 * a * b ≤ a ^ 2 + b ^ 2 := by
  calc 2 * a * b = 2 * a * b + 0 := by ring
    _ ≤ 2 * a * b + (a - b) ^ 2 := by gcongr; positivity
    _ = a ^ 2 + b ^ 2 := by ring
```

The `_` at the start of a line stands for the right side of the line before. Lean joins the steps with the lemmas of transitivity of each pair of relations: `=` then `≤` gives `≤`, `≤` then `<` gives `<`. @fig:tac-calc-chain shows the chain. The middle step uses `gcongr`, which reduces $2ab + 0 \le 2ab + (a - b)^2$ to $0 \le (a - b)^2$, and `positivity` proves that a square is not negative.

::: figure fig:tac-calc-chain {fig=f4-tac-calc-chain width=1.0}
The `calc` proof of $2ab \le a^2 + b^2$. Each line has a relation, a term and its proof. The first and last steps are equations proved by `ring`, and the middle step is an inequality. One `≤` among the equations makes the whole chain a `≤`.
:::

A step can also be a term. In the next proof the two steps are lemmas of Mathlib, applied to the hypotheses:

```lean
example (a b : ℝ) (hab : 0 ≤ a) (h : a ≤ b) : a * a ≤ b * b :=
  calc a * a ≤ b * a := mul_le_mul_of_nonneg_right h hab
    _ ≤ b * b := mul_le_mul_of_nonneg_left h (hab.trans h)
```

The first step multiplies `a ≤ b` on the right by `a ≥ 0`, and the second multiplies it on the left by `b ≥ 0`, where `hab.trans h : 0 ≤ b` comes from transitivity. A `calc` block is a term, so this proof has no `by`. It is the form of proof that is closest to a computation on paper.

::: check chk:tac-rewrite
1. The goal is `f (a + a) = f (2 * a)`, and `h : a + a = 2 * a`. What is the motive of `rw [h]`, and what is the new goal?
2. Why does `rw [h]` with `h : x = y` fail on the goal `y + 1 = 3`? What would `rw [← h]` give?
3. What relation does the chain `a < b`, `b = c`, `c ≤ d` prove?
:::
