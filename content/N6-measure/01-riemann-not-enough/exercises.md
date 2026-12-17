---
title: Exercises
---

::: exercise exr:riem-step-sums {level=1}
Let $\varphi$ on $[0, 5]$ take the values $3$, $1$, $4$, $1$, $2$ on the pieces $[0, 1)$, $[1, 2)$, $[2, 3)$, $[3, 4)$, $[4, 5]$.

1. Compute $\int_0^5 \varphi$ as a Riemann sum and as a Lebesgue sum with the levels $0, 1, 2, 3, 4, 5$.
2. Compute the lower and the upper Lebesgue sum for the levels $0, 2.5, 5$, and check @prop:riem-slicing-step.
:::

::: exercise exr:riem-square-slices {level=1}
Let $f(x) = x^2$ on $[-1, 2]$. Find the set $\{f > t\}$ and its length for $t = -1$, $0$, $\frac14$, $1$ and $4$.
:::

::: exercise exr:riem-dirichlet-double-limit {level=1}
Let $g_{m,n}(x) = (\cos(m! \, \pi x))^{2n}$.

1. For fixed $m$, find $\lim_{n \to \infty} g_{m,n}(x)$.
2. Show that $\lim_{m \to \infty} \lim_{n \to \infty} g_{m,n}(x) = D(x)$ for every $x \in [0, 1]$, where $D$ is the Dirichlet function. So $D$ is a limit of limits of continuous functions.
:::

::: exercise exr:riem-monotone-limits {level=2}
Let $S$ be the fat Cantor set of N3 (@prop:leb-fat-cantor), and $\psi_k(x) = \max(0, 1 - k \operatorname{dist}(x, S))$ on $[0, 1]$. Show that $\psi_k$ is continuous, that $\psi_k$ decreases to $\mathbf{1}_S$, and that $\mathbf{1}_S$ is not Riemann integrable. So the Riemann integrable functions are not closed under decreasing limits, even of continuous functions.
:::

::: exercise exr:riem-countable-null {level=2}
Let $x_1, x_2, \dots$ be any sequence of reals and $\varepsilon > 0$. Show that the intervals of length $\varepsilon 2^{-n-1}$ centred at $x_n$ have total length $\varepsilon / 2$, and conclude that a countable set has measure zero. For $\varepsilon = \frac1{10}$, list the first five intervals for the order $0, 1, \frac12, \frac13, \frac23$ of @alg:riem-rationals.
:::

::: exercise exr:riem-thomae-slices {level=2}
Let $T$ be Thomae's function on $[0, 1]$: $T(p/q) = 1/q$ in lowest terms and $T(x) = 0$ for irrational $x$. Show that $\{T \ge t\}$ is finite for $t > 0$. Compute the lower and the upper Lebesgue sum for the levels $k/m$, $k = 0, \dots, m + 1$, and show that they tend to $\int_0^1 T = 0$.
:::

::: exercise exr:riem-finite-unions {level=2}
Let $\mathcal{E}$ be the collection of finite unions of bounded intervals. For $E \in \mathcal{E}$ written as a disjoint union of intervals $I_1, \dots, I_n$, let $|E| = \sum_j |I_j|$.

1. Show that $|E|$ does not depend on the choice of the intervals. (Hint: $|E| = \int \mathbf{1}_E$.)
2. Show that $|\cdot|$ is finitely additive and translation invariant on $\mathcal{E}$.
3. Show that $\mathcal{E}$ is not closed under countable unions.
:::

::: exercise exr:riem-compute {level=2 compute=true}
Use the package `examples/N6/slices` of @alg:riem-lebesgue-sum, or your own program. For $f(x) = x^2$ on $[0, 1]$ and the levels $k/m$, $k = 0, \dots, m + 1$:

1. Compute the lower and the upper Lebesgue sum for $m = 10$, $100$, $1000$, and the left and the midpoint Riemann sums with $m$ pieces.
2. Show that the exact lower Lebesgue sum is $\frac1m \sum_{j=1}^{m-1} \left(1 - \sqrt{j/m}\right)$, and compare its error with that of the left Riemann sum.
:::

::: exercise exr:riem-lean {level=2 lean=true}
In Lean with Mathlib, `volume` is Lebesgue measure on `ℝ`. Prove:

1. a countable set has measure zero;
2. `volume ((fun x => x + a) ⁻¹' s) = volume s` for every set `s` and real `a`;
3. the integral over `Icc 0 1` of the indicator of the rationals is `0`.
:::

::: exercise exr:riem-vitali-weaker {level=3}
Prove @thm:riem-vitali with L1 replaced by the weaker demand $0 < m([0, 1)) < \infty$. Then show that L2 and L3 alone, with $m([0,1)) = 1$, already force $m(I) = |I|$ for intervals with rational ends.
:::

::: exercise exr:riem-not-complete-direct {level=3}
Let $S_k$ be the stages of the fat Cantor set $S$ and $\varphi_k = \mathbf{1}_{S_k}$.

1. Show that $(\varphi_k)$ is a Cauchy sequence for $d_1$.
2. Let $g$ be Riemann integrable with $d_1(\varphi_k, g) \to 0$. Show that $g(x) = 0$ at each point $x$ where $g$ is continuous. (At $x \in S$ use an interval removed from $S$ near $x$.)
3. Conclude with @thm:leb-criterion and @prop:leb-ae-zero-integral that no such $g$ exists. This is @prop:leb-l1-not-complete, from which the text derived @thm:riem-not-complete.
:::

::: exercise exr:riem-vitali-inner {level=3}
Let $\mathcal{A}$ be a collection of subsets of $\mathbb{R}$ that contains the intervals and is closed under translations, differences and countable disjoint unions, and let $m$ on $\mathcal{A}$ satisfy L1 to L3. Let $V$ be a Vitali set. Show that $m(A) = 0$ for every $A \in \mathcal{A}$ with $A \subseteq V$, and that $V \notin \mathcal{A}$. In the language of Chapter 3, the first fact says that $V$ has inner measure $0$.
:::

::: exercise exr:riem-lebesgue-sums-converge {level=3}
Let $f$ be continuous on $[a, b]$, and let levels $y_0 < \dots < y_m$ with $y_0 \le f < y_m$ be such that each $E_k$ is a finite union of intervals. Show that the lower and the upper Lebesgue sum lie below and above $\int_a^b f$, and differ by at most $\max_k (y_k - y_{k-1}) (b - a)$. Give a continuous $f$ on $[0, 1]$ for which $\{f = 0\}$ is not a finite union of intervals.
:::

::: exercise exr:riem-vitali-note {level=4 source=vitali1905}
Vitali's note of 1905 proves the theorem for the points of a segment, with the translations taken around the segment as around a circle. Reconstruct his argument in the notation of @fig:riem-vitali-circle, and say which rule of @sec:riem-length he uses in place of L1.
:::

::: exercise exr:riem-lebesgue-problem {level=4 source=lebesgue1902}
Lebesgue posed the problem of measure as: give each bounded set $E \subseteq \mathbb{R}$ a number $m(E) \ge 0$ so that congruent sets have equal measures, a countable disjoint union has the sum of the measures, and $m([0, 1]) = 1$. Show that these conditions imply L1 for bounded intervals, first for $[0, 1/n)$, then for intervals with rational ends, then for all intervals. Then say where Lebesgue restricts the sets to avoid @thm:riem-vitali.
:::
