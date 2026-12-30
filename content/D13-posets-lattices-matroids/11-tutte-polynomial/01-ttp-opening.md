---
title: The same rule twice
---

Take again the graph $G$ of @sec:mtd-opening: the vertices $1, 2, 3, 4$ and the five edges
$$ a = 12, \quad b = 13, \quad c = 23, \quad d = 24, \quad e = 34 . $$
It is $K_4$ without the edge $14$. We count its spanning trees and its proper colorings, and we watch how the two counts are made.

## Spanning trees

Let $\tau(H)$ be the number of spanning trees of a multigraph $H$. For an edge $f$ that is not a loop, the spanning trees of $H$ fall into two groups. The trees without $f$ are the spanning trees of $H \setminus f$. A tree with $f$ becomes a spanning tree of $H / f$ when we contract $f$, and each spanning tree of $H / f$ comes from exactly one such tree. So
$$ \tau(H) = \tau(H \setminus f) + \tau(H / f) . $$
Here $H / f$ keeps all other edges, as in @sec:mdm-minors: an edge parallel to $f$ becomes a loop. A loop lies in no spanning tree, so for a loop $f$ we have $\tau(H) = \tau(H \setminus f)$ instead.

@fig:ttp-tree applies the rule to $G$, first with $f = c$ and then with $f = a$ in both branches. The four graphs at the bottom are small enough to count by sight. The path has $1$ spanning tree and the triangle has $3$. In the third graph the edge $b$ is a bridge, and one of the two parallel edges $d, e$ goes with it, so there are $2$ trees. In the fourth graph $b$ is a loop, and again there are $2$ trees. So
$$ \tau(G) = 1 + 3 + 2 + 2 = 8 . $$

::: figure fig:ttp-tree {fig=d13-ttp-tree width=0.95}
The tree of small graphs for $G$, which is $K_4$ without the edge $14$. A step to the left deletes an edge, and a step to the right contracts it: first the edge $c$, then the edge $a$. Each leaf shows its number of spanning trees and its chromatic polynomial $P$.
:::

## Colorings

Let $P(H, t)$ be the number of proper colorings of $H$ with $t$ colors. The same tree computes it. By @thm:vcol-deletion-contraction, in the form for multigraphs of @sec:glt-characteristic, $P(H, t) = P(H \setminus f, t) - P(H / f, t)$ for each edge $f$ that is not a loop. The leaves of @fig:ttp-tree have
$$ P = t(t-1)^3, \quad t(t-1)(t-2), \quad t(t-1)^2, \quad 0 , $$
the last since a loop allows no proper coloring. The tree gives
$$ P(G, t) = \bigl( t(t-1)^3 - t(t-1)(t-2) \bigr) - \bigl( t(t-1)^2 - 0 \bigr) = t(t-1)(t-2)^2 . $$
You can check this directly: color the triangle $1, 2, 3$ in $t(t-1)(t-2)$ ways, and then give the vertex $4$ any color other than those of $2$ and $3$.

## One walk, many counts

Both counts walk down the same tree. They differ only in two places: the sign of the step ($+$ for trees, $-$ for colorings) and the values at the leaves. The graphs at the bottom need not be this small. We could go on until every edge is a loop or a bridge, and then each leaf is a list of loops and bridges.

So the question of the chapter is this. Is there one polynomial that records the whole walk, so that each count of this kind is a value of it? The walk is not unique, since we may pick the edges in any order. So we must also see why the answer does not depend on the order. @sec:ttp-rank-polynomial defines the polynomial by a sum that uses no order at all, and @sec:ttp-recursion shows that it obeys the rule of the walk.

::: check chk:ttp-opening

1. Use the rule for trees with $f = c$ to find $\tau(G \setminus c)$ and $\tau(G / c)$ directly. Which graphs are they?
2. In the third leaf of @fig:ttp-tree, delete and contract the bridge $b$. What does the rule for trees give, and why is $\tau(H \setminus b) = 0$?
3. Find $P(G, 3)$ and list the colorings with the colors $1, 2, 3$ that give the vertex $1$ the color $1$ and the vertex $2$ the color $2$.
:::
