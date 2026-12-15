---
title: Exercises
---

::: exercise exr:fcomp-values {level=1}
Let $f(x) = 2x - 1$ and $g(x) = x^2 + 1$. Compute.

(a) $(g \circ f)(3)$ (b) $(f \circ g)(3)$ (c) $(f \circ f)(3)$ (d) $(g \circ g)(1)$ (e) $(f \circ g)(-2)$ (f) $(g \circ f)(0)$
:::

::: exercise exr:fcomp-formulas {level=1}
Let $f(x) = 3x + 2$ and $g(x) = x^2 - 1$. Find formulas for $g \circ f$, $f \circ g$, $f \circ f$ and $g \circ g$. Expand each formula.
:::

::: exercise exr:fcomp-table {level=1}
The functions $f$ and $g$ on $\{1, 2, 3, 4\}$ have these values.

| $x$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| $f(x)$ | 3 | 1 | 4 | 2 |
| $g(x)$ | 2 | 4 | 3 | 1 |

(a) Make the tables of $g \circ f$, $f \circ g$ and $f \circ f$.

(b) Find $f^4(x)$ for each $x$.
:::

::: exercise exr:fcomp-graph-read {level=1}
Use the graphs of @fig:fcomp-read. Find $(f \circ g)(0)$, $(f \circ g)(4)$, $(g \circ f)(2)$, $(f \circ f)(0)$ and $(g \circ g)(1)$.
:::

::: exercise exr:fcomp-fixed {level=1}
Find all fixed points.

(a) $f(x) = x^2 - 2x$ (b) $f(x) = 3x - 4$ (c) $f(x) = \frac1x$ (d) $f(x) = x^3$
:::

::: exercise exr:fcomp-iterate-values {level=1}
Let $f(x) = 3x - 2$.

(a) Compute $f(2)$, $f^2(2)$ and $f^3(2)$.

(b) Find formulas for $f^2(x)$ and $f^3(x)$. Compare $f^2(x)$ with $\big(f(x)\big)^2$.
:::

::: exercise exr:fcomp-domain {level=2}
Find $g \circ f$ and $f \circ g$ with their domains.

(a) $f(x) = \sqrt x$ and $g(x) = \frac{1}{x - 4}$

(b) $f(x) = \sqrt{x - 1}$ and $g(x) = x^2$
:::

::: exercise exr:fcomp-decompose {level=2}
Write each function as $g \circ f$ with neither $f$ nor $g$ equal to the identity. In (e), use three machines.

(a) $(x^2 - 3x)^4$ (b) $\sqrt{5 - 2x}$ (c) $\frac{1}{(x^2 + 1)^3}$ (d) $(x + 1)^2 + 3(x + 1) - 2$ (e) $\sqrt{1 + (x - 2)^2}$
:::

::: exercise exr:fcomp-commute {level=2}
(a) Find all linear functions $g(x) = cx + d$ that commute with $f(x) = 2x + 1$.

(b) Show that each of them has the fixed point $-1$. Explain this with @thm:fcomp-linear-iterate.
:::

::: exercise exr:fcomp-range {level=2}
Find the range.

(a) $\sqrt{x^2 + 9}$ (b) $\frac{1}{x^2 + 4}$ (c) $x^4 - 4x^2 + 1$ (d) $x^4 + 4x^2 + 1$
:::

::: exercise exr:fcomp-solve {level=2}
Solve.

(a) $(x^2 + x)^2 - 8(x^2 + x) + 12 = 0$ (b) $x^4 - 7x^2 - 18 = 0$ (c) $x - 5\sqrt x + 6 = 0$
:::

::: exercise exr:fcomp-parity {level=2}
(a) Let $f$ be odd and $g$ even, both with the domain $\mathbb{R}$. Prove that $g \circ f$ is even.

(b) Check (a) with $f(x) = x^3$ and $g(x) = |x| - 1$.

(c) Let $f(x) = x^3$ and $g(x) = x + 1$. Is $g \circ f$ even, odd or neither?
:::

::: exercise exr:fcomp-linear-iterate {level=2}
Let $f(x) = \frac x3 + 4$.

(a) Find the fixed point of $f$.

(b) Find a formula for $f^n(0)$.

(c) Find the smallest $n$ with $|f^n(0) - 6| < 0.01$.
:::

::: exercise exr:fcomp-tank {level=2}
A garden pond contains 300 litres of water. Each week 10% of the water evaporates, and then 50 litres of rain water flow in.

(a) Write the machine $f$ that takes the amount at the start of a week to the amount at the start of the next week. Find its fixed point.

(b) Find a formula for the amount after $n$ weeks, and compute it for $n = 4$.

(c) After how many weeks does the pond first contain more than 450 litres?
:::

::: exercise exr:fcomp-inner {level=3}
Let $g(x) = 2x + 3$.

(a) Find $f$ with $g(f(x)) = 4x^2 + 1$ for every $x$.

(b) Find $f$ with $f(g(x)) = 4x^2 + 12x + 10$ for every $x$.

(c) Is there a function $f$ with the domain $[0, \infty)$ such that $f(x^2) = x$ for every real $x$?
:::

::: exercise exr:fcomp-involution {level=3}
(a) Let $f(x) = \frac{x + 1}{x - 1}$ for $x \ne 1$. Show that $f(f(x)) = x$ for every $x \ne 1$.

(b) Find all linear functions $f(x) = ax + b$ with $f \circ f = \mathrm{id}$.
:::

::: exercise exr:fcomp-cycle {level=3}
Let $f(x) = x^2 - 2$.

(a) Find the fixed points of $f$.

(b) Show that $f(f(x)) - x = (x^2 - x - 2)(x^2 + x - 1)$.

(c) Find the two numbers $x$ with $f(f(x)) = x$ and $f(x) \ne x$. Show that $f$ takes each of them to the other.
:::

::: exercise exr:fcomp-heron {level=3}
Let $f(x) = \frac12\left(x + \frac2x\right)$ for $x > 0$.

(a) Show that $f(x) - \sqrt 2 = \frac{(x - \sqrt 2)^2}{2x}$.

(b) Show that $f(x) \ge \sqrt 2$ for every $x > 0$.

(c) Let $x_1 = 1.5$ and $x_{n + 1} = f(x_n)$. Show that $0 \le x_3 - \sqrt 2 < 0.00001$.
:::

::: exercise exr:fcomp-nested-abs {level=3}
(a) Draw the graphs of $y = |x| - 1$, $y = \big||x| - 1\big|$, $y = \big||x| - 1\big| - 1$ and $y = \Big|\big||x| - 1\big| - 1\Big|$, one after the other.

(b) Solve $\Big|\big||x| - 1\big| - 1\Big| = \frac12$.
:::

::: exercise exr:fcomp-dedekind {level=4 source=miller2026fn}
In 1888 Richard Dedekind described a function as a map of a set into a set, and he introduced the composition of maps and injective maps. A map is injective when different inputs give different outputs. Let $S$ be a finite set with $N$ elements, and let $f$ be a function from $S$ to $S$.

(a) Let $x$ be in $S$. Show that the list $x, f(x), f^2(x), \dots, f^N(x)$ contains a repetition: $f^i(x) = f^j(x)$ for some $0 \le i < j \le N$.

(b) Let $f$ be injective. Show that $f^k(x) = x$ for some $k \ge 1$.

(c) Let $f$ be injective. Show that there is an $m \ge 1$ with $f^m = \mathrm{id}$ on $S$.

(d) Give an example of a function from $\{1, 2, 3\}$ to itself for which no iterate $f^k$ with $k \ge 1$ is the identity.
:::

## Talk about it

1. Find rows of machines in daily life: a recipe, a route with two buses, or the keys of a calculator. Does the order of the steps matter in your examples?
2. Why does the domain of $g \circ f$ depend on both $f$ and $g$, while the domain of $f$ does not depend on $g$?
3. The same function can be split into machines in several ways. How do you choose a split that helps?
4. In the tank example the amount of water approaches 20 litres. Where else do you see a quantity that settles at a fixed value? What decides how fast it settles?
