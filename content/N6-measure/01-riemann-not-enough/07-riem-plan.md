---
title: The plan of the volume
---

This section lays out the repair, chapter by chapter, and the theorem the volume is heading for.

## Measure some sets, not all

@sec:riem-vitali left one way open: keep length, translation invariance and countable additivity, and give up measuring every set. The sets that are measured must still allow every operation that limits use. By @eq:riem-union-of-slices the slices of an increasing limit are countable unions; slices of a decreasing limit are countable intersections; and $\{f \le t\}$ is the complement of $\{f > t\}$. So the measured sets form a collection that contains the intervals and is closed under complements and countable unions, and so under countable intersections. Chapter 2 calls such a collection a $\sigma$-algebra, the $\sigma$ for "countable sums", and calls a countably additive function on it a measure. The smallest $\sigma$-algebra that contains the intervals is the collection of Borel sets, and it already contains every set this chapter has met except the Vitali set and the pieces of @sec:riem-paradoxes: $\mathbb{Q}$, the open sets $\{f > t\}$ of @prop:riem-level-sets-open, the fat Cantor set, the set $U$ of @sec:riem-length.

## The road

The chapters take the steps in this order.

| Step | What it repairs | Chapter |
| --- | --- | --- |
| $\sigma$-algebras and measures | sizes of the sets that limits produce | 2 |
| Lebesgue measure | length on the Borel sets, with L1 to L3 | 3 |
| measurable functions | functions with measured slices | 4 |
| the Lebesgue integral | Lebesgue sums made exact | 5 |
| convergence theorems | @thm:riem-limit-not-integrable | 6 |
| Fubini-Tonelli | areas from slices, @eq:riem-layer-cake | 7 |
| $L^p$ spaces | @thm:riem-not-complete | 8 |
| Radon-Nikodym | densities of measures | 9 |
| differentiation | Volterra's function, @rem:riem-volterra | 10 |
| change of variables | integrals under smooth maps | 11 |
| Riesz representation | measures as functionals | 12 |
| Hausdorff measure | sizes of fractal sets | 13 |

Chapter 3 defines the outer measure of any set by covers with intervals, as in @prop:riem-rationals-null, and finds the sets on which it is countably additive. The Vitali set is not among them.

## The milestone

The volume ends its main line in Chapter 10 with a theorem about averages. @fig:riem-milestone shows the simplest case. Let $f = \mathbf{1}_{[0, 1]}$ and, for $h > 0$, let
$$ A_h f(x) = \frac{1}{2h} \int_{x - h}^{x + h} f = \frac{|[x - h, x + h] \cap [0, 1]|}{2h} , $$
the average of $f$ over the window of half width $h$ around $x$. At $x = \frac12$ the window lies inside $[0, 1]$ once $h \le \frac12$, so $A_h f(\frac12) = 1$. At $x = -\frac14$ the window misses $[0, 1]$ once $h < \frac14$, so $A_h f(-\frac14) = 0$. At $x = 0$ half of every window with $h \le 1$ lies in $[0, 1]$, so $A_h f(0) = \frac12$.

::: figure fig:riem-milestone {fig=n6-riem-milestone width=0.95}
Left: $f = \mathbf{1}_{[0, 1]}$, and below the axis the windows of half width $h = 0.2$ around $x = -\frac14$, $0$ and $\frac12$. Right: the averages $A_h f(x)$ against $h$ for the same three points. As $h \to 0$ they tend to $0 = f(-\frac14)$, to $1 = f(\frac12)$, and to $\frac12$ at the jump $x = 0$, where $f(0) = 1$.
:::

The averages recover $f(x)$ everywhere except at the two jumps $0$ and $1$, a set of measure zero. The milestone says that this is what happens for every integrable function.

::: remark rem:riem-milestone (Lebesgue's differentiation theorem)
For every Lebesgue integrable function $f$ on $\mathbb{R}$,
$$ \lim_{h \to 0} \frac{1}{2h} \int_{x - h}^{x + h} f = f(x) \qquad \text{for almost every } x . $$
Chapter 10 proves this with the maximal function of Hardy and Littlewood. It gives the fundamental theorem of calculus for the Lebesgue integral: if $F(x) = \int_a^x f$, then $F' = f$ almost everywhere. And for a function $F$ with a bounded derivative, such as Volterra's function of @rem:riem-volterra, it gives $\int_a^b F' = F(b) - F(a)$, with the integral of Lebesgue in place of the one of Riemann that does not exist.
:::

For a continuous $f$ the theorem holds at every point and is the fundamental theorem of N1. For the Dirichlet function the averages are $0$ for every $x$ and $h$, and they tend to $D(x)$ at every irrational $x$.

::: check chk:riem-plan
1. Compute $A_h f(1)$ for $f = \mathbf{1}_{[0, 1]}$ and $0 < h \le 1$.
2. Which chapter answers each of the three failures of @sec:riem-limits?
3. Is the set $\{D > t\}$ a Borel set for every $t$? What is it?
:::
