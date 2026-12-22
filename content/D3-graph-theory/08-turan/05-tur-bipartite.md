---
title: Forbidden bipartite graphs
---

If $H$ is bipartite, the Turán graph $T_2(n)$ contains $H$ for large $n$, and the bounds of the last sections say nothing. This section shows that $\operatorname{ex}(n, H)$ is then much smaller than $n^2$. For the 4-cycle it finds the exact order, $n^{3/2}$, with a graph from a finite geometry.

## The Kővári-Sós-Turán bound

Every bipartite graph $H$ is a subgraph of some $K_{s,t}$, so it is enough to forbid $K_{s,t}$. The proof counts the stars $K_{1,s}$ of the graph in two ways, as in @fig:tur-kst.

::: figure fig:tur-kst {fig=d3-tur-kst width=0.65}
The double count for $s = 2$ and $t = 3$. (a) A vertex of degree 4 is the centre of $\binom{4}{2} = 6$ stars $K_{1,2}$. (b) A set $\{x, y\}$ is the set of leaves of one star for each common neighbour of $x$ and $y$. With no $K_{2,3}$ there are at most two.
:::

::: theorem thm:tur-kst (The Kővári-Sós-Turán bound) {lean="none: Mathlib defines the Zarankiewicz numbers but does not have the Kővári-Sós-Turán bound; the proof is long"}
Let $1 \le s \le t$. Then
$$ \operatorname{ex}(n, K_{s,t}) \le \frac{1}{2} (t - 1)^{1/s}\, n^{2 - 1/s} + \frac{(s - 1)\, n}{2} . $$
:::

::: proof
Let $G$ have $n$ vertices, $m$ edges and no $K_{s,t}$. Count the pairs $(v, S)$ where $S$ is a set of $s$ neighbours of $v$. A vertex $v$ is in $\binom{\deg v}{s}$ pairs. A set $S$ of $s$ vertices is in at most $t - 1$ pairs, since $t$ common neighbours of $S$ would give a $K_{s,t}$. So
$$ \sum_v \binom{\deg v}{s} \le (t - 1) \binom{n}{s} \le \frac{(t - 1)\, n^s}{s!} . $$ {#eq:tur-kst-count}
Let $y_v = \max(\deg v - s + 1, 0)$. Then $\binom{\deg v}{s} \ge y_v^s / s!$, since both sides are 0 when $\deg v < s$, and each of the $s$ factors of $\deg v (\deg v - 1) \cdots (\deg v - s + 1)$ is at least $y_v$ otherwise. Let $\bar y$ be the mean of the $y_v$. If $\bar y = 0$, all degrees are less than $s$, and the bound holds. Otherwise Bernoulli's inequality $(1 + h)^s \ge 1 + sh$ for $h \ge -1$ gives $y_v^s \ge \bar y^s + s \bar y^{s-1} (y_v - \bar y)$, and the sum over $v$ gives $\sum_v y_v^s \ge n \bar y^s$. With @eq:tur-kst-count,
$$ n \bar y^s \le (t - 1)\, n^s , \qquad \text{so} \qquad \bar y \le (t - 1)^{1/s}\, n^{1 - 1/s} . $$
Each $\deg v \le y_v + s - 1$, so $2m/n \le \bar y + s - 1$, and the bound follows.
:::

So $\operatorname{ex}(n, K_{s,t}) = O(n^{2 - 1/s})$ for fixed $s$ and $t$, and $\operatorname{ex}(n, H) = o(n^2)$ for every bipartite $H$. For $s = t = 2$ the bound reads $\operatorname{ex}(n, C_4) \le \frac{1}{2} n^{3/2} + \frac{n}{2}$, since $K_{2,2} = C_4$.

## A geometry with no 4-cycle

A good lower bound needs a graph in which two vertices never have two common neighbours, but most pairs have one. Finite geometry gives such a graph. For a prime $p$, the integers modulo $p$ form a field $\mathbb{F}_p$ (@def:field). The only point to check is inverses: if $a \not\equiv 0$, the map $x \mapsto ax$ is one-to-one on the $p$ classes, since $p \mid a(x - y)$ forces $p \mid x - y$, so some $x$ has $ax \equiv 1$.

The [projective plane]{.idx} over $\mathbb{F}_p$ has as its points the lines through 0 in $\mathbb{F}_p^3$. Each point is the set of nonzero multiples $\lambda x$ of one nonzero vector $x$. There are $p^3 - 1$ nonzero vectors and each point holds $p - 1$ of them, so there are $p^2 + p + 1$ points. The vectors $(1, y, z)$, $(0, 1, z)$ and $(0, 0, 1)$ name each point once. The condition $x \cdot y = x_1 y_1 + x_2 y_2 + x_3 y_3 = 0$ does not change if $x$ or $y$ is multiplied by a nonzero scalar, so it is a relation between points.

::: definition def:tur-polarity-graph (Polarity graph)
Let $p$ be a prime. The **polarity graph** $\operatorname{ER}_p$ has the $p^2 + p + 1$ points of the projective plane over $\mathbb{F}_p$ as its vertices, and two different points $x$ and $y$ are adjacent when $x \cdot y = 0$.
:::

::: lean def:tur-polarity-graph
:::

A point $x$ with $x \cdot x = 0$ would be adjacent to itself, and we leave out these loops. Such points are called [absolute points]{.idx}. @fig:tur-polarity shows $\operatorname{ER}_3$.

::: figure fig:tur-polarity {fig=d3-tur-polarity width=0.48}
The polarity graph $\operatorname{ER}_3$, with each point named by its coordinates. It has 13 vertices and 24 edges. The four hollow vertices are the absolute points, of degree 3; the others have degree 4. No two vertices have two common neighbours.
:::

::: theorem thm:tur-polarity (The polarity graph) {lean="none: needs the projective plane over ZMod p and counts of its points; the proof is long"}
Let $p$ be a prime.

1. $\operatorname{ER}_p$ has $p + 1$ vertices of degree $p$ and $p^2$ vertices of degree $p + 1$, so it has $\frac{1}{2} p (p + 1)^2$ edges.
2. $\operatorname{ER}_p$ has no $C_4$.
:::

::: proof
We prove part 2; part 1 is @exr:tur-polarity. A 4-cycle has two opposite vertices with two common neighbours. Let $x$ and $y$ be different points. A common neighbour $z$ satisfies $x \cdot z = 0$ and $y \cdot z = 0$. The vectors $x$ and $y$ are linearly independent, so these two linear equations have a solution space of dimension $3 - 2 = 1$. This space is a single point. So $x$ and $y$ have at most one common neighbour.
:::

In `examples/D3/extremal` the function `Polarity` builds $\operatorname{ER}_p$ from the list of points:

```go file=examples/D3/extremal/extremal.go region=polarity
for i, x := range pts {
    for j := i + 1; j < len(pts); j++ {
        y := pts[j]
        if (x[0]*y[0]+x[1]*y[1]+x[2]*y[2])%p == 0 {
            mustAdd(g, i, j)
        }
    }
}
```

The test checks both parts of @thm:tur-polarity for $p = 2, 3, 5, 7, 11, 13$, with a count of common neighbours over all pairs of vertices.

::: theorem thm:tur-c4 (The order of $\operatorname{ex}(n, C_4)$) {lean="none: an asymptotic result that needs the polarity graphs and primes in short intervals"}
As $n \to \infty$, $\operatorname{ex}(n, C_4) = \left(\frac{1}{2} + o(1)\right) n^{3/2}$.
:::

::: proof
The upper bound is @thm:tur-kst with $s = t = 2$. For the lower bound, let $p$ be the largest prime with $p^2 + p + 1 \le n$. The graph $\operatorname{ER}_p$ with $n - p^2 - p - 1$ isolated vertices added has no $C_4$ and $\frac{1}{2} p (p+1)^2 > \frac{1}{2} p^3$ edges. We use without proof a fact from number theory: for every $\varepsilon > 0$ and all large $x$, there is a prime between $(1 - \varepsilon) x$ and $x$. So $p \ge (1 - o(1)) \sqrt{n}$, and the graph has at least $(\frac{1}{2} - o(1))\, n^{3/2}$ edges.
:::

Brown built graphs with no $K_{3,3}$ and about $\frac{1}{2} n^{5/3}$ edges from spheres in $\mathbb{F}_p^3$ [@brown1966], so the exponent of @thm:tur-kst is right for $s = 2$ and $s = 3$. For $K_{4,4}$ and for the cycle $C_8$ the order of the extremal number is unknown.

::: check chk:tur-bipartite
1. What does @thm:tur-kst give for $s = 1$? Check it against the graphs with no $K_{1,t}$.
2. List the points of the projective plane over $\mathbb{F}_2$ and draw $\operatorname{ER}_2$.
3. Explain why the vectors of two different points are linearly independent.
:::
