---
title: Contraction and 3-connected graphs
---

The ear decomposition builds a 2-connected graph from a cycle. For 3-connected graphs there is a similar way down, by contracting an edge so that the graph stays 3-connected. Chapter 12 uses it to prove Kuratowski's theorem by induction.

## Contraction

::: definition def:kcon-contraction (Contraction of an edge)
Let $e = xy$ be an edge of a graph $G$. The **contraction** of $e$ gives the graph $G/e$. It removes $x$ and $y$, adds a new vertex $v_e$, and joins $v_e$ to each other vertex that is adjacent to $x$ or to $y$ in $G$.
:::

::: lean def:kcon-contraction
:::

So $G/e$ has $n - 1$ vertices and $m - 1 - t$ edges, where $t$ is the number of triangles of $G$ that contain $e$. A contraction does not join two components, so $G/e$ is connected when $G$ is. A set $S$ of vertices of $G/e$ without $v_e$ is a set of vertices of $G$ too, and $(G - S)/e = G/e - S$.

Contraction can lose connectivity. @fig:kcon-contraction shows the [prism]{.idx}, two triangles $abc$ and $a'b'c'$ joined by the edges $aa'$, $bb'$ and $cc'$. It is 3-connected, and so is its contraction by $aa'$, but its contraction by $ab$ is not.

::: figure fig:kcon-contraction {fig=d3-kcon-contraction width=1.0}
Left: the prism, which is 3-connected. Middle: the contraction of $aa'$ gives the wheel with the hub $w$ and the rim $b\,c\,c'\,b'$, with $\kappa = 3$. Right: the contraction of $ab$ leaves $c$ with degree 2, so $\kappa = 2$.
:::

The first step finds what a bad contraction looks like.

::: lemma lem:kcon-bad-contraction (A bad contraction gives a separating triple) {lean="none: Mathlib has no edge contraction and no vertex connectivity; to move separating sets through a contraction is long"}
Let $G$ be 3-connected with at least five vertices, and let $e = xy$ be an edge such that $G/e$ is not 3-connected. Then $G$ has a vertex $z \notin \{x, y\}$ such that $\{x, y, z\}$ is a separating set of $G$.
:::

::: proof
The graph $G/e$ has $n - 1 \ge 4$ vertices, so it has a separating set $S$ with at most two vertices. If $v_e \notin S$, then $G - S$ contracts to the disconnected graph $G/e - S$, so $G - S$ is disconnected, which is impossible. So $v_e \in S$. If $S = \{v_e\}$, then $G - \{x, y\} = G/e - v_e$ is disconnected, again impossible. So $S = \{v_e, z\}$, and $G - \{x, y, z\} = G/e - S$ is disconnected.
:::

## Thomassen's lemma

A 3-connected graph with at most four vertices is $K_4$, and every contraction of $K_4$ gives $K_3$, which is not 3-connected. Every other 3-connected graph has a good edge [@thomassen1980].

::: theorem thm:kcon-contractible-edge (Thomassen's lemma) {lean="none: needs edge contraction and 3-connectivity, which Mathlib does not have; the proof is long"}
Every 3-connected graph $G$ other than $K_4$ has an edge $e$ such that $G/e$ is 3-connected.
:::

::: proof
The graph has at least five vertices. We use a remark: if $T$ is a separating set of size 3 in a 3-connected graph, each vertex $t \in T$ has a neighbour in every component of $G - T$. Indeed, if $t$ has no neighbour in the component $C$, then $T \setminus \{t\}$ separates $C$ from the other components, a separating set of size 2.

Suppose that no edge is good. By @lem:kcon-bad-contraction, each edge $xy$ has a vertex $z$ such that $\{x, y, z\}$ separates $G$. Among all edges $xy$ and such vertices $z$, choose them so that $G - \{x, y, z\}$ has a component $C$ with as few vertices as possible. By the remark, $z$ has a neighbour $v \in C$. The edge $zv$ is bad too, so there is a vertex $w$ such that $\{z, v, w\}$ separates $G$.

The vertices $x$ and $y$ that are not $w$ lie in one component of $G - \{z, v, w\}$, since $xy$ is an edge. So $G - \{z, v, w\}$ has a component $D$ that contains neither $x$ nor $y$. By the remark, $v$ has a neighbour $u \in D$. This $u$ is not $x$, $y$ or $z$, so it lies in $G - \{x, y, z\}$, and it is adjacent to $v \in C$; hence $u \in C$. Now $D$ is a connected subgraph of $G - \{x, y, z\}$ that meets $C$, so $D \subseteq C$. And $v \in C$ is not in $D$. So $D$ has fewer vertices than $C$, which contradicts the choice of $C$.
:::

So contracting good edges leads from any 3-connected graph down to $K_4$. The way back up is a [vertex split]{.idx}, the inverse of a contraction, and it keeps the graph 3-connected.

::: corollary cor:kcon-from-k4 (Every 3-connected graph comes from $K_4$) {lean="none: rests on thm:kcon-contractible-edge"}
A graph $G$ is 3-connected if and only if there is a sequence of graphs $G_0 = K_4, G_1, \dots, G_k = G$ such that each $G_{i+1}$ has an edge $xy$, with both ends of degree at least 3, for which $G_{i+1}/xy = G_i$.
:::

::: proof
If $G$ is 3-connected, @thm:kcon-contractible-edge gives the sequence downwards. A good edge $xy$ of a 3-connected graph has both ends of degree at least 3, as every vertex has.

For the converse, let $G_i$ be 3-connected and $H = G_{i+1}$, with $H/xy = G_i$. Let $S$ be a set of at most two vertices of $H$; we show that $H - S$ is connected. If $S$ avoids $x$ and $y$, then $(H - S)/xy = G_i - S$ is connected, so $H - S$ is connected. If $S = \{x, y\}$, then $H - S = G_i - v_{xy}$, which is connected. If $S$ contains $x$ but not $y$, let $S'$ be $S$ with $x$ replaced by $v_{xy}$. Then $H - S$ is $G_i - S'$ together with $y$. The first part is connected, and $y$ has a neighbour in it, since $y$ has degree at least 3. The case with $y$ in place of $x$ is the same.
:::

## Wheels

::: definition def:kcon-wheel (Wheel)
For $n \ge 3$ the **wheel** $W_n$ is the cycle $C_n$, the [rim]{.idx}, with one more vertex, the [hub]{.idx}, adjacent to all vertices of the rim. The edges at the hub are the [spokes]{.idx}.
:::

::: lean def:kcon-wheel
:::

The wheel $W_3$ is $K_4$, and the middle graph of @fig:kcon-contraction is $W_4$. Every wheel is 3-connected: without the hub a cycle remains, and the hub joins all other vertices. The contraction of a rim edge of $W_n$, for $n \ge 4$, gives $W_{n-1}$. The contraction of a spoke is not 3-connected.

Tutte asked for more: a contraction that merges no edges, so that $e$ lies on no triangle. The wheels are the graphs where this fails. In $W_n$ with $n \ge 4$, the deletion of any edge leaves a vertex of degree 2, and each rim edge lies on a triangle with the hub.

::: theorem thm:kcon-tutte-wheel (Tutte's wheel theorem) {lean="none: needs wheels, edge contraction and 3-connectivity, which Mathlib does not have; the proof is long"}
Let $G$ be a 3-connected graph that is not a wheel. Then $G$ has an edge $e$ such that $G - e$ is 3-connected, or $e$ lies on no triangle and $G/e$ is 3-connected.
:::

Tutte's proof is in [@tutte1961]. So every 3-connected graph comes from a wheel by adding edges and splitting vertices. @cor:kcon-from-k4 starts from $K_4 = W_3$ with splits only, but its splits may add several edges at once.

::: check chk:kcon-three-connected
1. Contract an edge of $K_{3,3}$. Is the result 3-connected?
2. Which edges of the cube $Q_3$ are good, in the sense of @thm:kcon-contractible-edge?
3. Why does the contraction of a spoke of $W_n$, for $n \ge 4$, leave two vertices of degree 2?
:::
