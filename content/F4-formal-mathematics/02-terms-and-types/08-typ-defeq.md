---
title: Definitional equality
---

Some equations Lean proves by `rfl`, and some need a proof. The line between them is not the line between easy and hard facts: `n + 0 = n` is `rfl`, and `0 + n = n` is not. This section says where the line runs, and why.

## Equal by computation

Lean computes with terms by a few rules. A name defined by `def` can be replaced by its definition. A function `fun x => b` applied to `a` becomes `b` with `a` in place of `x`. A recursor applied to a term built by a constructor becomes the case for that constructor. Two terms are equal by computation when these rules bring them to the same term.

::: definition def:typ-definitional-equality (Definitional equality) {lean="none: a relation of the kernel, not a proposition of Lean"}
Two terms are **definitionally equal** when the rules of computation (unfold a definition, apply a `fun` to its argument, compute a recursor on a constructor) bring them to the same term. The kernel decides this relation when it checks types. If `a` and `b` are definitionally equal, then `rfl : a = b`.
:::

@fig:typ-defeq-unfold shows the steps for `2 + 2`. Addition on `ℕ` is defined by recursion on the second argument, with `m + 0 = m` and `m + (n + 1) = (m + n) + 1`. So `2 + 2` computes to `4`, and `rfl` proves `2 + 2 = 4`.

::: figure fig:typ-defeq-unfold {fig=f4-typ-defeq-unfold width=1.0}
The term `2 + 2` computed step by step. The second argument `2` is `succ 1`, so the rule for `succ` applies and gives `succ (2 + 1)`. The same rule gives `succ (succ (2 + 0))`, and the rule for `0` gives `succ (succ 2)`, which is `4`. Each step is one rule of computation.
:::

```lean
example : 2 + 2 = 4 := rfl
example (n : ℕ) : n + 0 = n := rfl
example (n : ℕ) : n + 1 = Nat.succ n := rfl
example : (fun x : ℕ => x * x) 7 = 49 := rfl
```

In the second line `n` is a variable, and still the rule for `0` applies, since it looks only at the second argument. The same rule does not help with `0 + n`: the second argument is `n`, which is neither `0` nor `succ` of a term, so the computation stops.

```text
example (n : ℕ) : 0 + n = n := rfl
```

Lean rejects this line with an error.

```text
error: Type mismatch
  rfl
has type
  ?m.9 = ?m.9
but is expected to have type
  0 + n = n
```

The term `?m.9` is a hole that Lean failed to fill: no single term `a` makes `a = a` the same as `0 + n = n` by computation.

## A proof by induction

The statement `0 + n = n` is true for each `n`, but its proof needs induction: the two sides are equal for each value of `n`, but not by computation with `n` unknown.

::: proposition prop:typ-zero-add (Zero on the left)
For each `n : ℕ`, `0 + n = n`.
:::

::: proof
By induction on `n`. At `0`, `0 + 0 = 0` by computation. If `0 + k = k`, then `0 + (k + 1)` computes to `(0 + k) + 1`, which is `k + 1` by the hypothesis. As a term, this is `Nat.rec` with the motive `fun n => 0 + n = n`, as in @sec:typ-recursion; as a tactic proof, it is `induction`.

```lean
theorem F4.zero_add (n : ℕ) : 0 + n = n :=
  Nat.rec (motive := fun n => 0 + n = n) rfl
    (fun _ ih => congrArg (· + 1) ih) n

theorem F4.zero_add' (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]
```
:::

::: lean prop:typ-zero-add
:::

In the step of the term proof, `congrArg (· + 1) ih` has the type `0 + k + 1 = k + 1`, and the goal is `0 + (k + 1) = k + 1`. The two types differ, but they are definitionally equal, so the kernel accepts the term. Much of the work of a proof assistant goes into such checks.

## Two kinds of equality

So Lean has two equalities. Definitional equality is a relation that the kernel decides by computation, and you never prove it; you use it, often without seeing it. The equality `a = b` is a proposition, a type in `Prop`, with proofs: `rfl` when the two sides are definitionally equal, and a longer proof otherwise. Each definitional equality gives a proof of the proposition, but not each proof of the proposition comes from a definitional equality.

The choice of a definition moves the line. Had addition been defined by recursion on the first argument, `0 + n = n` would be `rfl` and `n + 0 = n` would need induction. Mathlib states the equations it needs as lemmas, such as `Nat.zero_add` and `Nat.add_zero`, so that a proof does not depend on such a choice. Use `rfl` for computations, and use lemmas for facts.

## Deciding by computation

The command `#reduce` shows the result of the computation, and the tactic `decide` proves a statement whose truth can be computed. The tactic finds an algorithm for the statement, runs it in the kernel, and checks that the answer is "true".

```lean
#reduce (fun x : ℕ => x + 1) 2
#reduce fun n : ℕ => n + 0
example : 10 ∣ 100 := by decide
example : ∀ k < 5, k * k < 30 := by decide
```

```text
3
fun n => n
```

A statement about all natural numbers has no such algorithm, and `decide` does not prove it; that is the work of induction. A computation can also be too long for the kernel. The kernel of Lean computes with numerals in binary, so `2 ^ 64` is quick, but `decide` on a statement over a thousand cases can still run out of time. Chapter 7 shows tactics that do such work in better ways.

::: check chk:typ-defeq
1. Which of these does `rfl` prove: `3 * 1 = 3`, `1 * n = n` with `n : ℕ`, `n * 1 = n` with `n : ℕ`? Multiplication on `ℕ` is defined by recursion on the second argument, with `m * 0 = 0` and `m * (n + 1) = m * n + m`.
2. Why does `rfl` not prove `0 + n = n`, though the statement is true for each value of `n`?
3. Does `decide` prove `∀ n : ℕ, n + 0 = n`? Why?
:::
