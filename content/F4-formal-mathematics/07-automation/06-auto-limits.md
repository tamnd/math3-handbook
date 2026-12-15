---
title: What automation does not do
---

Each tactic of this chapter solves a class of problems, and each has a limit. Some limits come from mathematics: no program decides all statements. Others come from time and from the way that proofs change when Mathlib changes. This section shows the limits, and what to do at each of them.

## No tactic decides everything

The classes of Sections 7.2 to 7.4 are decidable: equations of commutative rings, linear arithmetic over ordered fields, Presburger arithmetic. Arithmetic with multiplication is not, and neither is first-order logic in general. So no tactic proves every true statement, and the search tactics of Section 7.5 must stop somewhere. When they stop, the statement may still be true.

A tactic can also be incomplete inside its own class. The documentation of `omega` at the pin says: "It is not yet a full decision procedure (no "dark" or "grey" shadows)." Here is a system that shows the gap. It appears in the documentation of `grind`:

```text
example (x y : ℤ) (h1 : 27 ≤ 11 * x + 13 * y) (h2 : 11 * x + 13 * y ≤ 45)
    (h3 : -10 ≤ 7 * x - 9 * y) (h4 : 7 * x - 9 * y ≤ 4) : False := by omega
error: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  -10 ≤ 7*a - 9*b ≤ 4
  27 ≤ 11*a + 13*b ≤ 45
where
 a := x
 b := y
```

The system has the rational solution $x = y = 3/2$, so `linarith` also fails, over `ℤ` and over `ℚ`. But it has no integer solution. The elimination of Section 7.4 computes the real shadow: the projection of the set of rational solutions. Over the integers, a point of the real shadow need not lift to an integer point. The dark shadow of the Omega test of Pugh [@pugh1991] is a smaller set whose integer points always lift. When the dark shadow has no integer point and the real shadow has one, the Omega test searches the rest, the grey shadow. The `omega` of Lean stops before these steps and reports a possible counterexample. `grind` proves the goal:

```lean
example (x y : ℤ) (h1 : 27 ≤ 11 * x + 13 * y) (h2 : 11 * x + 13 * y ≤ 45)
    (h3 : -10 ≤ 7 * x - 9 * y) (h4 : 7 * x - 9 * y ≤ 4) : False := by grind
```

## Atoms

Most failures in practice have a simpler cause: the tactic treats part of the goal as an atom. For `linarith`, `Real.log x` is an atom, so it cannot prove $\ln x \le x - 1$. Give it the lemma, and it can:

```lean
example (x : ℝ) (h : 0 < x) : Real.log x ≤ x - 1 := by
  have := Real.log_le_sub_one_of_pos h
  linarith
```

For `omega`, `2 ^ n` is an atom, so it cannot prove $2n \le 2^n$ for $n \ge 2$. Here induction gives the step that `omega` lacks:

```lean
example (n : ℕ) (h : 2 ≤ n) : 2 * n ≤ 2 ^ n := by
  induction n, h using Nat.le_induction with
  | base => norm_num
  | succ k hk ih => rw [pow_succ]; omega
```

In the step, the goal is $2(k + 1) \le 2^k \cdot 2$ with the hypothesis $2k \le 2^k$. For `omega` this is linear in the atom $2^k$, and it follows. Read the error message of a failed tactic for its atoms: `omega` lists them after `where`, and `linarith` shows the hypotheses that it used.

## Time

A tactic that runs too long stops at a limit. Lean counts the work of elaboration in heartbeats, a measure of the memory that is allocated. The count is the same on every machine, so a proof that passes on one machine passes on all. The option `maxHeartbeats` sets the limit for each declaration, in thousands; the default is 200 000. With a small limit, `ring` stops on $(a + b + c)^8$:

```text
set_option maxHeartbeats 200 in
example (a b c : ℝ) : (a + b + c) ^ 8 = (c + b + a) ^ 8 := by ring
error: (deterministic) timeout at `«Mathlib.Tactic.Ring.Common.evalMulProd»`, maximum number of heartbeats (200) has been reached

Note: Use `set_option maxHeartbeats <num>` to set the limit.

Hint: Additional diagnostic information may be available using the `set_option diagnostics true` command.
```

@fig:auto-timing shows the time of four tactics on four families of goals of growing size $n$, measured on the server of this book. `ring` proves $(a + b + c)^n = (c + b + a)^n$; the normal form has $(n + 1)(n + 2)/2$ monomials, and their coefficients grow too. `linarith` proves $x_0 < x_n$ from the chain $x_0 < x_1 < \dots < x_n$, `omega` proves $x_0 + n \le x_n$ from the same chain over `ℤ`, and `grind` proves the first goal again.

::: figure fig:auto-timing {fig=f4-auto-timing width=0.9}
The time of four tactics on goals of size $n$, on a logarithmic scale, the least of three runs. `ring` expands $(a + b + c)^n$, and its time grows by a factor of about 70 from $n = 2$ to $n = 16$. The other three prove a chain of $n$ inequalities, and their times stay below a quarter of a second.
:::

The time of `ring` grows with the size of the normal form, and at $n = 16$ it needs 10 seconds. A proof that takes seconds for one step is a warning. Often a smaller problem helps: here, `congr 1` reduces the goal to $a + b + c = c + b + a$, and `ring` proves that at once. If a step is slow, find out which tactic is slow, and give it a smaller problem.

## Brittle proofs

A proof is brittle when a small change elsewhere breaks it. Automation causes two kinds of brittleness.

The first is a call of `simp` in the middle of a proof. The goal that `simp` leaves depends on the simp set, and the simp set changes with Mathlib. The next step, written for the old goal, then fails. Mathlib has a linter for such calls, and its rule is the one of Section 7.1: in the middle of a proof, use `simp only [...]`, from `simp?`, or `simpa`, which must close the goal. The same holds for `aesop?` and `grind?`, whose scripts do not depend on rule sets that change.

The second is a step that works by chance, such as `linarith` with many hypotheses in the context, where it found a certificate that you do not know. When a hypothesis is renamed or removed, the step breaks, and the message does not say why. Name the facts that matter, with `linarith [h1, h2]` or `linarith only [h1, h2]`, and the proof says what it uses.

## When to write the steps

Automation is best for the routine steps, where a reader of the proof on paper also says "by computation". Write the steps yourself when:

- the step is the idea of the proof. A proof whose main step is `nlinarith [sq_nonneg (a - b), sq_nonneg (a + b)]` hides the idea in the hints;
- the tactic is slow, as above;
- the tactic fails, and the failure shows a missing fact. Prove the fact as a lemma, as in Section 6.5, and then call the tactic with it;
- the proof should still work after the next update of Mathlib.

A good proof in Lean reads like a good proof on paper: the main steps are written out, and the routine ones are left to `simp`, `ring`, `linarith` and their friends.

::: check chk:auto-limits
1. A tactic fails on your goal. Name three different reasons, and say how you find out which one holds.
2. Why is the limit of time counted in heartbeats and not in seconds?
3. Rewrite the proof `by simp; exact h` of `a + 0 = b`, with `h : a = b`, so that it does not depend on the simp set.
:::
