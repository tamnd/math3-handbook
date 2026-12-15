---
title: Exercises
---

::: exercise exr:srch-exact-ten {level=1 lean=true}
Find a lemma for each goal with `exact?`, then replace `exact?` by the line it prints. The variables are real numbers unless the goal says otherwise. (a) $|a \cdot b| = |a| \cdot |b|$. (b) $a \le |a|$. (c) $0 < e^x$. (d) $a < b \to e^a < e^b$. (e) $0 \le \sqrt{x}$. (f) $\ln 1 = 0$. (g) for $n : \mathbb{N}$, $n < n + 1$. (h) for $m, n : \mathbb{N}$, $\gcd(m, n) \mid m$. (i) for a finite set $s$ of natural numbers, $s \subseteq t \to |s| \le |t|$. (j) $\min(a, b) \le a$.
:::

::: exercise exr:srch-loogle-five {level=1}
Write a Loogle query for each fact, run it, and give the name it finds. (a) The exponential of a sum is the product of the exponentials. (b) The logarithm is strictly increasing on $(0, \infty)$, as an `↔`. (c) A prime that divides a product divides one of the factors. (d) The absolute value of a difference is symmetric. (e) A divisor of a positive natural number is at most the number. Say for each query how many declarations passed the first step.
:::

::: exercise exr:srch-guess-family {level=1 lean=true}
The lemma `Real.add_one_le_exp` states $x + 1 \le e^x$. Guess the names of these neighbours, and check each guess with `#check`: (a) $x + 1 < e^x$ for $x \ne 0$; (b) $0 < e^x$; (c) $e^a \le e^b \leftrightarrow a \le b$; (d) $e^a < e^b \leftrightarrow a < b$.
:::

::: exercise exr:srch-rw-choose {level=1 lean=true}
Run `rw?` on the goal `(a + b) * c = c * (a + b)` for real numbers. Which lemma does it suggest, and why is it an odd choice? Which rewrite would you write yourself?
:::

::: exercise exr:srch-f1-steps {level=2 lean=true}
The proof of F1 that there are infinitely many primes takes a prime factor $p$ of $n! + 1$ and shows $p > n$. Find with the methods of this chapter a lemma for each step, and prove each goal in one line.

```text
example (n : ℕ) : 0 < n ! := sorry
example (n : ℕ) : n ! + 1 ≠ 1 := sorry
example (m : ℕ) (h : m ≠ 1) : (Nat.minFac m).Prime := sorry
example (m : ℕ) : Nat.minFac m ∣ m := sorry
example (p n : ℕ) (hp : 0 < p) (h : p ≤ n) : p ∣ n ! := sorry
```

Put `open Nat` above the goals, for the notation `n !`.
:::

::: exercise exr:srch-missing-style {level=2 lean=true}
Show that the fact $0 < x^2 + x + 1$ for real $x$ is not in Mathlib, by `exact?` and by a Loogle query. Prove it with `nlinarith` and a sum of squares. Then state it in the style of Mathlib: in its most general type, with the name of the conventions, a docstring, and in your own namespace.
:::

::: exercise exr:srch-apply-read {level=2 lean=true}
Run `apply?` on the goal `a ^ 2 + 1 < b ^ 2 + 1` for natural numbers with `h : a < b`. Among the first ten suggestions, mark those that leave a false goal. Choose one that leaves only true goals, and finish the proof.
:::

::: exercise exr:srch-worked-exp {level=2 lean=true}
N1 proves $\ln(1 + x) < x$ from $e^x > 1 + x$. Follow this route in Lean. Start from `Real.add_one_lt_exp`, and find with a search the lemma that turns $1 + x < e^x$ into $\ln(1 + x) < x$ for $1 + x > 0$. Compare the length of your proof with that of Section 6.6.
:::

::: exercise exr:srch-unify {level=2}
For each pair of a goal and the conclusion of a lemma, give the values of the unknowns that unify them, or say why there are none. (a) `a * c ≤ b * c` and `?a * ?c ≤ ?b * ?c`. (b) `2 * x = x + x` and `2 * ?a = ?a + ?a`. (c) `x + x = 2 * x` and `2 * ?a = ?a + ?a`. (d) `Real.log (x * y) = Real.log x + Real.log y` and `Real.log (?a * ?b) = Real.log ?a + Real.log ?b`. (e) `Real.log (1 + x) < x` and `Real.log ?y < ?y - 1`. Which of them can `exact?` still close, with the swap of the two sides of an equation?
:::

::: exercise exr:srch-words-translate {level=2 lean=true}
Write each fact as a Lean statement, find its lemma by any method, and give the name. (a) The composite of two injective functions is injective. (b) A prime divides a product of two natural numbers if and only if it divides one of them. (c) The square root of $x^2$ is $|x|$. (d) The sum of two continuous functions from $\mathbb{R}$ to $\mathbb{R}$ is continuous.
:::

::: exercise exr:srch-a1-fact {level=3 lean=true}
A1 proves that a linear map $T \colon V \to V$ on a space of finite dimension is injective if and only if it is surjective. Find this fact in Mathlib by search, without the name. Write down each query you tried and its result, then state the fact in Lean for a field `K` and a space `V`, and prove it with the lemma.
:::

::: exercise exr:srch-time-imports {level=3 lean=true}
Time the first `exact?` in a file on the goal `a + c ≤ b + c` for natural numbers, once with `import Mathlib` and once with `import Mathlib.Order.Basic`. Then put a second `exact?` with another goal in each file. Explain why the second search costs less than the first, with the steps of Section 6.2.
:::

::: exercise exr:srch-generalize {level=3 lean=true}
Prove $2ab \le a^2 + b^2$ for real numbers. Then find the most general type in which your proof works, state the lemma there with a name by the conventions, and search for it in Mathlib. If it is there, compare its name and its classes with yours.
:::

::: exercise exr:srch-discrimination-tree {level=4 source=lean2026librarysearch}
Read the source of library search in Lean 4 (`src/Lean/Meta/Tactic/LibrarySearch.lean` at the tag `v4.36.0`) and the discrimination trees that it uses. Explain in one page how the tree stores the conclusion of a lemma. Say why a lemma whose conclusion is only an unknown, such as `?p`, needs special care, and what the search does with an `↔`.
:::

::: exercise exr:srch-history {level=4 source=mathlib2020}
The paper on Mathlib of 2020 says that some search tactics of Lean 3 could report a trace of a successful search, so that the call could replace itself. Read that passage. Then compare it with what `exact?`, `apply?` and `simp?` print in Lean 4, and write one page on the gain and the limits of calls that replace themselves.
:::
