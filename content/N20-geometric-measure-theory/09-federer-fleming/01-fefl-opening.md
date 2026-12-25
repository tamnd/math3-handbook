---
title: Thin sheets
---

A wire frame bounds many surfaces. Which one has the least area? The direct method takes surfaces $T_j$ whose areas tend to the infimum, and it looks for a limit. Chapter 8 gives a limit: a bound for the masses is enough for a subsequence that converges weakly. But is the limit still a surface?

::: example ex:fefl-segments (Segments that dissolve)
For $k \ge 1$ take $k$ parallel segments in the unit square, and give each the multiplicity $\frac1k$:
$$ T_k = \frac1k \sum_{j=1}^k [\![(0, \tfrac jk), (1, \tfrac jk)]\!] , \qquad T_k(\omega) = \int_0^1 \Big( \frac1k \sum_{j=1}^k \omega_1(x, \tfrac jk) \Big) dx $$ {#eq:fefl-segments}
for $\omega = \omega_1 \, dx + \omega_2 \, dy$. The sum in the integral is a Riemann sum. So $T_k(\omega) \to \int_{[0, 1]^2} \omega_1 \, dx \, dy$, and the limit is the flow $T$ of @ex:curr-spread. All masses are bounded: $\mathbf{M}(T_k) = 1$ and $\mathbf{M}(\partial T_k) = 2$ for every $k$, and $\mathbf{M}(T) = 1$ and $\mathbf{M}(\partial T) = 2$. Nothing is lost, and still the limit is no curve. Its mass is spread over the square, and no $1$-rectifiable set carries it.

*Slices.* Cut $T_k$ along the vertical line over $x \in (0, 1)$, with the function $f(x, y) = x$. The slice is $\frac1k \sum_j [\![(x, \frac jk)]\!]$, a sum of $k$ points with the multiplicity $\frac1k$. In the limit the points fill the line, and the slice of $T$ is Lebesgue measure on $\{x\} \times [0, 1]$.
:::

Now demand whole multiplicities. If each segment has the multiplicity $1$, the masses are $k$, and there is no bound. This is the reason that whole numbers help. A sum of points with whole multiplicities and with mass at most $C$ has at most $C$ points. Such sums cannot dissolve: when they converge, the limit is again a sum of at most $C$ points (@lem:fefl-point-sums). The slices of an integral current are sums of this kind. So a bound for the mass controls almost every slice, and the slices control the current.

This is the plan of the chapter:

- @sec:fefl-deformation pushes a current onto the faces of a grid. In dimension $m$ the grid has only finitely many faces in a ball, so whole multiplicities leave finitely many choices. @sec:fefl-isoperimetric fills cycles and proves that weak convergence is flat convergence.
- @sec:fefl-slices-bv and @sec:fefl-rectifiable-slices cut a normal current by all coordinate projections. If the slices are finite sums of points with whole multiplicities, then the current is rectifiable.
- @sec:fefl-compactness puts the parts together: a bounded sequence of integral currents has a subsequence whose limit is an integral current.
- @sec:fefl-plateau finds the surface of least mass, @sec:fefl-calibrations proves for given surfaces that no other has less, and @sec:fefl-computing computes on a grid.

In this chapter every current is a current on $\mathbb{R}^n$ with compact support, unless we say something else. *Normal* means normal in the sense of @def:curr-normal. *Rectifiable* and *integral* currents have whole multiplicities, as in @def:curr-rectifiable and @def:curr-integral. The letter $c$ stands for a constant that depends only on $n$ and $m$, and it may change from line to line.

::: check chk:fefl-opening
1. Let $T_k'$ be the current with the $k$ segments of @ex:fefl-segments and the multiplicity $\frac1{\sqrt k}$. What are $\mathbf{M}(T_k')$ and the limit of $\frac{1}{\sqrt k} T_k'$?
2. Take the slices of $T_k$ by $f(x, y) = y$. What do you get for a height $r$ that is not a multiple of $\frac1k$?
3. A sum of points with whole multiplicities has the mass $5$. How many different points can it have?
:::
