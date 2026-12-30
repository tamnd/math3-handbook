---
title: Orders and orientations
---

The regions of a graphical arrangement have a meaning in the graph. Here a graph may have loops and parallel edges. Let $G$ be such a graph with the vertex set $[n]$. Its arrangement $\mathcal{A}_G$ consists of the hyperplanes $x_i = x_j$ for the edges $ij$ with $i \neq j$. A loop gives no hyperplane, and parallel edges give one hyperplane. If $G$ has no loops, then $\mathcal{A}_G = \mathcal{A}_{G_s}$, where the simple graph $G_s$ joins $i$ and $j$ when $G$ has an edge $ij$. The proper colorings of $G$ and of $G_s$ are the same, so $P(G, t) = P(G_s, t) = \chi(\mathcal{A}_G, t)$ by @eq:har-graphical.

An *orientation* of $G$ gives each edge one of its two directions, and it is *acyclic* if it has no directed cycle. A loop is a directed cycle of length $1$, so a graph with a loop has no acyclic orientation. Two parallel edges with opposite directions form a directed cycle of length $2$.

::: proposition prop:zsl-orientations (Regions and acyclic orientations) {lean="none: Mathlib has `SimpleGraph` and `Digraph` but no acyclic orientations and no regions of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Let $G$ be a graph without loops, with the vertex set $[n]$. For a region $C$ of $\mathcal{A}_G$, let $o_C$ direct each edge $ij$ from $i$ to $j$ when $x_i < x_j$ on $C$. Then $C \mapsto o_C$ is a bijection from the regions of $\mathcal{A}_G$ onto the acyclic orientations of $G$. So for every graph $G$ with $n$ vertices, the number of acyclic orientations of $G$ is $(-1)^n P(G, -1)$.
:::

::: proof
The sign of $x_j - x_i$ is the same at all points of $C$, so $o_C$ is well defined. Parallel edges get the same direction. A directed cycle $i_1 \to i_2 \to \dots \to i_k \to i_1$ of $o_C$ would give $x_{i_1} < x_{i_2} < \dots < x_{i_k} < x_{i_1}$ at a point of $C$. So $o_C$ is acyclic. The orientation $o_C$ gives the sign vector of $C$, so different regions give different orientations.

Let $o$ be an acyclic orientation. Start at a vertex and follow arrows. No vertex comes twice, so the walk ends at a *sink*, a vertex with no arrow out. Call a sink $j_n$, remove it, and find a sink $j_{n-1}$ of the rest, and so on. This gives an order $j_1, \dots, j_n$ of $[n]$ in which each edge goes from an earlier vertex to a later one. Put $x_{j_k} = k$. Then $x$ lies on no hyperplane of $\mathcal{A}_G$, and its region $C$ has $o_C = o$. This proves the bijection.

If $G$ has no loops, then @thm:zsl-zaslavsky and $\chi(\mathcal{A}_G, t) = P(G, t)$ give $R(\mathcal{A}_G) = (-1)^n P(G, -1)$. If $G$ has a loop, then $P(G, t) = 0$, and $G$ has no acyclic orientation.
:::

For simple graphs, this is a result of Stanley in D3 (@thm:vcol-stanley). The proof here does not use it. Stanley's notes give this proof to C. Greene and T. Zaslavsky (1983), and Stanley's own proof of 1973 used deletion and contraction [@stanley2007, Corollary 2.3; @stanley1973]. @fig:zsl-orientations shows the triangle. Its $8$ orientations include the $2$ directed cycles, and the other $6$ match the $6$ regions of $\mathcal{B}_3$.

::: figure fig:zsl-orientations {fig=d13-zsl-orientations width=0.75}
The six regions of the braid arrangement $\mathcal{B}_3$, drawn in the plane $x_1 + x_2 + x_3 = 0$. Each region holds a copy of the triangle with the vertices placed as in the key on the right. An arrow goes from $i$ to $j$ when $x_i < x_j$ in the region.
:::

## The braid arrangement

An acyclic orientation of $K_n$ is a linear order of $[n]$: the order $j_1, \dots, j_n$ in the proof is the only one that fits the arrows. So the regions of $\mathcal{B}_n$ are the $n!$ sets
$$ C_w = \{ x \in \mathbb{R}^n : x_{w(1)} < x_{w(2)} < \dots < x_{w(n)} \} , $$
one for each permutation $w$ of $[n]$. For $n = 4$ this gives $24$ regions, and $(-1)^4 P(K_4, -1) = (-1)(-2)(-3)(-4) = 24$.

Two regions are *adjacent* if their sign vectors differ for exactly one hyperplane, the *wall* between them. In $\mathcal{B}_n$, the regions $C_w$ and $C_{w'}$ differ at the hyperplane $x_i = x_j$ when the orders $w$ and $w'$ put $i$ and $j$ in different orders. If this is the only such pair, then $i$ and $j$ are neighbours in $w$. Indeed, an element $k$ between them would keep its place relative to $i$ and to $j$, and so it would force the old order of $i$ and $j$. So the walls of $C_w$ are the swaps of two neighbours in $w$, and each region has $n - 1$ walls. The orders of $[n]$ are the linear extensions of the poset on $[n]$ with no relations. So by @prop:lnx-swaps, a shortest walk from $C_w$ to $C_{w'}$ through walls crosses only the hyperplanes that separate them, and each of them once. The tests of `examples/D13/regions` count the $n! \, (n - 1)/2$ pairs of adjacent regions for $n \le 4$. They also compare regions and acyclic orientations for $60$ random graphs with parallel edges.

::: check chk:zsl-orientations

1. List the acyclic orientations of the path $1 - 2 - 3$, and match them with the regions of $\mathcal{A}_G$.
2. A graph has two vertices joined by three parallel edges. How many acyclic orientations does it have, and what is $(-1)^2 P(G, -1)$?
:::
