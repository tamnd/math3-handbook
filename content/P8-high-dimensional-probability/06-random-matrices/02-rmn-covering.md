---
title: Counting with balls
---

An [[epsilon-net|$\varepsilon$-net]] of a set $T$ in a metric space is a set whose open balls of radius $\varepsilon$ cover $T$. Its points may lie outside $T$ (N3, @def:cpt-epsilon-net). In this chapter we want nets inside $T$, and we count their points.

::: definition def:rmn-covering (Covering and packing numbers) {lean="none: Mathlib's Metric.coveringNumber and Metric.packingNumber use closed balls"}
Let $T$ be a nonempty subset of a metric space with the distance $d$, and let $\varepsilon > 0$.

1. The **covering number** $N(T, d, \varepsilon)$ is the least number of points of $T$ such that each point of $T$ has a distance less than $\varepsilon$ from one of them.
2. The **packing number** $P(T, d, \varepsilon)$ is the supremum of the sizes of the finite sets of points of $T$ with all distances between two of their points at least $\varepsilon$.

Each number is $\infty$ if there is no finite bound. We leave out $d$ if it is the Euclidean distance.
:::

::: proposition prop:rmn-packing (Covering and packing) {lean="none: Mathlib has it for closed balls, as Metric.coveringNumber_le_packingNumber"}
For every $\varepsilon > 0$
$$ P(T, d, 2 \varepsilon) \le N(T, d, \varepsilon) \le P(T, d, \varepsilon) . $$ {#eq:rmn-packing}
:::

For the first inequality, a ball of the net holds at most one point of a set with distances of at least $2 \varepsilon$. For the second one, a set with distances of at least $\varepsilon$ to which no point can be added is a net. @exr:rmn-packing asks for the details. In Mathlib the balls of a net are closed and the points of a packing have distances greater than $\varepsilon$ [@mathlib2026]. With both changes @eq:rmn-packing holds again.

In $\mathbb{R}^n$ volumes give bounds for both numbers. @fig:rmn-net shows the reason for the upper bound: around the points of a packing there are disjoint balls of half the radius.

::: figure fig:rmn-net {fig=p8-rmn-net width=0.85 panels=2}
A set of $12$ points of the unit disc with distances of at least $\varepsilon = 0.5$, to which no point can be added. (a) The discs of radius $\varepsilon$ around the points cover the unit disc, drawn with a thick line. (b) The discs of radius $\varepsilon/2$ are disjoint. They lie in the disc of radius $1 + \varepsilon/2$, drawn with a dashed line.
:::

::: proposition prop:rmn-volume (Nets of the ball and of the sphere) {lean="none: a tie would need a proof from MeasureTheory.Measure.addHaar_ball"}
Let $B$ be the closed unit ball of $\mathbb{R}^n$ and $\varepsilon > 0$.

1. For every nonempty $T \subseteq B$, so also for $T = B$ and $T = S^{n-1}$,
$$ N(T, \varepsilon) \le P(T, \varepsilon) \le \Big( 1 + \frac2\varepsilon \Big)^n . $$ {#eq:rmn-volume}
2. $N(B, \varepsilon) \ge \varepsilon^{-n}$.
:::

::: proof
Let $v$ be the volume of $B$, so that a ball of radius $r$ has the volume $r^n v$. Let $x_1, \ldots, x_k \in T$ have distances of at least $\varepsilon$. The open balls of radius $\varepsilon/2$ around them are disjoint and lie in the ball of radius $1 + \varepsilon/2$ around $0$. So $k (\varepsilon/2)^n v \le (1 + \varepsilon/2)^n v$, and this is part 1. If $k$ balls of radius $\varepsilon$ cover $B$, then $k \varepsilon^n v \ge v$, and this is part 2.
:::

For the ball the two bounds differ by the factor $(2 + \varepsilon)^n$. @fig:rmn-volume shows them for $n = 2$.

::: figure fig:rmn-volume {fig=p8-rmn-volume width=0.72}
The bounds of @prop:rmn-volume for the unit disc: $(1 + 2/\varepsilon)^2$ above, $\varepsilon^{-2}$ below. The dots are the sizes of sets with distances of at least $\varepsilon$ from a greedy choice. Both axes are logarithmic.
:::

So $\log N(B, \varepsilon)$ is of the order $n \log(1/\varepsilon)$ for $\varepsilon \le \frac12$. The sphere has a net with at most $9^n$ points for $\varepsilon = \frac14$, and this net is enough for the whole chapter.

The same counting works for the cube $\{-1, 1\}^n$, or $\{0, 1\}^n$, with the Hamming distance $d_H$, the number of places where two points differ. A closed ball of radius $r$ has $V(n, r) = \sum_{j \le r} \binom nj$ points.

::: example ex:rmn-cube (Ten signs)
Let $n = 10$, and ask for points with distances of at least $3$. The closed balls with the radius $2$ around the points of a largest such set cover the cube, so $P(\{-1, 1\}^{10}, d_H, 3) \ge 1{,}024/V(10, 2) = 1{,}024/56 > 18$. Those with the radius $1$ are disjoint, so the number is at most $1{,}024/V(10, 1) = 1{,}024/11 < 94$. It is between $19$ and $93$.
:::

The lower bound is due to Gilbert [@gilbert1952]. @exr:rmn-cube finds exponentially many points with distances of at least $n/4$.

::: check chk:rmn-covering
1. Find $N(T, d, \varepsilon)$ and $P(T, d, \varepsilon)$ for a set $T$ of $k$ points with all distances equal to $1$. Distinguish $\varepsilon \le 1$ and $\varepsilon > 1$.
2. How many points does @prop:rmn-volume allow for a net of $S^{99}$ with $\varepsilon = \frac14$? Write the number as a power of $10$.
3. Is $N(T, \varepsilon) \le N(B, \varepsilon)$ for every $T \subseteq B$? Try the two end points of a diameter.
:::
