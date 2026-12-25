---
title: 2-connected graphs and ears
---

Whitney described the 2-connected graphs in two ways: by cycles through pairs of vertices, and by a cycle with paths added one at a time.

## Ear decompositions

::: definition def:kcon-ear-decomposition (Ear decomposition)
An [ear]{.idx} of a subgraph $H$ of $G$ is a path of $G$ whose two ends are different vertices of $H$ and whose other vertices and edges are not in $H$. An **ear decomposition** of $G$ is a sequence $P_0, P_1, \dots, P_k$ in which $P_0$ is a cycle, each $P_i$ with $i \ge 1$ is an ear of $P_0 \cup \dots \cup P_{i-1}$, and $P_0 \cup \dots \cup P_k = G$.
:::

::: lean def:kcon-ear-decomposition
:::

An ear can be a single edge between two vertices of $H$. A [closed ear]{.idx} of $H$ is a cycle of $G$ that has exactly one vertex in $H$ and no edge in $H$. A [closed-ear decomposition]{.idx} allows ears and closed ears after $P_0$.

Each ear adds one fewer new vertex than edges, and the cycle $P_0$ has as many vertices as edges. So an ear decomposition of a graph with $n$ vertices and $m$ edges has $m - n + 1$ paths, with $P_0$ counted. The same count holds for a closed-ear decomposition. @fig:kcon-ears shows the $15 - 10 + 1 = 6$ paths of an ear decomposition of the Petersen graph.

::: figure fig:kcon-ears {fig=d3-kcon-ears width=0.6}
An ear decomposition of the Petersen graph: the outer cycle $P_0 = 0\,1\,2\,3\,4\,0$, then the ears $P_1 = 0\,5\,7\,2$, $P_2 = 1\,6\,8\,3$, $P_3 = 4\,9\,7$, $P_4 = 9\,6$ and $P_5 = 8\,5$, each in its own color.
:::

## Whitney's theorem

::: theorem thm:kcon-whitney-two-connected (Whitney's theorem on 2-connected graphs) {lean="none: Mathlib has no vertex connectivity and no ear decompositions; the proof is long"}
For a graph $G$ with at least three vertices, the following are equivalent:

1. $G$ is 2-connected;
2. every two vertices of $G$ lie on a common cycle;
3. $G$ has an ear decomposition.
:::

::: proof
(2) implies (1). Suppose $G - v$ is disconnected, with $x$ and $y$ in different components. A cycle through $x$ and $y$ is two paths from $x$ to $y$ that share only their ends, and one of them avoids $v$. This contradicts the choice of $x$ and $y$. Also $G$ is connected, so $G$ is 2-connected.

(1) implies (2). Let $x \ne y$, and use induction on the distance $d(x, y)$. If $d(x, y) = 1$, then $G - xy$ is connected by @thm:kcon-whitney-inequality, since $\kappa'(G) \ge \kappa(G) \ge 2$. A path from $x$ to $y$ in $G - xy$ and the edge $xy$ form a cycle. If $d(x, y) \ge 2$, let $w$ be the vertex before $y$ on a shortest path from $x$ to $y$. Then $d(x, w) = d(x, y) - 1$, so by induction there is a cycle $C$ through $x$ and $w$, the union of two paths $P$ and $Q$ from $x$ to $w$. If $y \in C$ we are done. Otherwise, since $G - w$ is connected, it has a path $R$ from $x$ to $y$. Let $z$ be the last vertex of $R$ on $C$; it is not $w$, so we may take it on $P$. Then $P$ from $x$ to $z$ followed by $R$ from $z$ to $y$, and $Q$ followed by the edge $wy$, are two paths from $x$ to $y$ that share only their ends. Together they form a cycle through $x$ and $y$.

(3) implies (1). A cycle is 2-connected. Let $H$ be 2-connected and $P$ an ear of $H$ with ends $a \ne b$; we show that $H \cup P$ is 2-connected. If $v$ is an inner vertex of $P$, then $(H \cup P) - v$ is $H$ with two paths hanging at $a$ and $b$. If $v \in H$, then $H - v$ is connected, and the inner vertices of $P$ hang at $a$ or at $b$, one of which is not $v$. So no vertex disconnects $H \cup P$, and induction on the ears gives (1).

(1) implies (3). A 2-connected graph has a cycle by (2). Among the subgraphs of $G$ with an ear decomposition, take a largest one, $H$. Each edge of $G$ between two vertices of $H$ is in $H$, since otherwise it is an ear of length 1. Suppose $V(H) \ne V(G)$. As $G$ is connected, it has an edge $uv$ with $u \in H$ and $v \notin H$. The graph $G - u$ is connected, so it has a path from $v$ to $H - u$; take the part up to its first vertex $w$ in $H$. With the edge $uv$ in front, this is an ear of $H$ from $u$ to $w$. This contradicts the choice of $H$. So $V(H) = V(G)$ and then $H = G$.
:::

The proof of (1) implies (3) shows that any cycle can start the decomposition. Closed ears do the same work for edges, by @exr:kcon-closed-ears.

::: theorem thm:kcon-closed-ears (Closed ears) {lean="none: Mathlib has no ear decompositions; the proof is long"}
A graph with at least two vertices is 2-edge-connected if and only if it has a closed-ear decomposition.
:::

## Ears from a depth-first tree

A depth-first search gives an ear decomposition in linear time. Each back edge goes from its upper end $v$ down to its lower end $w$. For each back edge, in the order of the search at $v$, the algorithm goes down to $w$ and climbs the tree until it reaches a marked vertex. The path traced is a [chain]{.idx}.

::: algorithm alg:kcon-ears (Ears by chains)
1. run depth-first search; let $v_1, \dots, v_n$ be the vertices in the order of the search
2. for $v = v_1, \dots, v_n$, and for each back edge from $v$ down to some $w$:
3. $\quad$ mark $v$ and start the chain $v, w$
4. $\quad$ while the last vertex $x$ of the chain is not marked: mark $x$ and add $\mathrm{parent}(x)$ to the chain
5. $\quad$ output the chain
:::

```go file=examples/D3/connectivity/connectivity.go region=ears
visited := make([]bool, n)
for _, v := range order {
    for _, w := range g.Neighbors(v) {
        if pre[w] < pre[v] || parent[w] == v {
            continue // only the back edges from v down to a descendant w
        }
        visited[v] = true
        ear := []int{v, w}
        for x := w; !visited[x]; x = parent[x] { // climb the tree to a visited vertex
            visited[x] = true
            ear = append(ear, parent[x])
        }
        ears = append(ears, ear)
    }
}
```

::: proposition prop:kcon-chains (The chains are an ear decomposition) {lean="none: a statement about the output of the chain algorithm, and Mathlib has no model of it"}
If $G$ is 2-connected, the chains of @alg:kcon-ears, in the order of output, are an ear decomposition of $G$. The first chain is a cycle through the root, and each later chain is an ear.
:::

::: proof
Let $r$ be the root. Since $G - r$ is connected, $r$ has one child, and since $r$ has degree at least 2, a back edge goes from $r$ down to some $w$. The first chain climbs from $w$ through unmarked vertices to $r$, so it is a cycle. Each later chain begins at a marked vertex and ends at the first marked vertex of its climb, and its inner vertices are new. It remains to show that its two ends differ, and that the chains use every edge.

Consider a vertex $x \ne r$. A chain that starts at $u$ climbs from a descendant of $u$ and stops at $u$ or below. So only the chains that start at a proper ancestor of $x$, at $x$ or below $x$ meet the descendants of $x$. The tree edge from $x$ to its parent is not a bridge, so a back edge goes from a proper ancestor of $x$ down into the descendants of $x$ (Section 2). Its chain comes before the chains that start at $x$ or below, as the search reaches the ancestors first. So the first chain that meets the descendants of $x$ starts at a proper ancestor of $x$, finds the descendants unmarked, and climbs through $x$ to its parent. Thus each vertex is marked before its own chains start, each tree edge lies in a chain, and so does each back edge, since it starts one.

Now let a later chain $C'$ start at $v$ and go down to $w$, and let $c$ be the child of $v$ whose descendants contain $w$. If $v = r$, the first chain marked $c$. If $v \ne r$, then $\mathrm{low}(c) < \mathrm{pre}(v)$ by @prop:kcon-lowpoint, as $v$ is not a cut vertex. So a back edge goes from a proper ancestor of $v$ into the descendants of $c$, and as above a chain that starts above $v$ marks $c$ before the chains at $v$. In both cases the climb of $C'$ stops at $c$ or below, so the two ends of $C'$ differ.
:::

For the Petersen graph the function `Ears` returns another decomposition with six paths, and its test checks the output on 500 random 2-connected graphs. If $G$ is not 2-connected, some chain after the first is a cycle or some edge stays outside the chains. J. M. Schmidt made this a test of 2-connectivity in linear time.

::: check chk:kcon-ears
1. How many ears has an ear decomposition of $K_4$? Write one down.
2. Why is the graph that two triangles form when they share a vertex not 2-connected? Which closed-ear decomposition does it have?
3. Which inner vertices of the ears in @fig:kcon-ears have degree 2 in $P_0 \cup \dots \cup P_3$?
:::
