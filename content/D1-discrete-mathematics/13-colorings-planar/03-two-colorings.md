---
title: Two colors and odd cycles
---

Which graphs can be colored with two colors? Walk along a path in a 2-colored graph: the colors alternate, 1, 2, 1, 2, and so on. Now walk around a cycle and come back to the start. You return to the color you started with only if the cycle has an even number of steps. This one observation decides the question.

## Cycles

::: proposition prop:odd-cycle-chromatic (The chromatic number of a cycle)
Let $n \ge 3$. The cycle $C_n$ has $\chi(C_n) = 2$ when $n$ is even, and $\chi(C_n) = 3$ when $n$ is odd.
:::

::: proof
Number the vertices $0, 1, \dots, n - 1$ around the cycle, so that the edges are $\{i, i + 1\}$ for $0 \le i \le n - 2$ and $\{n - 1, 0\}$. The cycle has an edge, so $\chi(C_n) \ge 2$.

Let $n$ be even. Give vertex $i$ the color 1 when $i$ is even and 2 when $i$ is odd. The ends of an edge $\{i, i + 1\}$ have different parities, and the ends of $\{n - 1, 0\}$ do too, since $n - 1$ is odd. So this is a 2-coloring.

Let $n$ be odd, and suppose $c$ is a 2-coloring. The neighbours $i$ and $i + 1$ have different colors, so $c(i + 1) = 3 - c(i)$. By induction on $i$, $c(i) = c(0)$ for even $i$ and $c(i) = 3 - c(0)$ for odd $i$. Then $n - 1$ is even, so $c(n - 1) = c(0)$, but $n - 1$ and $0$ are neighbours. This contradiction shows $\chi(C_n) \ge 3$. Three colors suffice: color the path $0, 1, \dots, n - 2$ with 1 and 2 in turn, and give vertex $n - 1$ the color 3.
:::

@fig:odd-cycle-colors shows the two cases. In panel (b) the colors alternate from the top until the last vertex, whose two neighbours already use both colors.

::: figure fig:odd-cycle-colors {fig=d1-odd-cycle-colors width=0.95}
(a) The cycle $C_6$ with the colors 1 and 2 in turn. (b) The cycle $C_5$ colored 1, 2, 1, 2 from the top, clockwise: the fifth vertex has a neighbour of each color, and no color is left for it. (c) The cycle $C_5$ with three colors.
:::

In Lean with Mathlib, `SimpleGraph.chromaticNumber_cycleGraph_of_odd` gives the odd case of @prop:odd-cycle-chromatic, and @exr:col-lean-cycle asks you to use it.

## Bipartite graphs

A graph is bipartite (@def:bipartite-graph) if its vertex set is the union of two disjoint sets $A$ and $B$ such that each edge has one end in $A$ and one in $B$. Coloring $A$ with 1 and $B$ with 2 gives a 2-coloring. Conversely, the two color classes of a 2-coloring are such sets $A$ and $B$. So a graph is 2-colorable exactly when it is bipartite. Chapter 10 characterized the bipartite graphs by their cycles, and with it we get the full answer to our question.

::: theorem thm:col-two-colorable (Two-colorable graphs)
For a graph $G$ the following are equivalent:

1. $G$ is 2-colorable;
2. $G$ is bipartite;
3. $G$ has no cycle of odd length.
:::

::: proof
We showed above that 1 and 2 are equivalent. That 2 and 3 are equivalent is @thm:bipartite-odd-cycle. For the direction from 1 to 3 there is also a direct proof: if $G$ has an odd cycle $C$, a 2-coloring of $G$ would restrict to a 2-coloring of $C$, which @prop:odd-cycle-chromatic rules out.
:::

::: lean thm:col-two-colorable
:::

The proof of @thm:bipartite-odd-cycle in Chapter 10 also gives an algorithm. In each connected component, pick a vertex $s$ and run breadth first search from it. Color a vertex 1 if its distance from $s$ is even and 2 if it is odd. If some edge joins two vertices of one color, the two paths back to $s$ and that edge contain an odd cycle, and the graph is not 2-colorable. The function `TwoColor` of `examples/D1/coloring` does this. Its work is a constant times $n + m$, the same as greedy.

::: example ex:col-bipartite-examples (Graphs with two colors)
1. Every tree with at least two vertices has chromatic number 2, since a tree has no cycles at all.
2. The cube graph $Q_3$, with the eight words of length 3 over $\{0, 1\}$ as vertices and an edge between two words that differ in one place, is bipartite. Color a word by the parity of its number of ones: one step changes this number by one.
3. The Petersen graph contains a cycle of length 5, so it is not bipartite. Its chromatic number is 3; @exr:col-small-graphs asks you for a 3-coloring.
:::

::: corollary cor:col-three-odd-cycle (Three colors and odd cycles)
If $\chi(G) \ge 3$, then $G$ contains a cycle of odd length.
:::

So the graphs that need three or more colors are those with an odd cycle. An odd cycle is a certificate for this that you can check by hand. For three colors there is no such certificate known. Deciding whether a graph is 3-colorable is an NP-complete problem, which Chapter 16 names.

::: pitfall pit:col-no-triangle (No triangle does not mean two colors)
A triangle is the shortest odd cycle, and a graph with a triangle needs three colors. But a graph without triangles can still need three colors: the cycle $C_5$ has no triangle and $\chi(C_5) = 3$. To prove that a graph is not 2-colorable, look for any odd cycle, not only for triangles.
:::

::: check chk:col-bipartite
1. Is the cycle $C_{100}$ 2-colorable? Is $C_{101}$?
2. A graph is drawn as a square with both diagonals. What is its chromatic number?
3. Run the method by distances on the wheel $W_5$ with $s$ the hub. Which edge shows that $W_5$ is not bipartite?
:::
