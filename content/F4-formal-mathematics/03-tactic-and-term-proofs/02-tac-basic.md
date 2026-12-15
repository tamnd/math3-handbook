---
title: The basic tactics
---

About twenty tactics do most of the work in the proofs of this book. This section goes through them in groups, in the order of the rules of logic. For each, it gives the change in the goal and the piece of term that the tactic writes. The terms come from `show_term`, which Section 3.4 explains; here it is enough to read them.

## intro, exact and apply

A goal $p \to r$ asks for a function. The tactic `intro hp` starts one: it writes `fun hp => ?m` and moves `hp : p` into the context, so the new goal is `r`. The tactic `exact t` closes the goal with the term `t`, when `t` has the type of the target. The tactic `apply f` works backwards: when `f : q → r` and the target is `r`, it writes `f ?m` and leaves the goal `q` for the argument.

```lean
theorem F4.imp_trans (p q r : Prop) (hpq : p → q) (hqr : q → r) : p → r := by
  intro hp
  apply hqr
  apply hpq
  exact hp
```

The goals after `intro hp` and after `apply hqr` are these; @fig:tac-intro-apply shows the change.

```text
p q r : Prop
hpq : p → q
hqr : q → r
hp : p
⊢ r
p q r : Prop
hpq : p → q
hqr : q → r
hp : p
⊢ q
```

::: figure fig:tac-intro-apply {fig=f4-tac-intro-apply width=1.0}
The goal before and after `intro hp` and `apply hqr`, with the variables `p q r : Prop` not shown. `intro` moves the left side of the arrow into the context. `apply hqr` matches the end `r` of `hqr : q → r` with the target, and leaves the premise `q` as the new goal.
:::

After `apply hpq` the goal is `p`, and `exact hp` closes it. The term has a `fun` for the `intro` and an application for each `apply`:

```lean
#print F4.imp_trans
```

```text
theorem F4.imp_trans : ∀ (p q r : Prop), (p → q) → (q → r) → p → r :=
fun p q r hpq hqr hp => hqr (hpq hp)
```

When `f` has several premises, `apply f` leaves one goal for each premise that it cannot find from the target. So `apply` is the rule of F1 "to prove $r$, it is enough to prove the premises of a theorem that ends in $r$". The tactic `intro` also works on a goal `∀ x, P x`, since it is a function type too: `intro x` gives a new variable `x` and the goal `P x`. It takes several names at once, as in `intro x hx`.

## constructor, refine and use

The tactic `constructor` applies the first constructor of the target type that fits, and leaves a goal for each argument. On `p ∧ q` it writes `And.intro ?left ?right`, as in Section 3.1. On `p ↔ q` it writes `Iff.intro` and leaves the two directions.

The tactic `refine t` is `exact t` with holes: each `?_` in `t` becomes a new goal. So `refine ⟨?_, ?_⟩` does what `constructor` does on `p ∧ q`, and gives the goals the names `refine_1` and `refine_2`. With `refine` you can give a part of the term and leave the rest.

The tactic `use w` proves a goal `∃ x, P x` with the witness `w`. It leaves the goal `P w`, but first it tries to close it with `rfl`. Here the goal `7 * 7 = 49` closes at once:

```lean
example : ∃ n : ℕ, n * n = 49 := by
  use 7
```

The term is `Exists.intro 7 (Eq.refl (7 * 7))`: the witness, and a proof that `7 * 7` is equal to itself, which checks because `7 * 7` computes to `49`.

## Taking hypotheses apart: obtain and rcases

A hypothesis `h : ∃ x, P x ∧ (Q x ∨ R x)` holds three pieces: a witness, a proof of `P x`, and a proof of an `∨`. The tactic `obtain` with a pattern takes it apart in one line. The pattern `⟨x, hp, hq | hr⟩` names the parts, and the bar splits the `∨` into two cases.

```lean
example (P Q R : ℕ → Prop) (h : ∃ x, P x ∧ (Q x ∨ R x)) :
    ∃ x, P x ∧ (R x ∨ Q x) := by
  obtain ⟨x, hp, hq | hr⟩ := h
  · exact ⟨x, hp, Or.inr hq⟩
  · exact ⟨x, hp, Or.inl hr⟩
```

After the `obtain` there are two goals, one for each side of the `∨`, as @fig:tac-rcases-pattern shows:

```text
case inl
P Q R : ℕ → Prop
x : ℕ
hp : P x
hq : Q x
⊢ ∃ x, P x ∧ (R x ∨ Q x)

case inr
P Q R : ℕ → Prop
x : ℕ
hp : P x
hr : R x
⊢ ∃ x, P x ∧ (R x ∨ Q x)
```

::: figure fig:tac-rcases-pattern {fig=f4-tac-rcases-pattern width=1.0}
How the pattern `⟨x, hp, hq | hr⟩` takes apart `h : ∃ x, P x ∧ (Q x ∨ R x)`. The brackets split the `∃` and the `∧` into three parts and name them. The bar splits the `∨` into two goals, `inl` and `inr`, which differ only in the last hypothesis.
:::

The term uses the eliminators of the three types, one inside the other:

```text
Try this:
  [apply] exact Exists.casesOn h fun x h =>
    And.casesOn h fun hp right =>
      Or.casesOn right (fun hq => Exists.intro x ⟨hp, Or.inr hq⟩) fun hr => Exists.intro x ⟨hp, Or.inl hr⟩
```

The tactic `rcases h with ⟨x, hp, hq | hr⟩` is the same as the `obtain` line. The form `obtain ⟨x, hx⟩ := t` also takes apart a term `t` that is not a hypothesis yet, such as a lemma applied to arguments.

## left, right and exfalso

On a goal `p ∨ q`, the tactic `left` chooses the left side and `right` the right side. They write `Or.inl ?m` and `Or.inr ?m`. On any goal, `exfalso` changes the target to `False`: it writes `False.elim ?m`, since a proof of `False` proves anything.

```lean
example (p q : Prop) (hq : q) : p ∨ q := by
  right
  exact hq
example (p q : Prop) (hp : p) (hnp : ¬p) : q := by
  exfalso
  exact hnp hp
```

The terms are `Or.inr hq` and `False.elim (hnp hp)`. In the second proof, `hnp : ¬p` is a function from proofs of `p` to proofs of `False`, so `hnp hp : False`.

## by_contra and push Not

The tactic `by_contra h` starts a proof by contradiction: it adds the negation of the target as `h` and makes the target `False`. Here it proves that a number below each positive $\varepsilon$ is at most $0$.

```lean
example (x : ℝ) (h : ∀ ε > 0, x ≤ ε) : x ≤ 0 := by
  by_contra hx
  push Not at hx
  have h2 := h (x / 2) (by linarith)
  linarith
```

After `by_contra hx` the hypothesis is `hx : ¬x ≤ 0`. The tactic `push Not at hx` pushes the negation inward, by the rules of F1 for negation, and gives `hx : 0 < x`:

```text
x : ℝ
h : ∀ ε > 0, x ≤ ε
hx : ¬x ≤ 0
⊢ False
x : ℝ
h : ∀ ε > 0, x ≤ ε
hx : 0 < x
⊢ False
```

Then `h2 : x ≤ x / 2` comes from `h` at $\varepsilon = x/2$, and `linarith` finds the contradiction with $0 < x$. The tactic `push Not` was called `push_neg` in earlier versions of Mathlib. In the version of this book, `push_neg` still works but gives a warning that asks for `push Not`.

The term of `by_contra` is `Classical.byContradiction fun hx => ?m`, or `Decidable.byContradiction` when the statement has a decision procedure; here the order on `ℝ` has one, by classical logic. The term of the rest of this proof is long. `show_term` prints 200 lines for it, almost all of them the steps that `linarith` and `ring` found. A short tactic can stand for a long term.

## specialize, have and show

The tactic `specialize h a` replaces a hypothesis `h : ∀ x, P x` by `h : P a`. It writes no new term: in the final term, `h a` stands where the proof uses `h`.

```lean
example (f : ℕ → ℕ) (h : ∀ n, f n = n + 1) : f 2 = 3 := by
  specialize h 2
  exact h
```

After `specialize h 2` the hypothesis is `h : f 2 = 2 + 1`, and `exact h` closes the goal `f 2 = 3`, since `2 + 1` computes to `3`. The term is `h 2`.

The tactic `have h : A := t` adds a hypothesis `h : A` with the proof `t`, and `have h : A := by tac` adds one with a tactic proof. The tactic `show B` changes the target to `B`, which must be the same as the target up to computation. It is a check for the reader, and it fails when `B` is not the target:

```lean
example (a b : ℕ) (h1 : a ≤ b) (h2 : b ≤ a + 0) : a = b := by
  have h3 : b ≤ a := by simpa using h2
  show a = b
  omega
```

With `show b = a` in the place of `show a = b`, Lean stops:

```text
error: `show` tactic failed, pattern
  b = a
is not definitionally equal to target
  a = b
```

## cases and induction

The tactic `cases n` splits on the constructors of the type of `n`. For a natural number the cases are `zero` and `succ k`. The tactic `induction n` does the same and adds the hypothesis of induction in the case `succ`. Its term is an application of the recursor of @sec:typ-recursion; `#print` shows `Nat.recAux`, a form of `Nat.rec`. In the form `induction n with`, each line names a case and its variables:

```lean
theorem F4.lt_two_pow (n : ℕ) : n < 2 ^ n := by
  induction n with
  | zero => norm_num
  | succ k ih =>
    rw [pow_succ]
    omega
```

In the case `succ`, the goal before and after the rewrite is:

```text
case succ
k : ℕ
ih : k < 2 ^ k
⊢ k + 1 < 2 ^ (k + 1)
case succ
k : ℕ
ih : k < 2 ^ k
⊢ k + 1 < 2 ^ k * 2
```

The lemma `pow_succ` says that $a^{n+1} = a^n \cdot a$. After the rewrite, `omega` sees `2 ^ k` as one unknown $y$. From $k < y$ it gets $k + 1 \le y$, and $y \ge 1$ gives $k + 1 < 2y$. The tactic `cases` works on any inductive type, and on hypotheses too: `cases h` on `h : p ∨ q` gives the two cases `inl` and `inr`.

## The tactics and their terms

The table lists the tactics of this section with the piece of term that each one writes. A hole `?m` is a new goal.

| tactic | goal before | piece of term |
| --- | --- | --- |
| `intro h` | `A → B` | `fun h => ?m` |
| `exact t` | `A` | `t` |
| `apply f` | `B`, with `f : A → B` | `f ?m` |
| `constructor` | `A ∧ B` | `And.intro ?left ?right` |
| `refine ⟨?_, ?_⟩` | `A ∧ B` | `⟨?m₁, ?m₂⟩` |
| `use w` | `∃ x, P x` | `Exists.intro w ?m` |
| `obtain ⟨x, hx⟩ := h` | any | `Exists.casesOn h fun x hx => ?m` |
| `left`, `right` | `A ∨ B` | `Or.inl ?m`, `Or.inr ?m` |
| `exfalso` | any | `False.elim ?m` |
| `by_contra h` | `A` | `byContradiction fun h => ?m` |
| `specialize h a` | any | `h a` in the place of `h` |
| `induction n` | `P n` | an application of `Nat.rec` |

The tactics `rw` and `calc` are in Section 3.5, and the tactics that search, such as `simp`, `linarith` and `omega`, are in Chapter 7. Their terms are not short, but the idea is the same: a tactic writes a term with holes, and the holes are the new goals.

::: check chk:tac-basic
1. Which goals are left after `apply h` when `h : p → q → r` and the target is `r`?
2. The target is `∃ n : ℕ, n + 2 = 5`. What does `use 3` leave?
3. Write a pattern for `obtain` that takes apart `h : (p ∧ q) ∨ r` into two cases.
:::
