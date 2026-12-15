---
title: Structured proofs
---

A proof of ten lines can be read as a list. A proof of fifty lines needs a structure: the reader must see which facts are proved, in which order, and where each case ends. Lean has tools for this, and they are the same tools that a proof on paper uses: named steps, a reduction of the goal, and cases. This section shows them, and the rules of layout that Mathlib follows.

## Named steps: have and suffices

The tactic `have h : A := by tac` proves the fact `A` and adds it to the context with the name `h`. This is the step "first we show $A$" of a proof on paper. The tactic `suffices h : A by tac` goes the other way: it says that `A` is enough, and the block `tac` proves the goal from `h : A`. After it, the goal is `A`.

```lean
example (n : ℕ) (h : 3 ≤ n) : 9 ≤ n ^ 2 := by
  suffices h' : 3 * 3 ≤ n * n by
    rw [sq]
    exact h'
  exact Nat.mul_le_mul h h
```

The first block shows that $3 \cdot 3 \le n \cdot n$ is enough, since $n^2 = n \cdot n$ and $3 \cdot 3$ computes to $9$. The last line proves the reduced goal by multiplying the two inequalities. On paper this is "it is enough to show that $9 \le n \cdot n$, and this follows from $3 \le n$". Use `suffices` when the reduction is the idea of the proof, and `have` when a fact is.

Both tactics build the same kind of term: a proof of `A`, and a proof of the goal in which `h` names that proof. They differ in the order in which you write the two parts.

## Many goals at once

The goals made by one tactic often need the same proof. Two tools save the repetition. `all_goals tac` runs `tac` on each goal. The combinator `t <;> s` runs `t`, and then `s` on each goal that `t` made.

```lean
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : (p ∧ q) ∧ r := by
  refine ⟨⟨?_, ?_⟩, ?_⟩
  all_goals assumption
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : (p ∧ q) ∧ r := by
  refine ⟨⟨?_, ?_⟩, ?_⟩ <;> assumption
```

After the `refine`, there are three goals, which Lean names after the tactic that made them:

```text
case refine_1
p q r : Prop
hp : p
hq : q
hr : r
⊢ p

case refine_2
p q r : Prop
hp : p
hq : q
hr : r
⊢ q

case refine_3
p q r : Prop
hp : p
hq : q
hr : r
⊢ r
```

The tactic `assumption` closes a goal with a hypothesis of the same type, so it closes all three. The tactic `any_goals tac` is like `all_goals`, but it succeeds when `tac` works on at least one goal. Use these tools when the goals are alike. When each goal needs its own proof, a focus dot for each goal is clearer.

## Cases by name

The tactic `case name => tac` focuses on the goal with the name `name`, wherever it is in the list. With `induction` and `cases`, the names are those of the constructors:

```lean
example (n : ℕ) : 0 + n = n := by
  induction n
  case zero => rfl
  case succ k ih => rw [Nat.add_succ, ih]
```

The line `case succ k ih =>` also names the variables of the case: the `k` of `k + 1` and the hypothesis of induction `ih : 0 + k = k`. Without names, Lean gives them names that you cannot use in the proof, shown with a dagger in the infoview. The form `induction n with` and lines `| zero => ...` and `| succ k ih => ...`, as in @sec:tac-basic, does the same thing.

## The tree of goals

A proof by induction makes a tree: the goal at the root, and below it the goals that each tactic leaves. Here is the formula $2 \sum_{i=0}^{n} i = n(n+1)$ of F1, Chapter 7:

```lean
theorem F4.sum_id (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    ring
```

@fig:tac-goal-tree shows the goals. In the case `succ`, `Finset.sum_range_succ` takes the last term out of the sum, `mul_add` spreads the factor $2$ over the two parts, and `ih` replaces $2 \sum_{i=0}^{k} i$ by $k(k + 1)$. The goal that is left is an identity of polynomials, and `ring` proves it.

::: figure fig:tac-goal-tree {fig=f4-tac-goal-tree width=1.0}
The goals of the proof of `F4.sum_id`, with `Finset.range` written as `range`. The tactic `induction` splits the goal into the cases `zero` and `succ`, and the case `succ` has the hypothesis `ih`. Each path ends in a box with no goals. The proof text lists the tactics of this tree in the order of a walk from left to right.
:::

## A longer proof

Here is the lemma of F1 that is the first step of the proof that $\sqrt 2$ is irrational: if $n^2$ is even, then $n$ is even.

```lean
theorem F4.even_of_sq_even (n : ℤ) (h : Even (n ^ 2)) : Even n := by
  by_contra hn
  have hodd : Odd n := Int.not_even_iff_odd.mp hn
  obtain ⟨k, rfl⟩ := hodd
  have hsq : ¬Even ((2 * k + 1) ^ 2) := by
    rw [Int.not_even_iff_odd]
    exact ⟨2 * k ^ 2 + 2 * k, by ring⟩
  exact hsq h
```

The proof has the shape of the proof on paper. Suppose $n$ is not even. Then $n$ is odd, so $n = 2k + 1$. The pattern `rfl` in `obtain` puts $2k + 1$ in the place of $n$ everywhere, so `h` becomes a statement about $(2k + 1)^2$. Next, $(2k + 1)^2 = 2(2k^2 + 2k) + 1$ is odd, so it is not even. This contradicts `h`.

Each `have` states a fact with its name and its type, so a reader can follow the proof with no infoview. The proof of `hsq` is indented under it, and the reader can skip it.

## Rules of layout

Mathlib keeps a style for proofs, and its rules make a long proof easier to read:

- One tactic on each line, except for short tactics joined with `<;>` or `;`.
- A focus dot `·` for each goal when a tactic makes several goals, and the proof of each goal indented under its dot.
- A name for each hypothesis that the proof uses later, given at the place where it appears: in `intro`, `obtain`, `case` or `have`.
- A `have` with its type for each fact that a reader needs to know, and `suffices` when a reduction of the goal is the idea.
- No `show_term` or `exact?` left in a finished proof.

A proof that follows these rules is longer than a proof that does not, by a few lines. But each line says one thing, and the infoview is needed only to check a step, not to find out what the proof does.

::: check chk:tac-structure
1. Rewrite the `suffices` proof above with `have` in the place of `suffices`.
2. What is the difference between `constructor <;> assumption` and `constructor; assumption`?
3. In the proof of `F4.even_of_sq_even`, what is `h` after `obtain ⟨k, rfl⟩ := hodd`?
:::
