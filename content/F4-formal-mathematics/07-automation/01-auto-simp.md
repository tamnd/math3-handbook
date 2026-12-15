---
title: simp
---

The tactic `simp` is the one that you will use most. It rewrites the goal with many lemmas at once, again and again, until no lemma applies. This section says which lemmas it uses, what it computes, and how it can go wrong.

## Rewriting until nothing changes

Chapter 3 used `rw [h]`: it finds the left side of the equation `h` in the goal and replaces it by the right side, once. `simp` does the same with a large set of lemmas, and it does not stop after one step. Here is a goal over the natural numbers:

```lean
example (a b : ℕ) : (a + 0) * 1 + 0 * b = a := by simp?
```

The question mark asks `simp` to print the lemmas that it used:

```text
Try this:
  [apply] simp only [add_zero, mul_one, zero_mul]
```

@fig:auto-simp-rewrite shows the steps. `simp` visits the expression from the inside out. It rewrites `a + 0` to `a` with `add_zero`, then `a * 1` to `a` with `mul_one`, then `0 * b` to `0` with `zero_mul`, and then the new `a + 0` to `a` with `add_zero` again. The goal is now `a = a`, which `simp` rewrites to `True` and closes.

::: figure fig:auto-simp-rewrite {fig=f4-auto-simp-rewrite width=0.6}
The steps of `simp` on `(a + 0) * 1 + 0 * b = a`. Each arrow is one rewrite, labelled with its lemma. The rewritten part is in colour. The last step turns an equation with equal sides into `True`, and then the goal is closed.
:::

The lemmas come from a set that Mathlib builds as it goes: a lemma marked with the attribute `@[simp]` joins it.

::: definition def:auto-simp-set (Simp set) {lean="none: a table of the elaborator, not a mathematical object"}
The **simp set** is the set of lemmas that `simp` uses when no list is given. Each lemma is an equation `l = r` or an equivalence `P ↔ Q`, and `simp` uses it from left to right. A lemma whose statement is a proposition `P` that is not an equation is used as `P = True`. A lemma joins the simp set when it is declared with the attribute `@[simp]`.
:::

::: definition def:auto-normal-form (Normal form) {lean="none: a property of an expression with respect to a set of rules"}
Let $R$ be a set of rewrite rules. An expression is in **normal form** for $R$ when no rule of $R$ applies to any part of it. A normal form of an expression $e$ is an expression in normal form that $e$ rewrites to in finitely many steps.
:::

So `simp` computes a normal form of the goal for the simp set, if it can. When the goal becomes `True`, the goal is closed. When the two sides of an equation get the same normal form, the equation becomes `True` too. When the goal changes but does not become `True`, `simp` leaves the new goal for you. When nothing changes, `simp` fails with the error `simp made no progress`.

Each rewrite comes with a proof: the lemma, applied at the right place. `simp` puts these proofs together into one proof term of the goal, and the kernel checks that term. So a proof by `simp` is as safe as a proof by `rw`, for the same reason as in Section 6.2.

## What simp leaves

`simp` often changes a goal without closing it. Here the simp set turns $a + 1 \le b + 1$ into $a \le b$, but it does not look at the hypotheses:

```lean
example (a b : ℕ) (h : a ≤ b) : a + 1 ≤ b + 1 := by
  simp only [add_le_add_iff_right]
  exact h
```

There are three ways to let `simp` use `h`. Give it as a rule, `simp [h]`, and `simp` rewrites `a ≤ b` to `True`. Write `simpa using h`, which simplifies the goal and `h` in the same way and then closes the goal with `h`. Or simplify `h` itself with `simp at h`. The last form is common when a hypothesis has the right content in a bad form:

```lean
example (x : ℝ) (h : 2 * x + 0 = 6 * 1) : x = 3 := by
  simp only [add_zero, mul_one] at h
  linarith
```

Some lemmas of the simp set have hypotheses. Then `simp` uses the lemma only when it can prove the hypotheses, again by simplification. For $x / x = 1$ over the real numbers, `simp` needs $x \ne 0$. With `simp [hx]` the goal closes; with plain `simp`, Lean shows the goal that remains:

```text
x : ℝ
⊢ ¬x = 0
```

## simp only and simp?

The simp set of Mathlib holds thousands of lemmas, and it grows each week. A proof by `simp` that works today can break after an update of Mathlib, when a new lemma rewrites the goal to another form. A proof by `simp only [add_zero, mul_one, zero_mul]` uses only the listed lemmas, so it does not depend on the simp set. It is also faster.

The usual way to work is this. Write `simp` and see that it closes the goal. Then write `simp?`, and replace the call by the line that it prints. Use plain `simp` only at the end of a branch of the proof, where it closes the goal. Section 7.6 comes back to this point.

## Your own simp lemmas

A lemma is a good simp lemma when its right side is simpler than its left side, so that each rewrite brings the goal nearer to a normal form. Here a definition gets a lemma that unfolds it:

```lean
def F4.double (n : ℕ) : ℕ := n + n

@[simp] theorem F4.double_eq (n : ℕ) : F4.double n = 2 * n := by
  unfold F4.double
  omega

example (n : ℕ) : F4.double n + F4.double 0 = 2 * n := by
  simp only [F4.double_eq, mul_zero, add_zero]
```

With `simp?` in the last line, Lean printed exactly the line `simp only [F4.double_eq, mul_zero, add_zero]`. Mathlib follows a convention that it calls the simp normal form. For each notion, it chooses one form as the normal one, and the simp lemmas rewrite the other forms to it. For example, `¬ (a = b)` is the normal form, and `a ≠ b` is rewritten to it. That is why the goal above was printed as `¬x = 0`.

## Loops

A set of rules can rewrite forever. Here are two lemmas that rewrite back and forth:

```lean
def F4.f (n : ℕ) : ℕ := n
def F4.g (n : ℕ) : ℕ := n
theorem F4.f_eq (n : ℕ) : F4.f n = F4.g n := rfl
theorem F4.g_eq (n : ℕ) : F4.g n = F4.f n := rfl
```

Both lemmas are true, but together they have no normal form: `F4.f n` becomes `F4.g n`, which becomes `F4.f n` again (@fig:auto-simp-loop). The call `simp [F4.f_eq, F4.g_eq]` on the goal `F4.f n = n` gives two warnings and an error:

```text
warning: Possibly looping simp theorem: `F4.f_eq`

Note: Possibly caused by: `F4.g_eq`

Hint: You can disable a simp theorem from the default simp set by passing `- theoremName` to `simp`.
error: Tactic `simp` failed with a nested error:
maximum recursion depth has been reached
use `set_option maxRecDepth <num>` to increase limit
use `set_option diagnostics true` to get diagnostic information
```

(The warning for `F4.g_eq` is the same with the names swapped.) The remedy is to keep one direction. Choose the form that you want as normal, and give only the lemma that rewrites to it. Never tag both directions with `@[simp]`. If a lemma of the simp set causes the loop, remove it from one call with `simp [-F4.g_eq]`.

::: figure fig:auto-simp-loop {fig=f4-auto-simp-loop width=0.7}
Two lemmas that rewrite back and forth. Each lemma by itself has a normal form, but together they make a cycle, and `simp` stops at its limit of recursion.
:::

Commutativity seems to give a loop of one lemma: `add_comm` rewrites `a + b` to `b + a`, and then back. `simp` handles such lemmas, which only permute the variables, in a special way. It uses them only when the result is smaller than the term before, in a fixed order on terms. So `a + b` is rewritten to `b + a` or not, but never back. With `add_comm` and `add_left_comm`, both sides of an equation of sums get the same order:

```lean
example (a b c : ℕ) : a + b + c = c + b + a := by
  simp only [add_comm, add_left_comm]
example (a b c : ℕ) : a + b + c = c + b + a := by ac_rfl
```

Without the two lemmas, `simp` fails here with `simp made no progress`, since the simp set does not contain them. The tactic `ac_rfl` proves equations that need only associativity and commutativity, and `ring` of Section 7.3 does more.

::: check chk:auto-simp
1. What does `simp` do with the goal when it gets to a normal form that is not `True`?
2. Why is `@[simp] theorem foo (n : ℕ) : 2 * n = F4.double n` a bad simp lemma, when `F4.double_eq` above is in the simp set?
3. You write `simp` in the middle of a proof, and the proof breaks after an update of Mathlib. What should you have written?
:::
