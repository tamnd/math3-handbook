---
title: Counting copies of a graph
---

A graph has $m$ edges. How many triangles can it have? The complete graph $K_5$ has 10 edges and 10 triangles. $K_{10}$ has 45 edges and 120 triangles.

A triangle is determined by its three vertices, and the three pairs of vertices are edges. So the triangles are points with three coordinates, and the shadows are sets of edges, as in @fig:shea-triangle.

::: figure fig:shea-triangle {fig=p5-shea-triangle width=0.85}
A triangle with an order of its vertices is one point $(x, y, z)$. Its three shadows $(x, y)$, $(x, z)$ and $(y, z)$ are the three edges, each with a direction. A graph with $m$ edges has $2m$ such pairs, so each shadow has at most $2m$ points.
:::

::: proposition prop:shea-triangles (Triangles and edges) {lean="none: not in Mathlib"}
A graph with $m$ edges has at most $\frac{\sqrt2}3 m^{3/2}$ triangles.
:::

::: proof
Let $T$ be the number of triangles, and let $T \ge 1$. Let $A$ be the set of all triples $(x, y, z)$ of vertices such that $xy$, $xz$ and $yz$ are edges. The three vertices of a triangle have 6 orders, so $|A| = 6T$. Each of the three projections of $A$ lies in the set of pairs $(x, y)$ for which $xy$ is an edge. This set has $2m$ elements, two for each edge. @cor:shea-projections gives $(6T)^2 \le (2m)^3$. So $T \le \frac{\sqrt8}6 m^{3/2} = \frac{\sqrt2}3 m^{3/2}$.
:::

For $K_5$ the bound is $14.9$ against $10$, and for $K_{10}$ it is $142.3$ against $120$. For $K_n$ the number of triangles divided by the bound is
$$ \frac{n (n - 1)(n - 2)}{(n (n - 1))^{3/2}} = \frac{n - 2}{\sqrt{n (n - 1)}} , $$
and this tends to 1. So neither the exponent $\frac32$ nor the factor $\frac{\sqrt2}3$ can be smaller.

## Three ways to count

For another graph $F$ in place of the triangle we must say what we count. Let $F$ and $G$ be graphs.

::: definition def:shea-homomorphism (Homomorphisms and copies) {lean="none: Mathlib has homomorphisms as SimpleGraph.Hom and labeled copies as SimpleGraph.Copy"}
A *homomorphism* from $F$ to $G$ is a map $\varphi : V(F) \to V(G)$ such that $\varphi(u) \varphi(v)$ is an edge of $G$ for each edge $uv$ of $F$. The number of homomorphisms is $\hom(F, G)$. A *labeled copy* of $F$ in $G$ is an injective homomorphism. A *copy* of $F$ in $G$ is a subgraph of $G$ that is isomorphic to $F$.
:::

Two vertices of $F$ may have the same image under a homomorphism if they are not adjacent. Each labeled copy has a copy as its image. Each copy is the image of exactly $\operatorname{aut}(F)$ labeled copies, where $\operatorname{aut}(F)$ is the number of isomorphisms from $F$ to itself. Hence
$$ \operatorname{aut}(F) \cdot (\text{number of copies}) = (\text{number of labeled copies}) \le \hom(F, G) . $$ {#eq:shea-copies}
For the triangle all vertices are adjacent, so the three counts differ only by the factor 6. For the cycle $C_4$ the factor is 8, and most homomorphisms into a sparse graph are not injective. The path $x, y, x, z$ is one of them.

## Covers with weights

For the triangle, each edge had the weight $\frac12$ in Shearer's inequality. For $F$ we need weights on the edges such that each vertex gets at least 1.

::: definition def:shea-cover (Fractional edge cover) {lean="none: not in Mathlib"}
Let $F$ be a graph in which each vertex lies on an edge. A **fractional edge cover** of $F$ is a function $w$ that gives each edge a number $w(e) \ge 0$ such that $\sum_{e \ni v} w(e) \ge 1$ for each vertex $v$. We write $\rho(F)$ for the least total weight $\sum_e w(e)$ of a fractional edge cover.
:::

The least total weight is attained. If a cover $w$ has a weight above 1, we can lower it to 1: the ends of this edge still have the sum at least 1, and the total falls. So we may look only at covers in $[0, 1]^{E(F)}$. They form a closed and bounded set, since each condition is a weak inequality between continuous functions. The set is not empty: the weight 1 on each edge is a cover, because each vertex lies on an edge. The total weight is continuous, so it has a least value on this set (@thm:cpt-heine-borel, @thm:mcont-extreme-value).

::: example ex:shea-covers (Some values)
Add the conditions of a cover for all vertices. Each edge counts twice, so $2 \sum_e w(e) \ge |V(F)|$ and $\rho(F) \ge \frac12 |V(F)|$. If each vertex of $F$ has the same degree $r \ge 1$, the weights $\frac1r$ give equality. So $\rho(C_k) = \frac k2$ for the cycles, and $\rho(K_k) = \frac k2$ for the complete graphs with $k \ge 2$.

A star with $r$ rays has a different value. Each outer vertex lies on one edge only, so each edge has at least the weight 1, and $\rho = r$. For the path with three edges, the two outer edges need the weight 1 and the middle edge can have the weight 0. So $\rho = 2$.
:::

::: theorem thm:shea-friedgut-kahn (Homomorphisms and edges) {lean="none: not in Mathlib"}
Let $F$ be a graph in which each vertex lies on an edge, and let $G$ be a graph with $m \ge 1$ edges. Then
$$ \hom(F, G) \le (2m)^{\rho(F)} . $$
So $G$ has at most $(2m)^{\rho(F)}/\operatorname{aut}(F)$ copies of $F$.
:::

::: proof
Let $V(F) = [n]$, and write a homomorphism $\varphi$ as the vector $(\varphi(1), \ldots, \varphi(n))$. Let $A$ be the set of these vectors, so $|A| = \hom(F, G)$. If $A$ is empty, there is nothing to prove. Let $w$ be a fractional edge cover of $F$ with the total weight $\rho(F)$.

Take the edges $e = \{i, j\}$ of $F$ as the sets $S_e$. The projection $A_{S_e}$ contains only pairs $(\varphi(i), \varphi(j))$ of adjacent vertices of $G$, so it has at most $2m$ elements. The cover condition is the condition of part 2 of @cor:shea-projections. Therefore
$$ \hom(F, G) \le \prod_{e} |A_{S_e}|^{w(e)} \le (2m)^{\sum_e w(e)} = (2m)^{\rho(F)} . $$
The last claim follows from @eq:shea-copies.
:::

::: example ex:shea-five-cycle (Cycles in the complete graph)
A homomorphism from $C_5$ to $K_5$ is a coloring of the 5-cycle with 5 colors such that neighbours have different colors. There are $4^5 - 4 = 1020$ of them, and the bound is $20^{5/2} = 1789$. The program finds 1020 by trying all $5^5$ maps. For the 4-cycle the bound is $\hom(C_4, G) \le (2m)^2$.
:::

Is the exponent $\rho(F)$ the best one for each $F$? Friedgut and Kahn proved that it is [@friedgutkahn1998]. For each $F$ there are $c > 0$ and $m_0$ such that for each $m \ge m_0$ some graph with at most $m$ edges has at least $c \, m^{\rho(F)}$ copies of $F$. A proof is in the lectures of Galvin [@galvin2014, Section 4]. For regular $F$ the complete graphs $K_n$ show it: they have $m \approx \frac{n^2}2$ edges and about $n^k = n^{2 \rho(F)}$ labeled copies, where $k = |V(F)|$. For a star with $r$ rays take one large star: it has $m^r$ homomorphisms that keep the centre.

::: check chk:shea-triangles
1. Find $\rho$ and the bound of @thm:shea-friedgut-kahn for a triangle with one more edge at one of its vertices.
2. Why does the theorem need that each vertex of $F$ lies on an edge?
3. How many homomorphisms from $C_4$ to a graph with one edge are there? Compare with the bound.
:::
