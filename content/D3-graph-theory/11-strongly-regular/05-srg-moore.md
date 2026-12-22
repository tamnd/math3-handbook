---
title: Moore graphs
---

The [diameter]{.idx} of a connected graph is the largest distance between two of its vertices (@def:graph-distance). A network with few links at each node and short paths between all nodes is a graph with small maximum degree and small diameter. How many vertices can such a graph have?

::: theorem thm:srg-moore-bound (The Moore bound) {lean="none: the bound is short, but the case of equality with girth 5 is long"}
Let $G$ be a graph with maximum degree $k \ge 2$ and diameter 2. Then $n \le k^2 + 1$. Equality holds if and only if $G$ is $k$-regular and has girth 5.
:::

::: proof
Fix a vertex $v$. Every other vertex is a neighbour of $v$ or a neighbour of a neighbour. There are at most $k$ neighbours, and each has at most $k - 1$ neighbours other than $v$. So $n \le 1 + k + k(k - 1) = k^2 + 1$.

Equality holds at $v$ exactly when $v$ and its neighbours have degree $k$, no two neighbours of $v$ are adjacent, and the $k(k - 1)$ vertices at distance 2 are distinct. The last two conditions say that no triangle and no 4-cycle passes through $v$. If $n = k^2 + 1$, this holds at every $v$, so $G$ is $k$-regular with no cycle of length 3 or 4. A shortest cycle $C$ has length at most 5. Otherwise take two vertices at distance 3 on $C$. They have a path of length at most 2 between them, and $C$ with this path contains a shorter cycle. So the girth is 5. Conversely, if $G$ is $k$-regular with girth 5, then equality holds at each vertex.
:::

@fig:srg-moore-tree shows the count for the Petersen graph, with $k = 3$ and $n = 10 = 3^2 + 1$.

::: figure fig:srg-moore-tree {fig=d3-srg-moore-tree width=0.6}
The Petersen graph seen from the vertex $v$. Its 3 neighbours and their 6 other neighbours fill all $1 + 3 + 6 = 10$ vertices, so the Moore bound holds with equality. The remaining edges, drawn dashed, join the 6 vertices at distance 2 into a 6-cycle.
:::

::: definition def:srg-moore-graph (Moore graph)
A graph with diameter 2 and girth 5 is a **Moore graph**.
:::

::: lean def:srg-moore-graph
:::

::: theorem thm:srg-moore-srg (Moore graphs are strongly regular) {lean="none: Mathlib has no Moore graphs; the proof is long"}
A Moore graph is $k$-regular for some $k \ge 2$. It has $k^2 + 1$ vertices and is strongly regular with the parameters $(k^2 + 1, k, 0, 1)$.
:::

::: proof
Let $G$ be a Moore graph. Two nonadjacent vertices have a common neighbour, since the diameter is 2, and at most one, since there is no 4-cycle. Two adjacent vertices have no common neighbour, since there is no triangle.

Let $u$ and $v$ be nonadjacent, with the common neighbour $w$. Each $x \in N(u)$ other than $w$ is not adjacent to $v$, so $x$ and $v$ have one common neighbour $\phi(x)$ in $N(v)$. Then $\phi(x) \ne w$, since $u, x, w$ would form a triangle. If $\phi(x) = \phi(x')$ for $x \ne x'$, then $u, x, \phi(x), x'$ form a 4-cycle. So $\phi$ maps $N(u) \setminus \{w\}$ into $N(v) \setminus \{w\}$ one to one, and $\deg u \le \deg v$. By symmetry the degrees are equal.

So the degree is constant along each edge of the complement $\bar G$. Suppose $\bar G$ is disconnected, with a component $X$ and the rest $Y$. In $G$ every vertex of $X$ is adjacent to every vertex of $Y$. Two vertices on each side would give a 4-cycle, so one side is a single vertex $w$. The other side has no edge, since an edge would make a triangle with $w$. Then $G$ is a star and has no cycle, which is false. So $\bar G$ is connected, and $G$ is $k$-regular. The girth is 5, so $k \ge 2$, and @thm:srg-moore-bound gives $n = k^2 + 1$.
:::

The cycle $C_5$ is the Moore graph with $k = 2$, and the Petersen graph is one with $k = 3$. The eigenvalues decide which other degrees are possible.

::: theorem thm:srg-hoffman-singleton (The Hoffman-Singleton theorem) {lean="none: rests on the eigenvalues and multiplicities of strongly regular graphs"}
A Moore graph has degree $k \in \{2, 3, 7, 57\}$.
:::

::: proof
By @thm:srg-moore-srg the graph has the parameters $(k^2 + 1, k, 0, 1)$. So $a - c = -1$ and $\Delta = 1 + 4(k - 1) = 4k - 3$. By @eq:srg-multiplicities, $(f - g)\sqrt\Delta = k^2 - 2k$.

If $f = g$, then $k^2 = 2k$ and $k = 2$. If $f \ne g$, then by @thm:srg-integrality $\Delta = d^2$ for an integer $d$, and $k = (d^2 + 3)/4$. Then
$$ k^2 - 2k = \frac{(d^2 + 3)(d^2 - 5)}{16} , \qquad \text{so} \qquad 16(f - g)d = d^4 - 2d^2 - 15 . $$
The left side and $d^4 - 2d^2$ are multiples of $d$, so $d$ divides 15. Thus $d \in \{1, 3, 5, 15\}$ and $k \in \{1, 3, 7, 57\}$. The value $k = 1$ is excluded, since $k \ge 2$.
:::

For $k = 3$ the proof of @thm:srg-moore-bound does more. It builds the graph.

::: corollary cor:srg-petersen-unique (The Petersen graph is unique) {lean="none: needs an isomorphism to the Petersen graph; the proof is long"}
Every Moore graph of degree 3 is isomorphic to the Petersen graph.
:::

::: proof
Fix a vertex $v$ with the neighbours $x_1, x_2, x_3$. Each $x_i$ has two more neighbours, and these six vertices are all distinct and fill the rest of the graph. Each of the six has degree 3, and only one edge goes up to its parent $x_i$. It has no edge to another $x_j$, since that would make a 4-cycle through $v$. So the six vertices span a 2-regular graph. It has no triangle, so it is a 6-cycle. Two children of the same $x_i$ are not adjacent on it, which would make a triangle. They are not at distance 2 on it, which would make a 4-cycle. So they are opposite on the 6-cycle. This fixes the graph up to the names of the vertices, and the Petersen graph is a Moore graph of degree 3.
:::

For $k = 7$ there is exactly one Moore graph [@hoffmansingleton1960]. It is the **Hoffman-Singleton graph**, with 50 vertices. Take five pentagons $P_0, \dots, P_4$ and five pentagrams $Q_0, \dots, Q_4$, each on the vertices $0, \dots, 4$. In $P_h$ the vertex $j$ is adjacent to $j \pm 1$, and in $Q_i$ to $j \pm 2$. Join the vertex $j$ of $P_h$ to the vertex $hi + j$ of $Q_i$, modulo 5 (@fig:srg-hoffman-singleton). Each vertex has 2 neighbours in its own pentagon or pentagram and 5 in the other row, so the degree is 7. The tests in `examples/D3/srg` check that this graph has the parameters $(50, 7, 0, 1)$, the girth 5 and the spectrum of the table in @sec:srg-eigenvalues.

::: figure fig:srg-hoffman-singleton {fig=d3-srg-hoffman-singleton width=0.95}
The Hoffman-Singleton graph. The top row has the pentagons $P_0, \dots, P_4$, and the bottom row the pentagrams $Q_0, \dots, Q_4$. The vertex $j$ of $P_h$ is adjacent to the vertex $hi + j$ of $Q_i$. Only the 5 edges from the vertex 0 of $P_1$ to the vertex $i$ of $Q_i$ are drawn, out of 125.
:::

::: check chk:srg-moore
1. Find the multiplicities $f$ and $g$ for a Moore graph of degree 57, and its number of vertices.
2. Why does the proof of @thm:srg-hoffman-singleton not allow $k = 4$?
3. In the Hoffman-Singleton graph, find the common neighbour of the vertex 0 of $P_0$ and the vertex 0 of $P_1$.
:::
