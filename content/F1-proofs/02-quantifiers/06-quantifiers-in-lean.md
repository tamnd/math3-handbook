---
title: Quantifiers in Lean
---

In @sec:lean a proof of $p \wedge q$ was a pair, and a proof of $p \Rightarrow q$ was a machine that turns a proof of $p$ into a proof of $q$. The quantifiers follow the same idea. A proof of "for all" is a machine that takes an object and returns a proof about it. A proof of "there exists" is a pair of a witness and a proof about the witness. This section shows both in short Lean lines. As before, the lines are for reading. You can type them into the web editor to see Lean accept them.

## For all is a function

In Lean, $\forall n \in \mathbb{N}, \; P(n)$ is written `∀ n : ℕ, P n`. Lean writes `P n` with a space in place of $P(n)$, and the colon says where the letter lives. You type `∀` as `\forall` and `ℕ` as `\N`. Here is a statement with its proof:

```lean
example : ∀ n : ℕ, n + 0 = n := fun n => rfl
```

The proof `fun n => rfl` is a function. Given a natural number `n`, it returns `rfl`, a proof of `n + 0 = n` by computation. This is the proof of @sec:for-all-there-exists for a statement with "for all": take an arbitrary `n`, and prove the claim for it. In Lean the arbitrary object is the input of the function. @fig:quant-lean-forall draws a proof `h` of `∀ n, P n` as a machine that sends each number to a proof.

::: figure fig:quant-lean-forall {fig=f1-lean-forall width=0.75}
A proof `h` of $\forall n, \; P\,n$ is a function: it sends each natural number $n$ to a proof of $P\,n$. A proof of $\exists n, \; n \cdot n = 49$ is a pair of a witness, 7, and a proof that the witness works.
:::

To use a proof of "for all", apply it to an object, as you apply a function to a number. If `h` proves `∀ n : ℕ, 0 < n + 1`, then `h 5` proves `0 < 5 + 1`:

```lean
example (h : ∀ n : ℕ, 0 < n + 1) : 0 < 5 + 1 := h 5
```

## There exists is a pair

A proof of `∃ n : ℕ, P n` is a pair in angle brackets: first the witness, then a proof that the witness has the property.

```lean
example : ∃ n : ℕ, n * n = 49 := ⟨7, rfl⟩
```

The witness is 7, and `rfl` proves `7 * 7 = 49` by computation. To use a proof `h` of "there exists", take the pair apart. The line `let ⟨n, hn⟩ := h` gives a name `n` to the witness and a name `hn` to its proof. You know nothing about `n` except what `hn` says. Here is @prop:exists-forall-implies-forall-exists in Lean, for a predicate `P` of two letters on any two domains `α` and `β`:

```lean
theorem exists_forall_imp {α β : Type} (P : α → β → Prop)
    (h : ∃ y, ∀ x, P x y) : ∀ x, ∃ y, P x y :=
  let ⟨y, hy⟩ := h
  fun x => ⟨y, hy x⟩
```

Read it as the proof in words. From `h` we get the witness `y` and a proof `hy` of `∀ x, P x y`. Now we must prove `∀ x, ∃ y, P x y`, so we give a function of `x`. For each `x` it returns the pair of the witness `y` and the proof `hy x` of `P x y`. The witness `y` is the same for each `x`. That is the master card of the opening.

The game of @ex:quant-game-integers is a short line too. The Prover's rule, answer $-x$, is the function in the proof, and `by ring` checks the algebra $x + (-x) = 0$:

```lean
example : ∀ x : ℤ, ∃ y : ℤ, x + y = 0 := fun x => ⟨-x, by ring⟩
```

## Negation and push Not

Mathlib has the swap rule of @sec:negating-quantifiers under the names `not_forall` and `not_exists`:

```lean
example (P : ℕ → Prop) : (¬ ∀ n, P n) ↔ ∃ n, ¬ P n := not_forall

example (P : ℕ → Prop) : (¬ ∃ n, P n) ↔ ∀ n, ¬ P n := not_exists
```

For longer statements, Mathlib has a tactic, `push Not`, that pushes each `¬` in as far as it goes, with the swap rule at each quantifier. Older versions of Mathlib call this tactic `push_neg`. A tactic is a command that changes the goal, the statement that is left to prove. The word `by` starts a list of tactics. Here is a proof that not every natural number is less than 5:

```lean
example : ¬ ∀ n : ℕ, n < 5 := by
  push Not
  exact ⟨5, le_refl 5⟩
```

After `push Not` the goal is `∃ n, 5 ≤ n`. The line `exact` gives the pair: the witness 5 and the proof `le_refl 5` of `5 ≤ 5`. In the same way, the second game of @ex:quant-game-integers becomes a proof that no integer $y$ has $x + y = 0$ for each $x$:

```lean
example : ¬ ∃ y : ℤ, ∀ x : ℤ, x + y = 0 := by
  push Not
  intro y
  exact ⟨1 - y, by omega⟩
```

After `push Not` the goal is `∀ y, ∃ x, x + y ≠ 0`. The tactic `intro y` takes an arbitrary `y`. Then `exact` gives the Doubter's answer $x = 1 - y$, and `omega`, a tactic for linear arithmetic over the integers, checks $(1 - y) + y \ne 0$. Chapter 3 says more about tactics.

## Exactly one

Lean writes $\exists! \, x$ as `∃! x`. A proof is a witness, a proof that it works, and a function that turns each other solution into a proof that it equals the witness:

```lean
example : ∃! x : ℕ, x + 2 = 5 := ⟨3, rfl, fun y hy => by omega⟩
```

The three parts match @def:unique-existence: the witness 3, the proof `rfl` of `3 + 2 = 5`, and for each `y` with `hy : y + 2 = 5`, a proof of `y = 3` by `omega`.

::: check chk:quant-lean
1. Write in symbols of this book the statement `∀ x : ℤ, ∃ y : ℤ, y > x`. Is it true?
2. What is the witness in `⟨4, rfl⟩ : ∃ n : ℕ, n + n = 8`?
3. After `push Not`, what is the goal of `¬ ∃ n : ℕ, ∀ m : ℕ, m ≤ n`?
:::
