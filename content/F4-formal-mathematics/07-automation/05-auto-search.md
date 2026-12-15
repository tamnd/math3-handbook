---
title: Logic and search
---

The tactics so far decide a fixed class of goals. The tactics of this section search: they apply rules to the goal, split it, and back up when a branch fails. They can prove goals of many forms, but a failure does not mean that the goal is false.

## tauto

The tactic `tauto` proves the tautologies of propositional logic, the formulas of F1, @sec:tautologies that are true for all truth values of their letters. The letters can stand for any propositions:

```lean
example (p q : Prop) : (p → q) → (¬ q → ¬ p) := by tauto
example (p q r : Prop) : (p ∨ q) ∧ r ↔ (p ∧ r) ∨ (q ∧ r) := by tauto
example (p q : Prop) : (p → q) ∨ (q → p) := by tauto
```

The third goal needs classical logic, and `tauto` uses it. `tauto` breaks the hypotheses and the goal into their parts, and closes each branch with a hypothesis. Propositional logic is decidable, so on such goals `tauto` succeeds exactly when the goal is a tautology. On $(p \to q) \to (q \to p)$ it fails with `Tactic tauto failed`, and the truth values $p$ false, $q$ true show why.

## aesop

The tactic `aesop` searches for a proof with a set of rules [@limperg2023aesop]. A rule acts on one goal and gives zero or more new goals. There are three kinds:

- normalization rules run first on each goal. The main one is `simp_all`, which simplifies the goal and all hypotheses with each other;
- safe rules never lose a provable goal, such as splitting `p ∧ q` into `p` and `q`, or introducing a variable. Aesop applies them without backtracking;
- unsafe rules can lead to a dead end, such as applying a lemma whose hypotheses may be false. Each has a success probability, such as 50%.

Aesop keeps a tree of goals, as in @fig:auto-aesop-search. At each step it expands the open goal with the highest probability, where the probability of a goal is the product of the probabilities of the unsafe rules that led to it. This is a best-first search. It ends when the root is proved: some rule applied to it leaves goals that are all proved in the same way.

::: figure fig:auto-aesop-search {fig=f4-auto-aesop-search width=1.0}
A search tree of `aesop`. Each box is a goal, and each arrow is a rule with its probability. The search expands the open goal with the highest probability first: here the goal on the left, with 0.5, fails, and the search goes on with the goal of probability 0.25, which closes. Safe rules have no number, since the search never comes back to them.
:::

Like `simp?`, `aesop?` prints the proof that it found as a script of tactics:

```lean
example {α : Type*} (s t : Set α) (x : α) (h : x ∈ s) : x ∈ s ∪ t := by
  simp_all only [Set.mem_union, true_or]
example {α : Type*} (p q : α → Prop) (h : ∀ x, p x → q x) (a : α) (ha : p a) :
    ∃ x, q x := by
  apply Exists.intro
  · apply h
    exact ha
```

These are the scripts that `aesop?` printed for the two goals. In the second, `apply Exists.intro` leaves the witness open as a metavariable. Then `apply h` leaves the goal `p ?w`, and `exact ha` fixes the witness to `a`. Mathlib adds its own rules: a lemma marked `@[aesop safe]` or `@[aesop unsafe 50%]` joins the rule set, as a simp lemma joins the simp set.

Aesop can fail where a small step helps. On the goal `s ∩ u ⊆ t ∩ u`, with `h : s ⊆ t`, it stops with `failed to prove the goal after exhaustive search`, though the goal is a lemma of Mathlib. After `intro x hx`, `aesop` proves it. Its rules did not reach the elements of the sets until `intro` gave a name to one.

## grind

The tactic `grind` collects the facts in the hypotheses and the negation of the goal, and looks for a contradiction. Its center is congruence closure [@nelson1980]. It keeps the terms in classes of terms that are known to be equal, and it merges classes by two rules. A hypothesis $s = t$ merges the classes of $s$ and $t$. If $s$ and $t$ are in one class, then so are $f(s)$ and $f(t)$. Here is an example:

```lean
example (f : ℕ → ℕ) (a b c : ℕ) (h1 : f a = b) (h2 : f b = c) (h3 : a = b) :
    f c = c := by grind
```

By `h3`, $a$ and $b$ are in one class, and by `h1` so is $f(a)$. Since $a$ and $b$ are equal, $f(a)$ and $f(b)$ are equal, and by `h2` the class gets $c$. Now the class holds $a, b, c, f(a), f(b)$. Since $c$ and $a$ are equal, $f(c)$ joins the class of $f(a)$, so $f(c) = c$. This contradicts the negated goal $f(c) \ne c$.

Around this center, `grind` has solvers for linear arithmetic over `ℤ` and over ordered fields, for commutative rings, and more. It also instantiates lemmas marked `@[grind]` when their patterns appear among the terms. The documentation of `grind` at the pin says that its solver for linear integer arithmetic is complete, and Section 7.6 shows a goal that `grind` proves and `omega` does not.

```lean
example (x y : ℤ) (h1 : x ≤ y) (h2 : y < x + 1) : x = y := by grind
example (xs : List ℕ) (h : xs ≠ []) : 0 < xs.length := by grind
```

`grind?` prints a call `grind only [...]` with the lemmas that it used. From the library, `grind` uses only the lemmas marked for it. It fails on $\sin^2 x + \cos^2 x = 1$, which `simp` proves with a simp lemma of Mathlib.

## fun_prop and continuity

The tactic `fun_prop` proves properties of functions that are closed under composition: continuity, differentiability, measurability. It splits the function into its parts, and uses the lemmas for each part and for each way to combine parts.

```lean
example : Continuous (fun x : ℝ => x ^ 2 + Real.sin x) := by fun_prop
example : Differentiable ℝ (fun x : ℝ => x ^ 2 + Real.sin x) := by fun_prop
example : Continuous (fun x : ℝ => Real.exp (x ^ 2) * Real.cos x) := by fun_prop
```

When a part needs a condition, `fun_prop` says which:

```text
example : Continuous (fun x : ℝ => 1 / x) := by fun_prop
error: `fun_prop` was unable to prove `Continuous fun x => 1 / x`

Issues:
  Failed to prove necessary assumption `∀ (x : ℝ), x ≠ 0` when applying theorem `Continuous.div₀`.
```

The function $1/x$ is not continuous at $0$ in the sense of Mathlib, where $1/0 = 0$. The older tactic `continuity` does the same work as `fun_prop` for continuity with a search by `aesop`. It is slower, and new code uses `fun_prop`.

::: check chk:auto-search
1. Is `(p → q) → (¬ p → ¬ q)` a tautology? What does `tauto` do with it?
2. In the example of `grind` above, which classes of terms do you get when you drop `h3`? Is the goal still provable?
3. Why can `aesop` fail on a true goal, while `tauto` cannot fail on a tautology?
:::
