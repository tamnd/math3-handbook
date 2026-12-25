---
title: Close to 25 edges
---

Let $G$ be a graph on 10 vertices with no triangle. By @thm:tur-mantel it has at most 25 edges, and with 25 edges it is $K_{5,5}$. Suppose that somebody counts the edges and gets 24, or 21, or 18. How far from $K_{5,5}$ can $G$ be?

First we need examples. If we delete $k$ edges of $K_{5,5}$, we get a bipartite graph with $25 - k$ edges. The graph $K_{4,6}$ has 24 edges and is bipartite too, but it is not a subgraph of $K_{5,5}$. The second graph in @fig:tstb-opening has 20 edges and is not bipartite.

## The blow-up of the pentagon

Let $a \ge 1$. Take a 5-cycle and replace each vertex by an independent set of $a$ vertices. Join each vertex of one set to all vertices of the next set around the cycle. This is the blow-up of the pentagon with parts of size $a$. By @prop:tur-blowup it has $n = 5a$ vertices and no triangle, and all its degrees are $2a$. So it has $5a^2 = n^2/5$ edges.

::: example ex:tstb-pentagon (How many deletions?)
Let $a = 2$, so $G$ has 10 vertices and 20 edges. The four edges between two consecutive sets are drawn thick in @fig:tstb-opening. Without them the graph has no odd cycle, so 4 deletions are enough. Can 3 be enough?

Let $V_1, \dots, V_5$ be the sets, and write the vertices of $V_i$ as $(i, 0)$ and $(i, 1)$. For $x, y \in \{0, 1\}$ let $C_{x,y}$ be the 5-cycle through
$$ (1, x), \quad (2, y), \quad (3, x), \quad (4, y), \quad (5, x + y) , $$
where $x + y$ is taken modulo 2. An edge between two consecutive sets determines the second coordinates of its two ends. Each such pair of coordinates, as $(x, y)$, $(y, x)$, $(y, x + y)$ or $(x + y, x)$, determines $x$ and $y$. So the four cycles $C_{x,y}$ have no common edge, and $4 \cdot 5 = 20$ shows that they use every edge of $G$. A bipartite graph has no 5-cycle, so we must delete at least one edge of each $C_{x,y}$. At least 4 deletions are necessary.
:::

The same argument with $x, y$ modulo $a$ shows that the blow-up with parts of size $a$ needs exactly $a^2 = n^2/25$ deletions.

## A graph with 21 edges

Take $K_{4,5}$ with an edge $xy$. Delete this edge, add a new vertex $w$, and join $w$ to $x$ and to $y$. The new graph has 10 vertices and $20 - 1 + 2 = 21$ edges. It has no triangle, because the two neighbors of $w$ are not adjacent. It is not bipartite: together with an edge $x'y'$ of $K_{4,5}$ with $x' \neq x$ and $y' \neq y$ we get the 5-cycle $w\,x\,y'\,x'\,y$. One deletion makes it bipartite, for instance the edge $wx$.

@prop:tstb-nonbipartite will show that 21 is the largest number of edges here. A graph on 10 vertices with no triangle and with 22 or more edges is bipartite.

::: example ex:tstb-24 (24, 21 and 18 edges)
With 24 edges, $G$ is bipartite. If its sides have $k$ and $10 - k$ vertices, then $k(10 - k) \ge 24$ gives $4 \le k \le 6$. So $G$ is $K_{5,5}$ without one edge, or it is $K_{4,6}$.

With 21 edges, $G$ can be bipartite, or it can need deletions. @thm:tstb-furedi will give the bound $25 - 21 = 4$ for their number. The bound of @thm:tstb-efps is $21 - \frac{4 \cdot 21^2}{100} = 3.36$, so 3 deletions are always enough. A computer search over all graphs with 21 edges finds that 1 is enough.

With 18 edges the first bound is 7 and the second is $18 - 12.96 = 5.04$. The search finds a graph that needs 3 deletions and no graph that needs more.
:::

## The map of all cases

@fig:tstb-landscape has a point for each number of edges. It shows the largest number of deletions that a graph with 10 vertices, $m$ edges and no triangle can need, together with the two bounds of this chapter. The first bound is a line that falls to 0 at the number of Turán. It says that few deletions are needed *near the maximum*. The second one is also useful far from the maximum.

::: figure fig:tstb-landscape {fig=d7-tstb-landscape width=0.95}
Graphs with 10 vertices, $m$ edges and no triangle. The dots show the largest number $D$ of deletions that such a graph needs to become bipartite, found by a search over all 12172 graphs without a triangle up to isomorphism. The line is the bound $25 - m$ of @thm:tstb-furedi, and the curve is the bound $\min(m/2,\, m - m^2/25)$ of @thm:tstb-efps. Three graphs are marked: (A) the blow-up of the pentagon with $m = 20$ and $D = 4$, (B) the graph with $m = 21$ and $D = 1$ that is built above, and (C) $K_{5,5}$ with $m = 25$ and $D = 0$.
:::

One more fact should be clear before the proofs start. Mantel's theorem does not control graphs with few edges at all: a graph with no triangle and with $m$ much smaller than $n^2$ can have a large chromatic number (@cor:vcol-triangle-free). So a theorem that makes such a graph bipartite, or nearly bipartite, needs a dense graph: either the number of edges or the smallest degree must be large.

::: check chk:tstb-opening
1. Which graphs on 6 vertices with no triangle have 9 edges, and which have 8?
2. How many deletions make the blow-up of the pentagon with parts of size 3 bipartite? How many edges does this graph have, and what is $\lfloor n^2/4 \rfloor$?
3. Build a graph on 7 vertices with no triangle and 10 edges that is not bipartite.
:::
