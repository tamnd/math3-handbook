---
title: Walks and parity
---

The handshake lemma is a statement about parity, and parity runs through many graph problems. Euler's theorem from D1 is the first example: a connected graph has a closed walk that uses each edge exactly once if and only if every degree is even (@thm:euler-trail). The proof walks along unused edges until it is stuck, and the even degrees say where it can get stuck. This section uses the same walk to label edges, and then splits a graph into two parts with even degrees.

## Labels along a walk

::: proposition prop:ogr-imo1991 (IMO 1991, Problem 4)
Let $G$ be a connected graph with $k$ edges. Then the edges can be labelled $1, 2, \dots, k$ so that at each vertex that lies on two or more edges, the [[greatest-common-divisor|greatest common divisor]] of the labels at that vertex is 1.
:::

Two consecutive integers $j$ and $j + 1$ have greatest common divisor 1, since a common divisor divides their difference 1. So it is enough to give each vertex of degree at least 2 two consecutive labels, or the label 1. A walk does this: a vertex in the middle of a walk gets the labels of the edge that enters it and of the edge that leaves it.

::: proof
Pick a vertex $v_0$ and walk from it along edges not yet labelled. Label the edges $1, 2, 3, \dots$ in the order of the walk, and stop when the current vertex has no unlabelled edge. If unlabelled edges remain, then some vertex that is already on a labelled edge has an unlabelled edge, because $G$ is connected. Start a new walk there, and continue the labels where the last walk stopped. Repeat until every edge has a label.

Each walk after the first starts at a vertex that is already on a labelled edge. So the first time a vertex $u \ne v_0$ gets a label, an edge with some label $j$ enters $u$ in the middle of a walk. At that moment exactly one edge at $u$ has a label. If $\deg(u) \ge 2$, the walk is not stuck at $u$, and it leaves $u$ along an edge with the label $j + 1$. So $u$ has the labels $j$ and $j + 1$, and their greatest common divisor is 1. The vertex $v_0$ has the label 1.
:::

@fig:ogr-labels runs the proof on a graph with ten edges.

::: figure fig:ogr-labels {fig=d11-ogr-labels}
A graph with 7 vertices and 10 edges, labelled by the walks in the proof. The first walk starts at $v_0$, uses the labels 1 to 5 (in colour), and stops at a vertex where every edge has a label. The second walk starts at $v_0$ again and uses the labels 6 to 9, and the third walk uses the label 10. Each vertex other than $v_0$ has two consecutive labels.
:::

## Two parts with even degrees

The next theorem is older than the olympiad, and its proof is a careful induction. For a set $A$ of vertices, the subgraph induced by $A$ has the vertices of $A$ and the edges of $G$ with both ends in $A$ (an [[induced-subgraph|induced subgraph]]). Write $N(v)$ for the set of neighbours of $v$.

::: theorem thm:ogr-gallai-even (Gallai)
The vertices of every graph can be split into two sets $A$ and $B$ so that in the subgraph induced by $A$, and in the subgraph induced by $B$, every degree is even.
:::

One of the two sets may be empty. If every degree of $G$ is even, then $A = V$ and $B = \varnothing$ work. The induction removes a vertex of odd degree, and changes the graph near it so that the parity works out.

::: proof
We use induction on the number $n$ of vertices. For $n = 0$ there is nothing to prove. Let $n \ge 1$. If every degree is even, take $A = V$ and $B = \varnothing$. Otherwise let $v$ be a vertex of odd degree.

Build a graph $G'$ on the other $n - 1$ vertices. Two vertices that are both in $N(v)$ are joined in $G'$ exactly when they are not joined in $G$. Every other pair is joined in $G'$ exactly when it is joined in $G$. By the induction hypothesis, the vertices of $G'$ split into $A'$ and $B'$ with all degrees even in the subgraphs of $G'$ that they induce.

Let $a = \lvert N(v) \cap A' \rvert$ and $b = \lvert N(v) \cap B' \rvert$. Then $a + b = \deg(v)$ is odd, so exactly one of $a$ and $b$ is even. Suppose $a$ is even; the other case is the same with the names changed. Put $A = A' \cup \{v\}$ and $B = B'$. We check each vertex in $G$.

The vertex $v$ has $a$ neighbours in $A$, an even number. A vertex $u \notin N(v)$ has the same edges to the other vertices of its set in $G$ as in $G'$, and it is not joined to $v$. So its degree is still even.

Now let $u \in N(v) \cap A'$. In $A'$, the vertex $u$ has $a - 1$ other vertices of $N(v)$. Say $u$ is joined to $x$ of them in $G$, so to $a - 1 - x$ of them in $G'$. All other edges of $u$ inside $A'$ are the same in both graphs. In $G$, the vertex $u$ also has the edge to $v \in A$. So the degree of $u$ inside $A$ in $G$ equals its degree inside $A'$ in $G'$, changed by
$$ x - (a - 1 - x) + 1 = 2x - a + 2 , $$
which is even because $a$ is even. Last, let $u \in N(v) \cap B'$. The same count, with $b - 1$ in place of $a - 1$ and no edge to $v$ in $B$, gives the change $x - (b - 1 - x) = 2x - b + 1$. This is even because $b$ is odd. So all degrees inside $A$ and inside $B$ are even.
:::

@fig:ogr-even-split shows such a split. The proof gives a way to compute it, by removing vertices of odd degree one at a time.

::: figure fig:ogr-even-split {fig=d11-ogr-even-split}
A graph on 8 vertices with degrees $4, 3, 3, 5, 3, 2, 3, 5$, split by the induction of @thm:ogr-gallai-even. The four vertices on the left induce a cycle, and so do the four vertices on the right, so every degree inside a set is 2. The dashed grey edges go between the two sets, and they do not count.
:::

T. Gallai proved this theorem in the 1960s, and it is an exercise in the book of Lovász [@lovasz1993]. A short trick turns the theorem into a split in which all degrees inside $A$ are even and all degrees inside $B$ are odd (@exr:ogr-gallai-odd).

::: check chk:ogr-parity
1. Label the edges of the path with 3 edges by the method of @prop:ogr-imo1991, with the first walk starting at one end. Then label them again, with the first walk starting at a vertex of degree 2. Check the condition both times.
2. Split the vertices of the triangle $K_3$ as in @thm:ogr-gallai-even. Do the same for the path with 3 vertices.
3. In the proof of @thm:ogr-gallai-even, the vertex $v$ has degree 3, and $a = 1$, $b = 2$. In which set does $v$ go?
4. Why can $v$ not be chosen with even degree in the step of the proof?
:::
