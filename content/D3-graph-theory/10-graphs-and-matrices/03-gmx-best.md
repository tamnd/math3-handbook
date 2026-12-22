---
title: Arborescences and Euler circuits
---

Chapter 9 built de Bruijn sequences from Euler circuits, and it promised a count. The count comes from a directed matrix-tree theorem and a bijection between Euler circuits and trees directed to a root.

In this section a directed graph $D$ may have loops and several arcs with the same tail and head. The arcs are distinct objects, even when they join the same two vertices.

## Arborescences

::: definition def:gmx-arborescence (Arborescence)
Let $r$ be a vertex of a directed graph $D$. An **arborescence** of $D$ converging to $r$ is a set $T$ of arcs of $D$ with no directed cycle. Each vertex $v \ne r$ is the tail of exactly one arc of $T$, and $r$ is the tail of none. We write $\tau_r(D)$ for the number of these sets.
:::

::: lean def:gmx-arborescence
:::

From each vertex $v \ne r$, the arcs of $T$ give a directed path without repeated vertices, so it ends at $r$. So $T$ is a spanning tree of the underlying graph, with each arc directed toward $r$. A loop is a directed cycle, so it never lies in $T$.

The out-degree Laplacian of $D$ is $L^{+} = D^{+} - A$. Here $A$ counts the arcs from $i$ to $j$ for $i \ne j$, and $D^{+}$ is the diagonal matrix of the out-degrees, both without the loops. Each row of $L^{+}$ sums to 0, but $L^{+}$ need not be symmetric. Let $L^{+}_r$ be $L^{+}$ with the row and the column of $r$ deleted.

::: theorem thm:gmx-directed-matrix-tree (The matrix-tree theorem for directed graphs) {lean="none: the matrix-tree theorem for directed graphs is not in Mathlib; the proof is long"}
For each vertex $r$ of a directed graph $D$, $\tau_r(D) = \det L^{+}_r$.
:::

::: proof
Drop the loops; they change neither side. Let the arcs be $e_1, \dots, e_m$. Define two $m \times n$ matrices. The matrix $S$ has the entry 1 at the tail of each arc and 0 elsewhere. The matrix $B$ has 1 at the tail and $-1$ at the head. The entry $(u, v)$ of $S^{\mathsf T}B$ is the sum of $B_{ev}$ over the arcs $e$ out of $u$. For $v = u$ this is the out-degree of $u$, and for $v \ne u$ it is minus the number of arcs from $u$ to $v$. So $L^{+} = S^{\mathsf T}B$.

Let $S_r$ and $B_r$ be $S$ and $B$ without the column of $r$. Then $L^{+}_r = S_r^{\mathsf T}B_r$, and @thm:gmx-cauchy-binet gives
$$ \det L^{+}_r = \sum_{F} \det S_r[F] \det B_r[F] , $$
over the sets $F$ of $n - 1$ arcs, with the rows of $F$ in the same order in both matrices. A new order of the rows changes both signs together, so we may choose the order. Each row of $S_r[F]$ has at most one 1, and it is a zero row for an arc out of $r$. So $\det S_r[F] \ne 0$ only if each vertex $v \ne r$ is the tail of exactly one arc $h_v$ of $F$, and $r$ is the tail of none. Order the row of $h_v$ as the row of $v$. Then $S_r[F] = I$.

Now $B_r[F]$ has the entry 1 at $(v, v)$ and $-1$ at $(v, w)$ when $h_v$ goes from $v$ to a vertex $w \ne r$. If the arcs $h_v$ contain a directed cycle, the rows of its vertices add up to the zero vector, so $\det B_r[F] = 0$. If they contain no cycle, then $F$ is an arborescence. Order the vertices so that each $v$ comes after the head of $h_v$, for example by the length of the path to $r$. Then $B_r[F]$ is triangular with 1 on its diagonal, and its determinant is 1.
:::

For an undirected graph, replace each edge by two opposite arcs. Then $L^{+} = L$, and an arborescence converging to $r$ is a spanning tree with its edges directed toward $r$. So @thm:gmx-matrix-tree is a special case. @fig:gmx-arborescence gives an example.

::: figure fig:gmx-arborescence {fig=d3-gmx-arborescence width=0.8}
Left: a directed graph on $r, 1, 2, 3$ and its matrix $L^{+}_r$, with the rows and columns $1, 2, 3$. The determinant is $2 \cdot 3 = 6$. Right: the six arborescences converging to $r$. Each vertex $v \ne r$ has two arcs out, which gives eight choices; the two choices that use both $1 \to 2$ and $2 \to 1$ contain a cycle.
:::

## The BEST theorem

Let $D$ be a directed graph whose underlying graph is connected, with $\deg^{+}(v) = \deg^{-}(v)$ at each vertex, as in @thm:dig-euler-directed. Here a loop counts in both degrees. We count the Euler circuits of $D$ as cyclic sequences of arcs. So two circuits are the same if one is a rotation of the other. Let $\operatorname{ec}(D)$ be their number. The **BEST theorem** is named after N. G. de Bruijn, T. van Aardenne-Ehrenfest, C. A. B. Smith and W. T. Tutte [@vanaardenne1951; @smith1941].

::: theorem thm:gmx-best (The BEST theorem) {lean="none: the BEST theorem is not in Mathlib, and it needs Euler circuits of directed graphs"}
Let $D$ be a directed graph as above. Then for each vertex $r$,
$$ \operatorname{ec}(D) = \tau_r(D) \prod_{v} \big(\deg^{+}(v) - 1\big)! . $$ {#eq:gmx-best}
:::

::: proof
Fix an arc $e_0$ out of $r$. Each Euler circuit has exactly one rotation that starts with $e_0$, so we count the Euler circuits $W$ that start with $e_0$ and end at $r$. For each $v \ne r$ let $\ell_v$ be the last arc out of $v$ in $W$.

The arcs $\ell_v$ form an arborescence $T$ converging to $r$. Suppose that $\ell_v$ goes from $v$ to $w$, with $w \ne r$. After $\ell_v$ the circuit is at $w$, and since it ends at $r$ it leaves $w$ again later. So the last exit from $w$ comes after the last exit from $v$. The same argument shows that $\ell_v$ is not a loop. Along the arcs of $T$, the times of the last exits increase, so $T$ has no directed cycle.

Now record, for each vertex, the order in which $W$ uses its other arcs out. At $r$ these are the $\deg^{+}(r) - 1$ arcs other than $e_0$, and at $v \ne r$ the arcs other than $\ell_v$. This gives $\prod_v (\deg^{+}(v) - 1)!$ choices. We show that $T$ and the orders determine $W$, and that every $T$ and every choice of orders come from some $W$.

Given $T$ and the orders, start with $e_0$, and at each vertex leave by the next unused arc in its order, with $\ell_v$ after all the others. This is the only walk with these data, so $W$ is determined. When the walk enters a vertex $v \ne r$, it has used more arcs into $v$ than out of $v$, so an arc out of $v$ is unused. So the walk stops at $r$, with all the arcs out of $r$ used. Suppose an arc out of some $u$ is unused. Then $u \ne r$, and the arc $\ell_u$, which comes last, is unused. Its head $w$ has an unused arc in. If $w \ne r$, the walk entered and left $w$ equally often, so $w$ also has an unused arc out, and $\ell_w$ is unused. Follow $T$ in this way to $r$. Then $r$ has an unused arc in, although the walk entered $r$ as often as it left, $\deg^{+}(r) = \deg^{-}(r)$ times. This is a contradiction. So the walk is an Euler circuit, its last exits are the arcs of $T$, and its orders are the given orders.
:::

@fig:gmx-best runs the proof backwards on a small graph.

::: figure fig:gmx-best {fig=d3-gmx-best width=0.75}
The complete directed graph on $1, 2, 3$, with both arcs between each two vertices. Left: the arborescence $T = \{2 \to 1, 3 \to 1\}$ in color and the first arc $e_0 = 1 \to 2$. Right: the Euler circuit $1, 2, 3, 2, 1, 3, 1$ that it gives, with the arcs numbered in order. Here $\tau_1 = 3$ and every out-degree is 2, so $\operatorname{ec} = 3$.
:::

## Counting de Bruijn sequences

An Euler circuit of the de Bruijn graph $B(k, n)$ of @def:dig-de-bruijn-graph gives a de Bruijn sequence, and each sequence comes from exactly one circuit. So the number of de Bruijn sequences, up to rotation, is $\operatorname{ec}(B(k, n))$.

::: proposition prop:gmx-de-bruijn-count (The number of de Bruijn sequences) {lean="none: rests on the BEST theorem"}
For $k \ge 2$ and $n \ge 2$ there are exactly $(k!)^{k^{n-1}}/k^n$ de Bruijn sequences for $k$ and $n$, up to rotation.
:::

::: proof
Let $N = k^{n-1}$ be the number of vertices and $A$ the adjacency matrix of $B(k, n)$, with the loops counted on the diagonal. From each word to each word there is exactly one walk of length $n - 1$: it adds the letters of the second word one at a time. So $A^{n-1} = J$. Each row of $A$ sums to $k$, so $AJ = kJ$. Then $A^{n-1}(A - kI) = AJ - kJ = 0$, and each eigenvalue of $A$ is 0 or $k$. The trace of $A$ is the number of loops, which is $k$. So $k$ is an eigenvalue once, 0 is one $N - 1$ times, and $\det(xI - A) = x^{N-1}(x - k)$.

Every out-degree is $k$, so $L^{+} = kI - A$ and $\det(xI - L^{+}) = x(x - k)^{N-1}$. By @prop:eig-charpoly-coefficients the coefficient of $x$ is $(-1)^{N-1}$ times the sum of the principal minors of size $N - 1$, which are the numbers $\det L^{+}_r = \tau_r$. So $\sum_r \tau_r = k^{N-1}$. By @thm:gmx-best, $\tau_r$ is $\operatorname{ec}$ divided by a product that does not depend on $r$, so all the $\tau_r$ are equal, and $\tau_r = k^{N-1}/N = k^{N-n}$. Then
$$ \operatorname{ec}(B(k, n)) = k^{N-n} \big((k-1)!\big)^{N} = \frac{(k!)^{N}}{k^n} . $$
:::

For $k = 2$ this is $2^{2^{n-1} - n}$, the count of de Bruijn in Chapter 9. For $k = 2$ and $n = 3$ it gives 2, and for $k = 3$ and $n = 2$ it gives 24. The function `EulerCircuits` in `examples/D3/spectral` computes the right side of @eq:gmx-best. The tests compare it with a search over all circuits, and with the formula for seven pairs $(k, n)$.

::: check chk:gmx-best
1. Find $\tau_r$ for the directed cycle on $n$ vertices, and check @eq:gmx-best for it.
2. Two loops at one vertex form a directed graph. Count its Euler circuits with @eq:gmx-best.
3. A directed graph has two arcs from 1 to 2 and two arcs from 2 to 1. Find $\tau_1$ and $\operatorname{ec}$, and list the circuits.
:::
