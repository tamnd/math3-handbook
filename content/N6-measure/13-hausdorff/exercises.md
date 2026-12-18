---
title: Exercises
---

::: exercise exr:haus-middle-half {level=1}
The middle-half Cantor set is the attractor of $x/4$ and $x/4 + \frac34$. Find its similarity dimension and its Hausdorff dimension.
:::

::: exercise exr:haus-finite {level=1}
Let $E$ be a set of $k$ points in a metric space. Find $\mathcal{H}^0(E)$, $\mathcal{H}^s(E)$ for $s > 0$, and $\dim_H E$.
:::

::: exercise exr:haus-delta-not-metric {level=1}
Show that $\mathcal{H}^0_1$ is not a metric outer measure on $\mathbb{R}$. Use $A = \{0\}$ and $B = \{\frac12\}$.
:::

::: exercise exr:haus-heuristic {level=2}
Let $F$ be the attractor of similarities $f_1, \dots, f_q$ of $\mathbb{R}^n$ with ratios $r_i \in (0, 1)$. Suppose that the sets $f_i(F)$ are disjoint and that $0 < \mathcal{H}^t(F) < \infty$ for some $t$. Show that $t$ is the similarity dimension.
:::

::: exercise exr:haus-even-digits {level=2}
Let $E$ be the set of numbers $\sum_{k \ge 1} d_k 10^{-k}$ with every $d_k \in \{0, 2, 4, 6, 8\}$. Show that $E$ is self-similar, and find $\dim_H E$.
:::

::: exercise exr:haus-carpet {level=2}
Cut the unit square into $9$ squares of side $\frac13$ and remove the open middle one. Repeat this in each remaining square. What is left is the Sierpiński carpet. Show that its Hausdorff dimension is $\log 8/\log 3$.
:::

::: exercise exr:haus-one-over-n {level=2}
Let $E = \{1/n : n \ge 1\}$. Show that $\dim_H E = 0$ and that $\lfloor \delta^{-1/2} \rfloor \le N_\delta(E) \le 2 \delta^{-1/2} + 1$ for $0 < \delta < 1$, so $\dim_B E = \frac12$.
:::

::: exercise exr:haus-cantor-box {level=2}
Show that $2^k \le N_{3^{-k}}(C) \le 2^{k+1}$ for the Cantor set $C$, and deduce $\dim_B C = \log 2/\log 3$.
:::

::: exercise exr:haus-unequal {level=2}
Let $F$ be the attractor of $x/2$ and $x/4 + \frac34$ on $\mathbb{R}$. Show that $\dim_H F = \log\frac{1 + \sqrt5}{2} / \log 2$.
:::

::: exercise exr:haus-graph {level=2}
Let $f : [0, 1] \to \mathbb{R}$ be Lipschitz with constant $L$, and let $G = \{ (x, f(x)) : 0 \le x \le 1 \}$. Show that $1 \le \mathcal{H}^1(G) \le \sqrt{1 + L^2}$, so $\dim_H G = 1$.
:::

::: exercise exr:haus-metric-converse {level=3}
Let $\mu^*$ be an outer measure on a metric space $X$ for which every closed set is measurable. Show that $\mu^*$ is a metric outer measure.
:::

::: exercise exr:haus-content {level=3}
Let $\mathcal{H}^s_\infty(E)$ be the infimum of $\sum_j (\operatorname{diam} U_j)^s$ over all countable covers of $E$, with no bound on the diameters. Show that $\mathcal{H}^s(E) = 0$ if and only if $\mathcal{H}^s_\infty(E) = 0$.
:::

::: exercise exr:haus-hausdorff {level=4 source=hausdorff1918}
Hausdorff's paper [@hausdorff1918] showed that the Cantor set has a positive and finite measure of order $s = \log 2/\log 3$. Prove that $\mathcal{H}^s(C) = 1$ as follows.

1. Show that $c(y) - c(x) \le (y - x)^s$ for endpoints $x \le y$ of the intervals of $C_k$, by induction on $k$. For $x \le \frac13$ and $y \ge \frac23$, put $a = \frac13 - x$ and $b = y - \frac23$, and use that $t^s$ is concave and $2^{1/s} = 3$.
2. Extend this to all $0 \le x \le y \le 1$, and finish with @thm:haus-mass-distribution.
:::

::: exercise exr:haus-hutchinson {level=4 source=hutchinson1981}
Hutchinson's paper [@hutchinson1981] proved part (2) of @thm:haus-self-similar under the open set condition. Show that the condition is needed: for $x/2$, $x/2 + \frac14$ and $x/2 + \frac12$ on $\mathbb{R}$, find the similarity dimension $s$, the attractor and its dimension. Then show directly that the open set condition fails.
:::

::: exercise exr:haus-compute {level=2 compute=true}
With @alg:haus-box-count, play the chaos game for $x/2$ and $x/4 + \frac34$ with $10^6$ points, and fit the slope for $\delta = 2^{-k}$, $k = 4, \dots, 14$. Compare it with @exr:haus-unequal. What numbers are the counts $N_\delta$?
:::

::: exercise exr:haus-lean {level=2 lean=true}
In Lean with Mathlib, prove that the set of rational numbers in $\mathbb{R}$ has Hausdorff dimension $0$: `dimH (Set.range ((↑) : ℚ → ℝ)) = 0`. Use `Set.Countable.dimH_zero`.
:::
