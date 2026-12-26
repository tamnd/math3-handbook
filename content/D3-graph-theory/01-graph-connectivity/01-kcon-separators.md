---
title: Separating sets and connectivity
---

A graph $G$ is [[connected-graph|connected]] when every two vertices are joined by a walk (@def:connected). To measure how well it is connected, we count the vertices or edges that must go before it falls apart. For a set $S$ of vertices, $G - S$ is the graph that remains when the vertices of $S$ and all edges at them are removed. For a set $F$ of edges, $G - F$ keeps all vertices and removes the edges of $F$.

## Connectivity

::: definition def:kcon-separating-set (Separating set)
A set $S \subseteq V(G)$ is a **separating set** of $G$ when $G - S$ has more than one [[connected-component|component]]. For two vertices $x$ and $y$ outside $S$, the set $S$ [separates]{.idx} $x$ from $y$ when $x$ and $y$ lie in different components of $G - S$.
:::

::: lean def:kcon-separating-set
:::

A set that separates $x$ from $y$ meets every path from $x$ to $y$, and the converse holds too. If $x$ and $y$ are adjacent, no set of other vertices separates them. In @fig:kcon-opening the set $\{d\}$ separates $a$ from $e$, and $\{a, c\}$ separates $b$ from $d$.

::: definition def:kcon-connectivity (Connectivity)
The **connectivity** $\kappa(G)$ of a graph $G$ is the least size of a set $S \subseteq V(G)$ such that $G - S$ is disconnected or has only one vertex.
:::

::: lean def:kcon-connectivity
:::

The second option is there for the complete graphs. No set of vertices disconnects $K_n$, since $K_n - S$ is a complete graph again, and $K_n$ falls to one vertex when $n - 1$ vertices go. So $\kappa(K_n) = n - 1$. Every other graph $G$ has two vertices $x, y$ that are not adjacent, and $V(G) \setminus \{x, y\}$ separates them. So $\kappa(G) \le n - 2$, and $\kappa(G)$ is the least size of a separating set.

::: definition def:kcon-k-connected (k-connected graph)
A graph $G$ is a **k-connected graph** when it has more than $k$ vertices and $G - S$ is connected for every set $S$ of fewer than $k$ vertices.
:::

::: lean def:kcon-k-connected
:::

So $G$ is $k$-connected exactly when $\kappa(G) \ge k$, and $\kappa(G)$ is the largest $k$ for which $G$ is $k$-connected. A graph is 2-connected when it has at least three vertices and no vertex whose removal disconnects it.

## Edge connectivity

Roads can fail as well as towns. For a set $X$ of vertices with $\varnothing \ne X \ne V(G)$, the [edge cut]{.idx} $[X, \overline{X}]$ is the set of edges with one end in $X$ and the other end in the complement $\overline{X} = V(G) \setminus X$. The removal of $[X, \overline{X}]$ leaves no edge between $X$ and $\overline{X}$, so it disconnects $G$.

::: definition def:kcon-edge-connectivity (Edge connectivity)
The **edge connectivity** $\kappa'(G)$ of a graph $G$ with at least two vertices is the least size of a set $F$ of edges such that $G - F$ is disconnected. A graph is a **k-edge-connected graph** when it has at least two vertices and $G - F$ is connected for every set $F$ of fewer than $k$ edges.
:::

::: lean def:kcon-edge-connectivity
:::

A smallest set $F$ that disconnects $G$ is an edge cut: if $X$ is the vertex set of a component of $G - F$, then $[X, \overline{X}] \subseteq F$, and equality holds by the choice of $F$. A [[bridge|bridge]] is an edge cut of size 1, so a connected graph with at least two vertices is 2-edge-connected exactly when it has no bridge.

## Whitney's inequality

Let $\delta(G)$ be the smallest degree. The edges at a vertex of degree $\delta(G)$ form an edge cut, and its removal leaves that vertex isolated. So $\kappa'(G) \le \delta(G)$ when $G$ has at least two vertices. A vertex cut is at most as large as an edge cut, by the next theorem of Whitney [@whitney1932].

::: theorem thm:kcon-whitney-inequality (Whitney's inequality) {lean="none: this library has only the bound of the edge connectivity by the least degree, not the bound of the connectivity by the edge connectivity"}
Every graph $G$ with at least two vertices satisfies
$$ \kappa(G) \le \kappa'(G) \le \delta(G) . $$ {#eq:kcon-whitney}
:::

::: proof
The second inequality was shown above. For the first, let $[X, \overline{X}]$ be an edge cut of size $k = \kappa'(G)$. If every vertex of $X$ is adjacent to every vertex of $\overline{X}$, then $k = a(n - a)$ with $a = \lvert X \rvert$, and $a(n - a) - (n - 1) = (a - 1)(n - a - 1) \ge 0$. So $k \ge n - 1 \ge \kappa(G)$.

Otherwise there are $x \in X$ and $y \in \overline{X}$ that are not adjacent. Build a set $S$ with one vertex for each edge of the cut. For an edge at $x$ take its end in $\overline{X}$, and for any other edge take its end in $X$. Then $\lvert S \rvert \le k$. Neither $x$ nor $y$ is in $S$, since $xy$ is not an edge. A path from $x$ to $y$ crosses the cut by an edge $uv$ with $u \in X$, and $u \in S$ if $u \ne x$, while $v \in S$ if $u = x$. So $S$ separates $x$ from $y$, and $\kappa(G) \le \lvert S \rvert \le k$.
:::

Both inequalities can be strict. In the graph of @fig:kcon-whitney-strict, the vertex $v$ is a separating set by itself, so $\kappa = 1$. Every edge cut has at least two edges, so $\kappa' = 2$, and $\delta = 3$.

::: figure fig:kcon-whitney-strict {fig=d3-kcon-whitney-strict width=0.8}
Two copies of $K_4$ and a vertex $v$ with two neighbours in each. The removal of $v$ disconnects the graph, so $\kappa = 1$. The dashed edges form a smallest edge cut, so $\kappa' = 2$. Every vertex has degree at least 3, so $\delta = 3$.
:::

## Some values

::: example
The cycle $C_n$ stays connected when one vertex goes, and two vertices that are not neighbours on it separate it. So $\kappa(C_n) = 2$, also for $C_3 = K_3$, and Whitney's inequality gives $\kappa'(C_n) = 2$. The path $P_n$ with $n \ge 3$ has $\kappa(P_n) = \kappa'(P_n) = 1$.
:::

::: example
Let $G = K_{m,n}$ with $1 \le m \le n$ and $n \ge 2$, with the sides $A$ and $B$. If $S$ misses $a \in A$ and $b \in B$, then $G - S$ is connected, as each vertex is adjacent to $a$ or to $b$. So a separating set contains $A$ or $B$, and $A$ separates the vertices of $B$. Hence $\kappa(K_{m,n}) = m$, and $\kappa'(K_{m,n}) = m$ by @eq:kcon-whitney, since $\delta = m$.
:::

For the [[hypercube-graph|cube]] $Q_d$ and the [[petersen-graph|Petersen graph]] the inequality gives $\kappa(Q_d) \le d$ and $\kappa \le 3$. Both are equalities. Section 5 proves this for the Petersen graph, and @exr:kcon-cube for $Q_d$. A machine can try every set $S$ in the order of size, but this takes about $2^n$ tests.

::: check chk:kcon-separators
1. Find $\kappa$ and $\kappa'$ of the graph that two triangles form when they share one vertex.
2. Find $\kappa(Q_3)$ by trying the sets of two vertices: why does no such set disconnect $Q_3$?
3. Why does a $k$-connected graph have at least $k + 1$ vertices and at least $k(k + 1)/2$ edges?
:::
