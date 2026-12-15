---
title: exact?, apply? and rw?
---

When a guess fails, let Lean search. The tactics `exact?`, `apply?` and `rw?` try the declarations of the library, one after another, against the goal. This section says what they search, what they print and what they cost.

## What exact? prints

Write `exact?` in place of a step of a proof. Here are four goals. The first three give these answers on the server of this book.

```lean
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := by exact?
example (p : ℕ) (hp : p.Prime) (h2 : p ≠ 2) : Odd p := by exact?
example (x : ℝ) (hx : 0 < x) (h1 : x ≠ 1) : Real.log x < x - 1 := by exact?
```

```text
Try this:
  [apply] exact add_le_add_left h c
Try this:
  [apply] exact Nat.Prime.odd_of_ne_two hp h2
Try this:
  [apply] exact Real.log_lt_sub_one_of_pos hx h1
```

The fourth goal gives an answer and a warning:

```text
example (n : ℕ) (h : 2 ≤ n) : n < 2 ^ n := by exact?
```

```text
Try this:
  [apply] exact Nat.lt_two_pow_self
warning: Variable name `h` is not explicitly referenced.
```

@fig:srch-exact-output shows the first answer as the editor shows it. Each answer is a line of the proof. Click on it, or copy it, in place of `exact?`. The last answer does not use the hypothesis `h`: the search found a stronger lemma, $n < 2^n$ for all $n$, and the linter for unused variables then warns that `h` is not needed.

::: figure fig:srch-exact-output {fig=f4-srch-exact-output width=0.9}
The editor and the infoview after `exact?`. The goal is in the infoview under the cursor. The message `Try this:` is followed by the line of the proof that the search found, and a click on `[apply]` puts this line in the file in place of `exact?`.
:::

::: definition def:srch-library-search (Library search) {lean="none: a procedure of the elaborator, not a declaration"}
A **library search** for a goal $G$ with the hypotheses $\Gamma$ tries each declaration $c$ in scope with a type of the form $\forall x_1 \ldots x_n, C$. It replaces the variables $x_i$ by unknowns and tries to unify $C$ with $G$. When this succeeds, it tries to close each remaining hypothesis of $c$ from $\Gamma$. The tactic `exact?` succeeds when one declaration closes all of them, and `apply?` lists the declarations whose conclusion unifies with $G$.
:::

## How the search works

To try all of the 270 000 theorems of Mathlib one by one, with a full unification each time, would take hours. The search in the Lean source [@lean2026librarysearch] does it in three steps.

1. **The index.** On its first call in a process, the search reads the conclusion of each imported declaration and puts it in a tree indexed by the head symbols of the conclusion, a discrimination tree. A lemma with an `↔` goes in three times: once as it is, and once for each direction. Deprecated names are left out.
2. **The candidates.** The head symbols of the goal select from the tree the declarations whose conclusion can match. For `a + c ≤ b + c` these are the lemmas with a conclusion of the form `_ + _ ≤ _ + _`, `_ ≤ _`, and a few more. There are hundreds, not hundreds of thousands.
3. **The test.** For each candidate, the search unifies the conclusion with the goal, as in @fig:srch-unify. The new goals are the hypotheses of the lemma. The search closes them from the context, with lemmas applied again to a depth of 6. It also tries the goal with its two sides swapped.

::: figure fig:srch-unify {fig=f4-srch-unify width=1.0}
The conclusion of `add_le_add_left` unified with the goal `a + c ≤ b + c`. The unknowns `?b`, `?c` and `?a` of the lemma get the values `a`, `b` and `c` of the goal. The hypothesis of the lemma becomes the new goal `a ≤ b`, which the hypothesis `h` closes.
:::

The steps explain what `exact?` can do and what it cannot do. It finds a lemma whose conclusion is the goal up to the values of the unknowns. It does not combine two lemmas of the same weight, it does not rewrite the goal, and it does not split it. So it fails on a goal that needs two steps:

```text
example (a b : ℕ) (h : a < b) : a ^ 2 + 1 < b ^ 2 + 1 := by exact?
```

```text
error: `exact?` could not close the goal. Try `apply?` to see partial suggestions.
```

With `exact? using h`, the search keeps only the answers that use `h`. This is useful when a stronger lemma closes the goal in a way that you do not want.

## apply? and rw?

The tactic `apply?` prints the candidates of step 3 that unify with the goal, also when their hypotheses stay open. On the goal above it printed 388 suggestions on the server. The first two were these:

```text
Try this:
  [apply] refine Nat.add_lt_add ?_ ?_
  -- Remaining subgoals:
  -- ⊢ a ^ 2 < b ^ 2
  -- ⊢ 1 < 1
Try this:
  [apply] refine Nat.add_lt_add_right ?_ 1
  -- Remaining subgoals:
  -- ⊢ a ^ 2 < b ^ 2
```

The first suggestion leaves the goal `1 < 1`, which is false. The search does not check whether the new goals can be proved. Read the remaining goals of each suggestion, and take one whose goals are true and easier. The second one is good, and `Nat.pow_lt_pow_left h two_ne_zero` then closes `a ^ 2 < b ^ 2`.

The tactic `rw?` searches for an equation or an `↔` whose left or right side occurs in the goal, and prints the rewrites with the goal after each one.

```lean
example (a b : ℕ) : a * (b + 1) = a * b + a := by rw?
```

```text
Try this:
  [apply] rw [Nat.mul_add_one]
  -- no goals
```

But `rw?` tries each subterm of the goal, also a small one such as the number `1`. On the goal `Real.log (1 + x) = Real.log (x + 1)` the first answers were `rw [Real.ext_cauchy_iff]`, which turns both sides into Cauchy sequences, and `rw [MonCat.one_of]`, which rewrites the `1` by a constant of category theory. The step you need, `rw [add_comm]`, is shorter than any of them. A search tries all the names. It does not know which one is natural.

## Why the answer is safe

The search runs as a program outside the kernel, and it uses heuristics and a limit of time. This does not make the proof less safe.

::: proposition prop:srch-exact-question (A search adds no trust) {lean="none: a statement about the tactic, not about a mathematical object"}
If `exact?` closes a goal, the proof term that it builds is a term of the goal type, and the kernel checks it as it checks any other term. A wrong answer of the search is rejected by the kernel.
:::

::: proof
The search builds a term $c\,t_1 \ldots t_n$ from a declaration $c$ and terms $t_i$ for its arguments, then assigns it to the goal, as the tactic `exact` does. At the end of the declaration, the kernel checks the whole term against the stated type (@def:tac-proof-kernel). The search is a program that proposes a term. It cannot change the check of the term.
:::

So a bug in the search can only make it fail or make it slow. This is why the printed line is the right thing to keep: it is a proof that does not depend on the search at all.

## What a search costs

The first `exact?` in a process builds the index of step 1, and its time grows with the number of imported declarations. @fig:srch-cost gives the time on the server for the goal `a + c ≤ b + c` on `ℕ`, with imports of six sizes.

::: figure fig:srch-cost {fig=f4-srch-cost width=0.85}
The time to check a file on the server, against the number of modules that it imports. Hollow dots: the file with the import only. Filled dots: the same file with one `exact?` on `a + c ≤ b + c`. Each dot is the faster of two runs.
:::

With `import Mathlib.Order.Basic`, 1509 modules, the search added 5 seconds to a file that took 6. With `import Mathlib`, 11 125 modules, it added 73 seconds to 25. The server ran other jobs at the same time, so two runs of the same file can differ by a factor of two, but the trend is clear. A later search in the same file uses the tree of the first one. In our runs it took between 0.08 and 2.6 seconds (@exr:srch-time-imports).

Keep `exact?` out of a finished file. The line that it prints costs nothing to check, and it does not change when the library grows.

::: check chk:srch-library-search
1. Why does `exact?` find `Nat.lt_two_pow_self` for the goal `n < 2 ^ n` with the hypothesis `2 ≤ n`?
2. `apply?` suggests a lemma that leaves the goal `1 < 1`. What does this tell you about what `apply?` checks?
3. A friend says that `exact?` uses heuristics, so its proofs are less reliable. Answer with @prop:srch-exact-question.
:::
