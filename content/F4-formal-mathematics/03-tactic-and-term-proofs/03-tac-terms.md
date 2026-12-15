---
title: Term mode
---

A tactic proof builds a term. You can also write the term yourself, with no `by`. For a short proof that follows the shape of its statement, the term is often shorter than the tactics, and it says the same thing. This section gives the forms of term that you use most in proofs.

::: definition def:tac-term-proof (Term proof) {lean="none: a form of Lean source, not a declaration"}
A **term proof** of a statement $B$ is a term of type $B$, written directly after `:=` and not produced by a list of tactics. Inside it, a part can still be given by a tactic, as `by tac`.
:::

The line between the two forms is not sharp. A term proof can hold a `by` block for one part, and a tactic proof can hold a term after `exact`. The words say where the proof starts: with a term, or with `by`.

## Pairs and functions

Chapter 2 gave the terms for the connectives: a function for $\to$ and $\forall$, a pair for $\wedge$ and $\exists$, a constructor with a tag for $\vee$. Two notations make them short. The *anonymous constructor* `⟨a, b⟩` applies the one constructor of the expected type, whatever its name: `And.intro`, `Exists.intro`, `Iff.intro` or the constructor of a structure. Lean reads the expected type to find which. A pattern in `fun` takes a pair apart at once.

```lean
example (p q : Prop) : p ∧ q → q ∧ p := fun ⟨hp, hq⟩ => ⟨hq, hp⟩
example (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

In the first line, the argument of the function is a proof of `p ∧ q`, and the pattern `⟨hp, hq⟩` names its two parts. In the second line, `h.1` and `h.2` are the two projections `And.left h` and `And.right h`. Both proofs have the same content as the tactic proof that uses `intro`, `obtain` and `constructor`, in one line.

The anonymous constructor nests. For $\exists x, P\,x \wedge Q\,x$ the term `⟨w, hp, hq⟩` stands for `⟨w, ⟨hp, hq⟩⟩`: the brackets group to the right, in the same way as the statement does.

## Cases with match

A proof by cases on $p \vee q$ is a `match` on the proof. Each line of the `match` gives one constructor of `Or` and the term for that case.

```lean
example (p q : Prop) (h : p ∨ q) : q ∨ p :=
  match h with
  | .inl hp => .inr hp
  | .inr hq => .inl hq
```

The names `.inl` and `.inr` have a dot in front: Lean finds them in the namespace of the expected type, here `Or`. The same `match` works on any inductive type, with one line for each constructor. On `ℕ` the lines are `| 0 => ...` and `| n + 1 => ...`, as in the definitions by recursion of @sec:typ-recursion.

## Rewriting with ▸

From `h : a = b` and a proof of `P a`, the term `h ▸ ha` is a proof of `P b`. The triangle rewrites the type of `ha` with the equation, in the direction that makes the types agree.

```lean
example (a b : ℕ) (P : ℕ → Prop) (h : a = b) (ha : P a) : P b := h ▸ ha
```

The triangle is the term form of `rw`. Section 3.5 shows what is under it: one use of the eliminator of the type `Eq`.

## Steps with have and show

A long term is easier to read when it is cut into named steps. The term `have h : A := t; u` proves `A` by `t`, and then gives `u`, in which `h` is a name for that proof. The term `show B from u` says the type `B` that `u` must have. Both can stand on lines of their own:

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q :=
  have hqp : q ∧ p := ⟨hq, hp⟩
  show p ∧ q from ⟨hqp.2, hqp.1⟩
```

This is a proof on paper, written as a term: first a fact, then the goal, with the reason for each. The tactics `have` and `show` of @sec:tac-basic do the same thing in tactic mode, and they build the same term.

## A tactic inside a term

Where a part of a term is hard to write, put `by` and a tactic in its place. Here the witness is a term, and the two inequalities are left to `linarith`.

```lean
example (x y : ℝ) (h : x < y) : ∃ z, x < z ∧ z < y :=
  ⟨(x + y) / 2, by linarith, by linarith⟩
```

Lean elaborates the term from the outside in. It sees that the expected type is an `∃`, so the brackets are `Exists.intro` and `And.intro`. Then it knows the type of each `by` block: `x < (x + y) / 2` and `(x + y) / 2 < y`. Each `by` block is a small tactic proof with one goal, and its term takes the place of the block.

::: example ex:tac-two-forms (One proof in two forms)
The statement $(p \to q) \to \neg q \to \neg p$ is the contrapositive of F1. As a term, it is a function of three arguments, since $\neg p$ is $p \to$ `False`:

```lean
example (p q : Prop) : (p → q) → ¬q → ¬p :=
  fun hpq hnq hp => hnq (hpq hp)
```

In tactic mode, the same proof is one `intro` for each argument and one `exact`:

```lean
example (p q : Prop) : (p → q) → ¬q → ¬p := by
  intro hpq hnq hp
  exact hnq (hpq hp)
```

The two proofs give the same proof term. The tactic proof shows the goals on the way. The term proof is shorter, and it shows that the contrapositive is a composition of functions.
:::

## Which form to use

A rule that works in practice: write a term when the proof follows the shape of the statement, and use tactics when it does not. The term `⟨h.2, h.1⟩` is clearer than four tactics. But a proof that needs a lemma search, a computation, or ten steps of rewriting is clearer in tactic mode, where the infoview shows what is left after each step. Mathlib uses both forms, often in one proof. Short terms appear in `exact` and in the arguments of lemmas, and tactics make the structure of the proof.

::: check chk:tac-terms
1. Write a term of type `p ∧ q → p ∨ q`.
2. What does the anonymous constructor `⟨x, hx⟩` mean when the expected type is `∃ n : ℕ, n > 3`? And when it is `{n : ℕ // n > 3}`?
3. In `⟨(x + y) / 2, by linarith, by linarith⟩`, how does Lean know the goal of the first `by linarith`?
:::
