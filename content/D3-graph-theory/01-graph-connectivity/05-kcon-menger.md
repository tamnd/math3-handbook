---
title: Menger's theorem
---

Many disjoint routes between two towns force a large set of towns that separates them. Menger's theorem gives the converse. It is the central theorem of this chapter, and Kőnig's and Hall's theorems of D1 are special cases of it.

## Disjoint paths

::: definition def:kcon-disjoint-paths (Disjoint paths)
Paths from a vertex $x$ to a vertex $y$ are **internally disjoint paths** when no two of them share a vertex other than $x$ and $y$. For sets $A, B \subseteq V(G)$, an [$A$-$B$ path]{.idx} is a path whose first vertex is its only vertex in $A$ and whose last vertex is its only vertex in $B$. A set $X$ of vertices [separates $A$ from $B$]{.idx} when every $A$-$B$ path has a vertex in $X$.
:::

::: lean def:kcon-disjoint-paths
:::

A single vertex of $A \cap B$ is an $A$-$B$ path of length 0. A walk from $A$ to $B$ contains an $A$-$B$ path: cut it to a path, then keep the part from its last vertex in $A$ to the next vertex in $B$.

If $G$ has $k$ disjoint $A$-$B$ paths, a set that separates $A$ from $B$ has a different vertex on each, so it has at least $k$ vertices. @fig:kcon-menger shows a case where both numbers are 3.

::: figure fig:kcon-menger {fig=d3-kcon-menger width=0.85}
Three internally disjoint paths from $s$ to $t$, and the set $\{x_1, x_2, x_3\}$ of hollow vertices that separates $s$ from $t$.
:::

## The theorem

::: theorem thm:kcon-menger (Menger's theorem) {lean="none: Menger's theorem is not in Mathlib; the proof is long"}
1. For every graph $G$ and all sets $A, B \subseteq V(G)$, the least size of a set that separates $A$ from $B$ equals the largest number of disjoint $A$-$B$ paths.
2. For two vertices $x$ and $y$ that are not adjacent, the least size of a set of vertices that separates $x$ from $y$ equals the largest number of internally disjoint paths from $x$ to $y$.
:::

The following proof of the first part is Göring's [@goring2000]. It uses induction on the number of edges and the contraction of Section 4. For an edge $e = xy$, let $A' = A$ if $A$ avoids $x$ and $y$, and otherwise let $A'$ be $A \setminus \{x, y\}$ with $v_e$ added. Define $B'$ in the same way.

::: proof
Let $k$ be the least size of a set that separates $A$ from $B$. We show that $G$ has $k$ disjoint $A$-$B$ paths, by induction on the number of edges. If $G$ has no edges, the $A$-$B$ paths are the single vertices of $A \cap B$. Then $A \cap B$ separates, so $k = \lvert A \cap B \rvert$, and these vertices are $k$ disjoint paths.

Let $e = xy$ be an edge, and suppose that $G$ has no $k$ disjoint $A$-$B$ paths. Then $G/e$ has no $k$ disjoint $A'$-$B'$ paths either. Indeed, at most one of them passes through $v_e$, and they become disjoint walks of $G$ that contain $A$-$B$ paths. By induction, a set $Y$ of fewer than $k$ vertices separates $A'$ from $B'$ in $G/e$. If $v_e \notin Y$, then $Y$ separates $A$ from $B$ in $G$, since the image of an $A$-$B$ path in $G/e$ contains an $A'$-$B'$ path. This contradicts the choice of $k$. So $v_e \in Y$, and the set $X = (Y \setminus \{v_e\}) \cup \{x, y\}$ separates $A$ from $B$ in $G$, with $\lvert X \rvert = \lvert Y \rvert + 1 \le k$. Hence $\lvert X \rvert = k$.

Now consider $G - e$. Let $S$ separate $A$ from $X$ in $G - e$. An $A$-$B$ path $P$ of $G$ meets $X$; its part up to the first vertex of $X$ does not use $e$, as both ends of $e$ lie in $X$. This part is an $A$-$X$ path of $G - e$, so it meets $S$. So $S$ separates $A$ from $B$ in $G$, and $\lvert S \rvert \ge k$. By induction $G - e$ has $k$ disjoint $A$-$X$ paths, and in the same way $k$ disjoint $X$-$B$ paths. Each vertex of $X$ ends one of the first paths and starts one of the second.

An $A$-$X$ path $P$ and an $X$-$B$ path $Q$ share no vertex $u$ outside $X$. Otherwise $P$ up to $u$, then $Q$ from $u$, would be a walk from $A$ to $B$ that avoids $X$. So the path $P$ that ends at $x \in X$ and the path $Q$ that starts at $x$ meet only in $x$, and together they form a path from $A$ to $B$. The $k$ paths formed in this way are disjoint, and each contains an $A$-$B$ path. This contradicts our assumption.

For the second part, apply the first part to $G - \{x, y\}$ with $A = N(x)$ and $B = N(y)$. The inner part of a path from $x$ to $y$ is a walk from $A$ to $B$, and an $A$-$B$ path becomes a path from $x$ to $y$ when $x$ and $y$ are added. So separating sets and disjoint paths correspond in the two graphs.
:::

## The global forms

The [[edge-connectivity|edge connectivity]] has its own form of the theorem. Two paths are [edge-disjoint]{.idx} when they share no edge.

::: theorem thm:kcon-menger-edge (Menger's theorem for edges) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
For two different vertices $x$ and $y$ of a graph, the least number of edges whose removal leaves no path from $x$ to $y$ equals the largest number of edge-disjoint paths from $x$ to $y$.
:::

Section 6 proves it, and @exr:kcon-line-graph derives it from @thm:kcon-menger. With the two local forms, Whitney turned $k$-connectivity into a statement about paths [@whitney1932].

::: lemma lem:kcon-delete-edge (Deleting an edge)
If $G$ is $k$-connected with $k \ge 1$ and $e$ is an edge, then $G - e$ is $(k - 1)$-connected.
:::

::: proof
Suppose $S$ has at most $k - 2$ vertices and $G - e - S$ is disconnected. As $G - S$ is connected, $e = xy$ is a bridge of $G - S$, and $G - S - e$ has two components $X \ni x$ and $Y \ni y$. They have $n - \lvert S \rvert \ge 3$ vertices together, so one of them, say $X$, has a vertex other than $x$. Then $G - (S \cup \{x\})$ is disconnected, while $S \cup \{x\}$ has fewer than $k$ vertices. This is impossible.
:::

::: lean lem:kcon-delete-edge
:::

::: theorem thm:kcon-whitney-k-connected (Whitney's theorem) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Let $G$ have at least two vertices.

1. $G$ is $k$-connected if and only if every two vertices are joined by $k$ internally disjoint paths.
2. $G$ is $k$-edge-connected if and only if every two vertices are joined by $k$ edge-disjoint paths.
:::

::: proof
1. Suppose every two vertices are joined by $k$ internally disjoint paths. Then $G$ has at least $k + 1$ vertices, as at most one path has no inner vertex. A set $S$ of fewer than $k$ vertices misses one of the $k$ paths between two vertices outside $S$, so $G - S$ is connected. Conversely, let $G$ be $k$-connected and $x \ne y$. If $x$ and $y$ are not adjacent, every set that separates them has at least $k$ vertices, and @thm:kcon-menger gives $k$ paths. If $xy$ is an edge, $G - xy$ is $(k - 1)$-connected by @lem:kcon-delete-edge, so it has $k - 1$ internally disjoint paths from $x$ to $y$ by the first case. The edge $xy$ is the $k$-th path.
2. A set of fewer than $k$ edges misses one of $k$ edge-disjoint paths. Conversely, if $G$ is $k$-edge-connected, no set of fewer than $k$ edges leaves $x$ without a path to $y$, and @thm:kcon-menger-edge gives $k$ edge-disjoint paths.
:::

::: example
The [[petersen-graph|Petersen graph]] is 3-connected. Number it as in @fig:kcon-ears, with the outer cycle $0, \dots, 4$, the spokes $i\,(i+5)$ and the inner edges $5\,7$, $7\,9$, $9\,6$, $6\,8$, $8\,5$. Up to the maps $i \mapsto i + 1$ and $i \mapsto -i$ modulo 5, applied to $i$ and to $5 + i$, every pair of vertices that are not adjacent is one of $\{0, 2\}$, $\{5, 6\}$, $\{0, 6\}$ and $\{0, 7\}$. Three internally disjoint paths join each of them: $0\,1\,2$, $0\,4\,3\,2$, $0\,5\,7\,2$; $5\,8\,6$, $5\,0\,1\,6$, $5\,7\,9\,6$; $0\,1\,6$, $0\,5\,8\,6$, $0\,4\,9\,6$; $0\,5\,7$, $0\,1\,2\,7$, $0\,4\,9\,7$. So $\kappa = 3$ by @thm:kcon-whitney-k-connected.
:::

## Fans and cycles

::: lemma lem:kcon-expansion (Expansion lemma)
If $G$ is $k$-connected and $G'$ is $G$ with a new vertex $y$ adjacent to at least $k$ vertices of $G$, then $G'$ is $k$-connected.
:::

::: proof
Let $S$ have fewer than $k$ vertices. If $y \in S$, then $G' - S = G - (S \setminus \{y\})$ is connected. If $y \notin S$, then $G - S$ is connected and $y$ has a neighbour outside $S$. Also $G'$ has more than $k + 1$ vertices.
:::

::: lean lem:kcon-expansion
:::

::: lemma lem:kcon-fan (Fan lemma) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Let $G$ be $k$-connected, $x$ a vertex and $U$ a set of at least $k$ vertices that does not contain $x$. Then $G$ has $k$ paths from $x$ to $U$ that share only $x$ and that meet $U$ only at their last vertices.
:::

::: proof
Add a vertex $y$ adjacent to all of $U$. The new graph is $k$-connected by @lem:kcon-expansion, and $x$ and $y$ are not adjacent, so @thm:kcon-menger gives $k$ internally disjoint paths from $x$ to $y$. Remove $y$ from each, and cut each path at its first vertex in $U$.
:::

Such a set of paths is a [fan]{.idx} from $x$ to $U$. @fig:kcon-fan shows one in a 4-connected graph.

::: figure fig:kcon-fan {fig=d3-kcon-fan width=0.5}
A fan from $x = 0$ to $U = \{4, 5, 6, 7\}$ in the 4-connected graph on ten vertices in which each vertex is adjacent to the two nearest vertices on each side. The four paths $0\,2\,4$, $0\,1\,3\,5$, $0\,8\,6$ and $0\,9\,7$ share only $0$.
:::

::: corollary cor:kcon-two-paths (Paths between two sets) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
If $G$ is $k$-connected and $A, B \subseteq V(G)$ have at least $k$ vertices each, then $G$ has $k$ disjoint $A$-$B$ paths.
:::

::: proof
Let $X$ have fewer than $k$ vertices. Then $G - X$ is connected, and it has a vertex of $A$ and a vertex of $B$, so it has an $A$-$B$ path. Hence no such $X$ separates $A$ from $B$, and @thm:kcon-menger gives $k$ paths.
:::

Dirac extended @thm:kcon-whitney-two-connected from two vertices to $k$ [@dirac1960].

::: proposition prop:kcon-dirac-cycle (Dirac's theorem on cycles) {lean="none: rests on Menger's theorem and the fan lemma"}
Let $k \ge 2$. In a $k$-connected graph, every $k$ vertices lie on a common cycle.
:::

::: proof
We use induction on $k$; the case $k = 2$ is @thm:kcon-whitney-two-connected. Let $k \ge 3$, let $S$ be a set of $k$ vertices and $x \in S$. The graph is $(k - 1)$-connected, so a cycle $C$ contains $S \setminus \{x\}$. If $x \in C$ we are done.

Suppose $x \notin C$ and $C$ has at least $k$ vertices. By @lem:kcon-fan there are $k$ paths from $x$ to $V(C)$ that share only $x$ and meet $C$ only at their ends $u_1, \dots, u_k$, numbered in their order along $C$. These ends cut $C$ into $k$ arcs, and only $k - 1$ vertices of $S$ lie on $C$, so some arc has no vertex of $S$ inside it. Replace this arc by the two fan paths from its ends to $x$. The new cycle contains $S$.

If $C$ has fewer than $k$ vertices, then $V(C) = S \setminus \{x\}$. Take a fan of $k - 1$ paths from $x$ to $V(C)$, by @lem:kcon-fan for $k - 1$. Two of the ends are neighbours on $C$; replace the edge between them by the two fan paths.
:::

::: check chk:kcon-menger
1. Find three internally disjoint paths between two opposite corners of the cube $Q_3$.
2. Why must $x$ and $y$ be non-adjacent in the second part of @thm:kcon-menger?
3. In @fig:kcon-fan, find a fan from $0$ to $\{3, 4, 5, 6\}$.
:::
