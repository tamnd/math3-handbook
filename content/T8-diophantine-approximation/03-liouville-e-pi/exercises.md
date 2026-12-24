---
title: Exercises
---

::: exercise exr:dliu-digits {level=1}
Find a Liouville number whose decimals are all $0$ or $2$.
:::

::: exercise exr:dliu-linear {level=1}
Compute the integral $I(t)$ of @eq:dliu-hermite-identity for $f(x) = x$ in two ways.
:::

::: exercise exr:dliu-e-squared {level=1}
Show with @prop:dliu-hermite-fractions, but without @thm:dliu-e, that $e^2$ is irrational.
:::

::: exercise exr:dliu-shift {level=2}
Show that the sum of a Liouville number and a rational number is a Liouville number.
:::

::: exercise exr:dliu-tree {level=2}
Show without Baire's theorem that $\mathcal{L}$ is uncountable. Use a tree of digits.
:::

::: exercise exr:dliu-product {level=2}
Show that every positive number is a product of two Liouville numbers.
:::

::: exercise exr:dliu-rational-powers {level=2}
Let $a$ and $b$ be positive integers. Show with Hermite's integral that $e^{a/b}$ is irrational.
:::

::: exercise exr:dliu-degree-two {level=2}
Let $a_0, a_1, a_2$ be integers of absolute value at most $10$, and let $a_0 \neq 0$. Show that $p = 5$ or $p = 7$ is enough to prove $a_0 + a_1e + a_2e^2 \neq 0$.
:::

::: exercise exr:dliu-sine {level=2}
Show that $\sin1$ is transcendental. Use Hermite's integral with zeros at $i, 2i, \dots, mi$.
:::

::: exercise exr:dliu-chebyshev-quotient {level=2}
Show that $\frac{(30n)!\,n!}{(15n)!\,(10n)!\,(6n)!}$ is an integer for each $n \geq 1$.
:::

::: exercise exr:dliu-maximum {level=2}
Find the maximum of $\frac{x(1-x)y(1-y)}{1-xy}$ on the open unit square with partial derivatives.
:::

::: exercise exr:dliu-binomial-sum {level=2}
Show that the number $b_n$ of @thm:dliu-beukers is also $\sum_{k=0}^{n}(-1)^{n+k}\binom nk\binom{n+k}k^2$.
:::

::: exercise exr:dliu-pi-and-e {level=2}
Show that at least one of the numbers $\pi + e$ and $\pi e$ is transcendental.
:::

::: exercise exr:dliu-two-bases {level=3}
In @lem:dliu-sequence let only $s^{n(1+o(1))} \leq \lvert b_n\xi - a_n\rvert \leq r^{n(1+o(1))}$ be known, with $0 < s \leq r < 1$. Show that $\mu(\xi) \leq \frac{\log R + \log(1/s)}{\log(1/r)}$.
:::

::: exercise exr:dliu-log-two {level=3}
Let $P_n$ be the polynomial @eq:dliu-legendre. Use $\int_0^1\frac{P_n(x)}{1+x}\,dx$ to show that $\mu(\log2) \leq 5.37$.
:::

::: exercise exr:dliu-e-not-liouville {level=4}
Show with only the case $m = 1$ of Hermite's fractions that $\mu(e) = 2$. In particular $e$ is not a Liouville number.
:::

::: exercise exr:dliu-least-prime {level=2 compute=true}
Write a program that finds the least prime for which the bound @eq:dliu-e-small proves $P(e) \neq 0$. Test it for $x^2 - 3x + 1$, $3x - 8$ and $7x - 19$.
:::

::: exercise exr:dliu-lean {level=2 lean=true}
Prove Hermite's identity for a real polynomial in Lean. In Mathlib `f.sumIDeriv` is the sum $F$ of all derivatives.

```lean
import Mathlib.Algebra.Polynomial.SumIteratedDerivative
import Mathlib.Analysis.Calculus.Deriv.Polynomial
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Topology.Algebra.Polynomial

example (f : Polynomial ℝ) (t : ℝ) :
    ∫ u in (0 : ℝ)..t, Real.exp (t - u) * f.eval u =
      Real.exp t * f.sumIDeriv.eval 0 - f.sumIDeriv.eval t := by
  sorry
```
:::
