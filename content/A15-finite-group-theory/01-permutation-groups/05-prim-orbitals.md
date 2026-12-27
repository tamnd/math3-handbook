---
title: Orbital graphs
---

A block system tells you which pairs of points lie together. So look at the pairs. If $G$ acts on $X$, it also acts on the ordered pairs, by $g(x, y) = (gx, gy)$. This turns the question about blocks into a question about paths in graphs.

## Orbits on pairs

::: definition def:prim-orbital (Orbital, orbital graph, suborbit) {lean="none: not in Mathlib"}
Let $G$ act transitively on $X$. An *orbital* is an orbit $\Delta$ of $G$ on $X \times X$. The orbital $\{(x, x) : x \in X\}$ is the *diagonal*. The **orbital graph** of $\Delta$ is the directed graph with the vertex set $X$ and an arc from $x$ to $y$ for each $(x, y) \in \Delta$. A **suborbit** is an orbit of a point stabilizer $G_x$ on $X$.
:::

The diagonal is one orbital because $G$ is transitive. The number of orbitals is the rank of the action (@def:indr-rank). A8 proved that it is also the number of suborbits of $G_x$ (@prop:indr-rank). We need the bijection behind this equality. For an orbital $\Delta$ let

$$
\Delta(x) = \{y \in X : (x, y) \in \Delta\} .
$$ {#eq:prim-suborbit}

This is the set of the points to which an arc goes from $x$. If $y$ and $y'$ are in $\Delta(x)$, then some $g$ sends $(x, y)$ to $(x, y')$, and $g \in G_x$. So $\Delta(x)$ is one orbit of $G_x$, and $\Delta \mapsto \Delta(x)$ is a bijection from orbitals to suborbits of $G_x$. The diagonal belongs to $\{x\}$.

The rank is 1 only on one point. The rank is 2 if and only if $|X| \ge 2$ and any two pairs of different points can be moved to each other, so exactly for the 2-transitive actions. The rank measures how far an action is from being 2-transitive.

If $\Delta$ is an orbital, so is $\Delta^* = \{(y, x) : (x, y) \in \Delta\}$. It is called the *paired* orbital, and its graph has all arcs turned round. If $\Delta = \Delta^*$, then arcs come in both directions, and we draw the orbital graph with undirected edges.

::: example ex:prim-petersen (Ten pairs from five points)
Let $S_5$ act on the ten sets $\{a, b\}$ with two elements of $\{1, 2, 3, 4, 5\}$. The stabilizer of $\{1, 2\}$ can permute $1, 2$ and $3, 4, 5$ freely. Its orbits are $\{1, 2\}$ itself, the 3 pairs that are disjoint from $\{1, 2\}$, and the 6 pairs that have one element in common with it. So the rank is 3, with suborbits of the sizes 1, 3 and 6. Both orbitals off the diagonal are paired with themselves. In the first graph two pairs are neighbors if they are disjoint. This is the graph of Petersen, with 15 edges. The second one is its complement with 30 edges, see @fig:prim-orbitals.
:::

::: figure fig:prim-orbitals {fig=a15-prim-orbitals width=0.98}
The two orbital graphs of $S_5$ on the ten pairs, apart from the diagonal. Left: two pairs are joined if they are disjoint, which gives the graph of Petersen. Right: two pairs are joined if they have one element in common. In both pictures the neighbors of the pair 12 are filled. There are 3 on the left and 6 on the right. Both graphs are connected.
:::

::: example ex:prim-seven-orbitals (Arrows that do not turn round)
Let $G$ be the group of the 21 maps $t \mapsto at + b$ of $\mathbb{Z}/7$ with $a \in \{1, 2, 4\}$. The stabilizer of 0 has the orbits $\{0\}$, $\{1, 2, 4\}$ and $\{3, 5, 6\}$. In the orbital graph for $\{1, 2, 4\}$ an arc goes from $x$ to $x + 1$, $x + 2$ and $x + 4$. Between two different points there is exactly one arc, since $-1, -2, -4$ are $6, 5, 3$. So the two orbitals are paired with each other. No element of $G$ exchanges two points, and this is clear in another way too: 21 is odd, and $G$ has no element of even order.
:::

## Connected graphs and primitive groups

Every element of $G$ is an automorphism of every orbital graph. Therefore a property of an orbital graph is a property that $G$ must respect. A graph that falls into pieces gives a division of the points.

::: theorem thm:prim-higman (Higman's criterion) {lean="none: not in Mathlib"}
Let $G$ act transitively on $X$ with $|X| \ge 2$. The action is primitive if and only if the orbital graph of every orbital other than the diagonal is connected. Here connected means that any two vertices are joined by a path in which the directions of the arcs do not matter.
:::

::: proof
Suppose that $\Delta$ is an orbital other than the diagonal whose graph is not connected. Let $B$ be the connected component of a point $x$. An element $g \in G$ is an automorphism of the graph, so it sends components to components. Thus the components form a block system. The component $B$ is not $X$, and it has more than one point, because an arc starts at $x$ and ends at another point. So the action is imprimitive.

Conversely, suppose that $B$ is a block with $1 < |B| < |X|$. Take two different points $x, y \in B$ and the orbital $\Delta$ of $(x, y)$. An arc of its graph has the form $(gx, gy)$, and both ends lie in the block $gB$. So no arc joins different blocks of the system, and the graph is not connected.
:::

For $S_5$ on ten pairs both graphs of @fig:prim-orbitals are connected. So the action is primitive, and the stabilizer of a pair, a group of order 12, is a maximal subgroup of $S_5$. Now take $S_4$ on six pairs. The pair $\{1, 2\}$ is disjoint from one other pair only, $\{3, 4\}$. The graph of the disjoint pairs consists of three separate edges, so this action is imprimitive. Its blocks are the three edges.

The criterion is also a good way to see blocks in a picture. Choose a point $x$ and an orbit of $G_x$, draw the arcs, and look if the drawing falls apart. Conversely, one block shows which graphs are not connected: those of the points $y \in B$.

## Paths that follow the arrows

In a directed graph it can happen that you can go from $x$ to $y$ along the arrows and not back. In an orbital graph of a finite group this is impossible.

::: proposition prop:prim-strongly-connected (Connected implies strongly connected) {lean="none: not in Mathlib"}
Let $G$ be finite and transitive on $X$. If an orbital graph of $G$ is connected, then for any two points $x$ and $y$ there is a path from $x$ to $y$ that follows the directions of the arcs.
:::

::: proof
For $x \in X$ let $R(x)$ be the set of the points that you can reach from $x$ by a path along the arcs, with $x$ itself. Elements of $G$ send paths to paths, so $gR(x) = R(gx)$, and all sets $R(x)$ have the same size. If $y \in R(x)$, then $R(y) \subseteq R(x)$, because a path from $x$ to $y$ can be continued. The sizes are equal and finite, so $R(y) = R(x)$. In particular $x \in R(y)$. So whenever an arc leads from $x$ to $y$, a path leads back from $y$ to $x$. Replace each arc that a path uses in the wrong direction by such a path. Then a path that ignores the directions becomes one that follows them.
:::

Without finiteness this fails. Let $\mathbb{Z}$ act on itself by translations. The orbital graph of $(0, 1)$ is an infinite line with all arrows to the right, and it is connected. There is no path from 1 back to 0.

The proposition has a useful consequence for counting. If $G$ is primitive of rank $r$, then from a point $x$ every other point is reached by a path along the arcs of any orbital graph off the diagonal. How long must such a path be? The points at distance $j$ from $x$ form a union of suborbits, so there are at most $r - 1$ different positive distances. @exr:prim-rank-bound turns this into a bound for the degree by the rank and the size of one suborbit. A primitive group with a small suborbit and a small rank is small.

::: check chk:prim-orbitals
1. The dihedral group $D_6$ acts on the corners of a hexagon. Find the suborbits of the corner 0 and the rank. Which orbital graphs are connected?
2. In @ex:prim-seven-orbitals find a path along the arcs from 1 to 0 in the orbital graph for $\{1, 2, 4\}$. Is $G$ primitive?
3. A primitive group has rank 4 and suborbits of the sizes 1, 2, 2 and 2. What is its degree? Name such a group.
:::
