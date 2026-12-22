---
title: Claw-free graphs
---

Petersen's theorem asks for regularity. Sumner found a condition of another kind: a forbidden induced subgraph.

## The claw

The *claw* is the star $K_{1,3}$: a center $s$ with three neighbours $a$, $b$ and $c$, and no other edges. It has four vertices and no perfect matching, and it is the smallest connected graph with this property.

::: definition def:fctr-claw-free (Claw-free graph)
A graph $G$ is a **claw-free graph** when no induced subgraph of $G$ is a claw. Equivalently, no vertex of $G$ has three neighbours that are pairwise not adjacent.
:::

::: lean def:fctr-claw-free
:::

@fig:fctr-claw shows a claw and a claw-free graph. An induced subgraph of a claw-free graph is claw-free, since an induced claw of the subgraph is also an induced claw of $G$.

::: figure fig:fctr-claw {fig=d3-fctr-claw width=0.6}
Left: the claw $K_{1,3}$. Right: the 8-cycle with the chords $02$, $24$, $46$ and $60$. The neighbours of each vertex split into at most two adjacent pairs, so the graph is claw-free. The thick edges form a perfect matching.
:::

## Sumner's theorem

::: theorem thm:fctr-sumner (Sumner, Las Vergnas) {lean="none: Mathlib has no claw-free graphs; the proof is long"}
Every connected claw-free graph with an even number of vertices has a perfect matching.
:::

::: proof
Suppose that $G$ has no perfect matching. By Tutte's theorem (@thm:gmat-tutte) some set $S$ has $\operatorname{odd}(G - S) > \lvert S \rvert$. Take such an $S$ of the smallest size. Since $G$ is connected with an even number of vertices, $\operatorname{odd}(G - \emptyset) = 0$, so $S \ne \emptyset$. Since $n$ is even, $\operatorname{odd}(G - S) \equiv \lvert S \rvert \pmod 2$ by @prop:gmat-deficiency-parity, so $\operatorname{odd}(G - S) \ge \lvert S \rvert + 2$.

Take $s \in S$ and let $S' = S - s$. Let $s$ have neighbours in $a$ odd components of $G - S$. In $G - S'$ the vertex $s$ joins these components, and the even components it meets, into one component. The other components of $G - S$ do not change. So $G - S'$ has at least $\operatorname{odd}(G - S) - a$ odd components, and at least one more when $a$ is even, since then the new component has an odd number of vertices. By the choice of $S$, $\operatorname{odd}(G - S') \le \lvert S' \rvert = \lvert S \rvert - 1$. So
$$ \lvert S \rvert + 2 - a \le \operatorname{odd}(G - S') \le \lvert S \rvert - 1 , $$
and $a \ge 3$. So $s$ has neighbours $x$, $y$ and $z$ in three different components of $G - S$. They are pairwise not adjacent, so $s, x, y, z$ induce a claw, a contradiction.
:::

The proof shows more: every vertex of a smallest violating set $S$ is the center of a claw. In D1's @fig:tutte-odd the center $s$ meets three odd components, and it is the center of a claw.

Both conditions are needed. Two disjoint triangles form a claw-free graph with six vertices and no perfect matching. The claw itself is connected with four vertices.

## Line graphs

The *line graph* of a graph $H$ has the edges of $H$ as its vertices. Two of them are adjacent in the line graph when they share an end in $H$. Line graphs are claw-free. Let the edge $e = uv$ of $H$ have three neighbours in the line graph. Each of them contains $u$ or $v$, so two of them contain the same end, and these two are adjacent.

So Sumner's theorem applies to line graphs. A perfect matching of the line graph pairs the edges of $H$ into pairs with a common end, that is, into paths of length 2. @exr:fctr-paths-two uses this to split the edges of a connected graph with an even number of edges into paths of length 2.

::: check chk:fctr-claw-free
1. Is $K_{2,3}$ claw-free? Is the octahedron of @fig:fctr-euler-split claw-free?
2. In the proof of @thm:fctr-sumner, why is the new component odd when $a$ is even?
3. Show that the Petersen graph is not claw-free, although it has a perfect matching.
:::
