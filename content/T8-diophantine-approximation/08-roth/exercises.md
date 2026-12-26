---
title: Exercises
---

::: exercise exr:drot-quadratic {level=1}
Prove Roth's theorem for a quadratic irrational $\alpha$ without the machinery of this chapter: show that $\lvert\alpha - p/q\rvert > c/q^2$ for all fractions, with $c > 0$ depending on $\alpha$.
:::

::: exercise exr:drot-index-example {level=1}
Compute the index of $(x - 1)^2(y - 1)$ at $(1, 1)$ for $d = (2, 1)$, $d = (1, 1)$ and $d = (3, 3)$.
:::

::: exercise exr:drot-three-power {level=1}
Show that $\xi = \sum_{k\geq0}2^{-3^k}$ is transcendental, and that it is not a Liouville number.
:::

::: exercise exr:drot-epsilon-zero {level=1}
Show that @thm:drot-roth becomes false for every algebraic irrational $\alpha$ if $\varepsilon = 0$.
:::

::: exercise exr:drot-thue-equation {level=2}
Show that $x^4 - 2y^4 = x + y$ has only finitely many solutions in integers.
:::

::: exercise exr:drot-almost-all {level=2}
Use the theorem of Khinchin of Chapter 11 to show that for almost every real $\alpha$ the inequality $\lvert\alpha - p/q\rvert < 1/(q^2\log q)$ has infinitely many solutions with $q \geq 2$, and $\lvert\alpha - p/q\rvert < 1/(q^2(\log q)^{1+\varepsilon})$ only finitely many for each $\varepsilon > 0$.
:::

::: exercise exr:drot-count-one {level=2 lean=true}
Prove @lem:drot-counting for $m = 1$ directly: for $d \geq 1$ and $0 \leq \varepsilon \leq \frac12$, at most $e^{-2\varepsilon^2}(d + 1)$ integers $i$ with $0 \leq i \leq d$ satisfy $i \leq (\frac12 - \varepsilon)d$. Then prove it in Lean.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp

example (d : ℕ) (hd : 1 ≤ d) (ε : ℝ) (h0 : 0 ≤ ε) (h1 : ε ≤ 1 / 2) :
    (((Finset.range (d + 1)).filter (fun i : ℕ => (i : ℝ) ≤ (1 / 2 - ε) * d)).card : ℝ)
      ≤ Real.exp (-2 * ε ^ 2) * (d + 1) := by
  sorry
```
:::

::: exercise exr:drot-chebyshev {level=2}
Prove a weaker counting lemma with Chebyshev's inequality: for $\varepsilon > 0$ the share of the points of the box with $\sum_h i_h/d_h \leq m(\frac12 - \varepsilon)$ is at most $1/(4\varepsilon^2m)$. Is it enough for the proof of Roth's theorem?
:::

::: exercise exr:drot-expansion {level=2}
Let $P \in \mathbb{Z}[x_1, \dots, x_m]$ have degree at most $d_h$ in $x_h$, and let $r = (p_1/q_1, \dots, p_m/q_m)$. Show that $q_1^{d_1}\cdots q_m^{d_m}\partial_JP(r)$ is an integer for every $J$, and that $\lvert\partial_JP(r)\rvert \leq 2^{d_1+\dots+d_m}H(P)\prod_h\max(1, \lvert r_h\rvert)^{d_h}$.
:::

::: exercise exr:drot-derivative-index {level=2}
Show that rule 3 of @prop:drot-index-rules can be strict, with $P = x^2 + y$ at $(0, 0)$ and $d = (2, 2)$. Show that in one variable it is an equality when the order of the zero is at least $j$.
:::

::: exercise exr:drot-wronskian-three {level=2}
Find multi-indices with a nonzero generalized Wronskian for $x$, $y$ and $xy$ in $\mathbb{Q}[x, y]$. Show that every generalized Wronskian of $x + y$, $x - y$ and $x$ is $0$.
:::

::: exercise exr:drot-char-p {level=2}
Show that @lem:drot-wronskian fails over a field of characteristic $p > 0$.
:::

::: exercise exr:drot-lemma-one {level=2}
For $m = 1$, show that Roth's lemma is Gauss's lemma in this form: if $(qx - p)^k$ divides $P \in \mathbb{Z}[x]$, $P \neq 0$, with $\gcd(p, q) = 1$, then $q^k \leq H(P)$. Show that $P = (qx - p)^k$ with $0 \leq p \leq q$ has $q^k \leq H(P) \leq (2q)^k$, so that the bound is sharp up to the factor $2^k$.
:::

::: exercise exr:drot-ten-power {level=2}
Show with Roth's theorem that $\sum_{k\geq1}10^{-\lfloor2.5^k\rfloor}$ is transcendental. Why does Roth's theorem not suffice for $\sum_k10^{-\lfloor1.5^k\rfloor}$?
:::

::: exercise exr:drot-tower {level=3}
Let $\alpha$ be an algebraic irrational with convergents $p_n/q_n$. Show that for each $\varepsilon > 0$ we have $\log\log q_n \leq \varepsilon n$ for all large $n$.
:::

::: exercise exr:drot-decreasing-degrees {level=3}
Show that @thm:drot-roth-lemma becomes false for $m = 2$ without hypothesis 2: with $d_1 = d_2 = d$ and $P = (x_1 - x_2)^d$ all other hypotheses can hold for fractions $p/q$ with large $q$, while the index is $1$.
:::

::: exercise exr:drot-window {level=4}
Let $\alpha$ be algebraic of degree $n \geq 2$ and $0 < \varepsilon \leq 1$. Show that @eq:drot-roth has at most $1 + \log k/\log(1 + \varepsilon/2)$ solutions in lowest terms with $Q \leq q \leq Q^k$, if $Q$ is large enough in terms of $\alpha$ and $\varepsilon$. Then let $\alpha$ be an algebraic integer. Use the proof of Section 8.7 to show that all solutions with large $q$ lie in at most $m - 1$ windows $[Q, Q^{2/\omega}]$.
:::

::: exercise exr:drot-cube-root-compute {level=2 compute=true}
Compute the first $40$ partial quotients of $\sqrt[3]2$ with the method of Section 8.9, the first three by hand and the others with a computer. Then find the exponents of the convergents from them with @thm:dcfr-exponent, and compare with @fig:drot-convergents.
:::
