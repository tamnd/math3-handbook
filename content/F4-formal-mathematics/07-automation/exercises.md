---
title: Exercises
---

::: exercise exr:auto-one-tactic {level=1 lean=true}
Prove each goal with one tactic of this chapter. Say for each which tactic you chose and why.

```text
example (x : ℝ) : (x + 1) ^ 2 = x ^ 2 + 2 * x + 1 := sorry
example : (7 : ℝ) / 2 - 1 / 2 = 3 := sorry
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := sorry
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := sorry
example (x : ℝ) : 0 < Real.exp x + x ^ 2 := sorry
example (p q : Prop) : p ∧ q → q ∧ p := sorry
example : Continuous (fun x : ℝ => Real.exp x * x) := sorry
example : Nat.Prime 101 := sorry
example (x : ℝ) (hx : x ≠ 0) : 1 / x * x = 1 := sorry
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := sorry
```
:::

::: exercise exr:auto-simp-question {level=1 lean=true}
Before you run `simp?` on these goals, guess which lemmas it will print. Then run it and compare. The variables are natural numbers, `xs` is a list of natural numbers and `s` is a set.

```text
example (xs : List ℕ) : xs ++ [] = xs := by simp?
example (a : ℕ) : (a * 1 + 0) ^ 1 = a := by simp?
example (n : ℕ) : 0 < n + 1 := by simp?
example {α : Type*} (s : Set α) : s ∩ s = s := by simp?
example (a b : ℕ) : ¬ (a ≠ b) ↔ a = b := by simp?
```
:::

::: exercise exr:auto-which-tactic {level=2 lean=true}
For each goal, say which of `ring`, `linarith`, `omega` and `positivity` prove it, with a reason for each answer. Then check your answers in Lean. For the goal that none of them proves, find a tactic that does.

```text
(a b : ℝ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2
(x y : ℝ) (h : x ≤ y) : 2 * x ≤ x + y
(n : ℕ) : n - 3 ≤ n
(x y : ℝ) : 0 ≤ x ^ 2 + y ^ 2
(n : ℤ) : n % 2 = 0 ∨ n % 2 = 1
(x : ℤ) (h : x < 3) : x ≤ 2
(n : ℕ) : 0 < 2 ^ n
(a : ℝ) : a / 2 + a / 2 = a
(x : ℝ) : 0 ≤ x ^ 2 - 2 * x + 1
(n : ℕ) : n * 0 + 5 = 5
```
:::

::: exercise exr:auto-simp-lemma {level=2 lean=true}
Define `F4.triple (n : ℕ) : ℕ := 3 * n`. State and prove the lemma `F4.triple_add` that `F4.triple (a + b) = F4.triple a + F4.triple b`, and tag it with `@[simp]`. Then prove `F4.triple (a + b + c) = F4.triple a + F4.triple b + F4.triple c` with `simp`, and read the line that `simp?` prints. Why is this direction of the lemma the right one for `simp`, and what would go wrong with the other direction in the same simp set?
:::

::: exercise exr:auto-linear-combination {level=2 lean=true}
Find the coefficients and prove each goal with `linear_combination`. (a) From $x + 2y = 5$ and $3x - y = 1$, prove $x = 1$. (b) From $a = b + 1$ and $b^2 = 4$, prove $a^2 - 2a + 1 = 4$. In (b) a coefficient is not a number.
:::

::: exercise exr:auto-casts {level=2 lean=true}
Prove each statement for `n : ℕ`. (a) `((n * (n + 1) : ℕ) : ℝ) = (n : ℝ) ^ 2 + n`. (b) `((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1` with the hypothesis `1 ≤ n`, once with `push_cast` and once with `omega`. (c) Show that (b) is false without the hypothesis. (d) From `h : ((n : ℝ) - 1) ^ 2 = 0`, prove `n = 1`.
:::

::: exercise exr:auto-gcongr {level=2 lean=true}
Prove with `gcongr`: (a) $x^3 + 1 \le y^3 + 1$ from $0 \le x$ and $x \le y$; (b) $1/c \le 1/b$ from $0 < b$ and $b \le c$; (c) $e^x \le e^y$ from $x \le y$. In (b), remove the hypothesis $0 < b$ and read the goal that `gcongr` leaves. Is the statement still true without it?
:::

::: exercise exr:auto-congruence-by-hand {level=2 lean=true}
Let $f : \mathbb{N} \to \mathbb{N}$ with $f(f(f(a))) = a$ and $f(f(f(f(f(a))))) = a$. Prove $f(a) = a$ on paper, with only the rule that equal arguments give equal values. Then prove it with `grind`, and once more with two rewrites.
:::

::: exercise exr:auto-farkas-two {level=3 lean=true}
(a) Find nonnegative coefficients that give a contradiction $c \le 0$ with $c > 0$ from $2x \ge 3$ and $x \le 1$. (b) Do the same for $x + y \ge 4$, $x - y \le 0$ and $y \le 1$. (c) Eliminate $y$ from the system (b) by the method of Fourier and Motzkin, by hand, and see the contradiction in $x$. Check (a) and (b) with `linarith`.
:::

::: exercise exr:auto-simp-loop {level=3 lean=true}
The lemma `add_comm` rewrites `a + b` to `b + a`, so it seems to make `simp [add_comm]` loop. Check that `simp [add_comm]` proves `a + b = b + a` for natural numbers, and explain why it stops. Then explain why this does not help with `F4.f_eq` and `F4.g_eq` of Section 7.1, and prove `F4.f n = n` with `simp` and a set of lemmas that does not loop.
:::

::: exercise exr:auto-omega-linarith {level=3 lean=true}
Try both `omega` and `linarith` on each goal for natural numbers $a, b$: (a) $a \le (a - b) + b$; (b) $(a - b) + b = a$ with the hypothesis $b \le a$; (c) $a - (a - b) = \min(a, b)$. Explain the results from what each tactic knows about the subtraction of natural numbers. Which lemma of Mathlib proves (b) in one step?
:::

::: exercise exr:auto-ringnf-compute {level=3 compute=true}
With the program `examples/F4/ringnf` of Section 7.3, compute the number of monomials and the sum of the coefficients of the normal form of $(x_1 + \dots + x_k)^n$ for $1 \le k \le 4$ and $1 \le n \le 6$. Guess formulas, and prove them. What do they say about the time of `ring` on $(a + b + c)^n$ in @fig:auto-timing?
:::

::: exercise exr:auto-fm-compute {level=3 compute=true}
Take the system of Section 7.6: $27 \le 11x + 13y \le 45$ and $-10 \le 7x - 9y \le 4$. Eliminate $y$ by the method of Fourier and Motzkin, with the program `examples/F4/fm` or by hand, and find the interval of $x$ for rational solutions. Then check each integer $x$ in this interval for an integer $y$. What does this show, and why can `linarith` not find it?
:::

::: exercise exr:auto-nlinarith-hints {level=3 lean=true}
Prove each inequality for real numbers with `nlinarith` and as few hints as you can. Write the identity behind each hint. (a) $ab \le ((a + b)/2)^2$. (b) $ab + bc + ca \le a^2 + b^2 + c^2$. (c) $a^3 + b^3 \ge a^2 b + a b^2$ for $a, b \ge 0$. Check that (b) fails without hints.
:::

::: exercise exr:auto-aesop-rule {level=3 lean=true}
Define the odd numbers as an inductive predicate:

```lean
inductive F4.Od : ℕ → Prop
  | one : F4.Od 1
  | step (n : ℕ) : F4.Od n → F4.Od (n + 2)
```

Show that `aesop` does not prove `F4.Od 5`, and read its message. Make it succeed with the clause `(add safe constructors F4.Od)`, and read the script that `aesop?` prints. Why is a constructor of this predicate a safe rule?
:::

::: exercise exr:auto-omega-shadows {level=4 source=pugh1991}
Read the description of the dark shadow and the grey shadow in the paper of Pugh. For a lower bound $l \le a y$ and an upper bound $b y \le u$ with $a, b > 0$, the real shadow has the inequality $b l \le a u$, and the dark shadow has $a u - b l \ge (a - 1)(b - 1)$. Compute both shadows for the system of @exr:auto-fm-compute. Explain why this system needs the grey shadow, and why the `omega` of Lean at the pin of this book fails on it.
:::

::: exercise exr:auto-grind-congruence {level=4 source=nelson1980}
Read the algorithm of congruence closure of Nelson and Oppen. Run it by hand on @exr:auto-congruence-by-hand: list the terms, start with one class for each term, and write the classes after each merge. Then prove that the algorithm is sound: each equation between two terms of one class follows from the hypotheses by reflexivity, symmetry, transitivity and congruence.
:::
