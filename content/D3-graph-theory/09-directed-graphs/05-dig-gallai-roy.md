---
title: Paths and colorings
---

Rédei's theorem says that every orientation of $K_n$ has a directed path with $n$ vertices. The number $n$ is the chromatic number of $K_n$, and this is no accident. For a directed graph $D$, let $\ell(D)$ be the largest length of a directed path in $D$, counted in arcs.

## The Gallai-Roy theorem

::: theorem thm:dig-gallai-roy (The Gallai-Roy theorem) {lean="none: the Digraph library of Mathlib has no directed paths; the proof is long"}
For every graph $G$,
$$ \chi(G) = 1 + \min_{D} \ell(D) , $$
where $D$ runs over all orientations of $G$. So every orientation of $G$ has a directed path with $\chi(G)$ vertices, and some orientation has no longer one.
:::

::: proof
First we find an orientation with $\ell(D) \le \chi(G) - 1$. Take a proper coloring of $G$ with the colors $1, \dots, k$, where $k = \chi(G)$, and orient each edge from the smaller color to the larger one. Along a directed path the colors increase, so a path has at most $k$ vertices.

Now let $D$ be any orientation of $G$. We color $G$ with $\ell(D) + 1$ colors. Choose a set $A$ of arcs of $D$ that has no directed cycle and is as large as possible. Let $D_A$ be the directed graph with the arcs in $A$. For a vertex $v$, let $c(v)$ be the number of vertices of a longest directed path in $D_A$ that ends at $v$. A path of $D_A$ is a path of $D$, so $1 \le c(v) \le \ell(D) + 1$.

In $D_A$ every directed walk is a path, since a walk that repeats a vertex contains a directed cycle. Let $uv$ be an arc of $D$, and let $P$ be a longest path of $D_A$ that ends at $u$. If $uv \in A$, then $P$ followed by $v$ is a walk of $D_A$, so it is a path, and $c(v) \ge c(u) + 1$. If $uv \notin A$, then adding $uv$ to $A$ creates a directed cycle, by the choice of $A$. So $D_A$ has a directed path $Q$ from $v$ to $u$. Now a longest path of $D_A$ that ends at $v$, followed by $Q$, is a walk, so it is a path, and $c(u) \ge c(v) + 1$. In both cases $c(u) \ne c(v)$. So $c$ is a proper coloring with at most $\ell(D) + 1$ colors, and $\chi(G) \le \ell(D) + 1$.
:::

B. Roy in 1967 and T. Gallai in 1968 found the theorem independently [@roy1967; @gallai1968]. @fig:dig-gallai-roy shows the easy half on a wheel. For $K_n$ the theorem gives Rédei's theorem once more.

::: corollary cor:dig-redei-again (Rédei's theorem again) {lean="none: rests on the Gallai-Roy theorem"}
Every tournament on $n$ vertices has a Hamiltonian path.
:::

::: proof
A tournament $T$ is an orientation of $K_n$, and $\chi(K_n) = n$. By @thm:dig-gallai-roy, $\ell(T) \ge n - 1$, so $T$ has a directed path with $n$ vertices.
:::

::: figure fig:dig-gallai-roy {fig=d3-dig-gallai-roy width=0.5}
The wheel $W_5$: a hub joined to a 5-cycle. It has $\chi = 4$. The coloring uses the colors 1 to 4, shown by the numbers, and each edge points from the smaller color to the larger one. The thick path $1 \to 2 \to 3 \to 4$ is a longest directed path, with four vertices.
:::

The theorem is a minimax formula, but it gives no fast way to compute $\chi(G)$, because the minimum runs over $2^m$ orientations. The test in `examples/D3/digraph` checks both halves on small graphs. It runs over all orientations, finds $\ell(D)$ for the acyclic ones with `LongestPath`, and compares with $\chi(G)$ from the chromatic polynomial of Chapter 5.

## Acyclic orientations

The orientation from a coloring in the proof is acyclic. Conversely, an acyclic orientation $D$ gives the coloring $c$ of the proof with $A$ the set of all arcs. Chapter 5 stated Stanley's theorem (@thm:vcol-stanley): the number $a(G)$ of acyclic orientations of a graph $G$ on $n$ vertices is $(-1)^n P(G, -1)$. We can now prove it. Recall that $G/e$ merges the two ends of $e$, and keeps one edge where two edges become parallel.

::: proposition prop:dig-acyclic-recursion (Acyclic orientations by deletion and contraction) {lean="none: needs acyclic orientations and edge contraction, which Mathlib does not have"}
For every edge $e$ of a graph $G$, $a(G) = a(G - e) + a(G / e)$.
:::

::: proof
Let $e = uv$, and let $O$ be an acyclic orientation of $G - e$. Adding the arc $uv$ to $O$ creates a directed cycle exactly when $O$ has a directed path from $v$ to $u$. Adding $vu$ creates one exactly when $O$ has a path from $u$ to $v$. Both cannot happen, since the two paths together would form a closed walk in $O$. So $O$ extends to an acyclic orientation of $G$ in one or two ways, and in two ways exactly when $O$ has no directed path between $u$ and $v$ in either direction.

Such an $O$ gives an orientation of $G/e$. Let $w$ be the merged vertex. If $x$ is adjacent to both $u$ and $v$, the two edges become one edge $wx$, and $O$ orients them alike: otherwise $O$ has the path $u \to x \to v$ or $v \to x \to u$. The orientation of $G/e$ is acyclic, since a directed cycle through $w$ would come from a directed path of $O$ between $u$ and $v$, or from a directed cycle of $O$. Conversely, an acyclic orientation of $G/e$ gives back $O$. This $O$ is acyclic and has no directed path between $u$ and $v$, since a directed cycle of $O$ or such a path becomes a closed walk in $G/e$. So the orientations $O$ that extend in two ways correspond to the acyclic orientations of $G/e$, and $a(G) = a(G - e) + a(G/e)$.
:::

Now @thm:vcol-stanley follows by induction on the number of edges. A graph with no edges has one acyclic orientation, and $(-1)^n P(\overline{K_n}, -1) = (-1)^n (-1)^n = 1$. For an edge $e$, @eq:vcol-deletion-contraction gives
$$ (-1)^n P(G, -1) = (-1)^n P(G - e, -1) + (-1)^{n-1} P(G/e, -1) , $$
since $G/e$ has $n - 1$ vertices. By induction the right side is $a(G - e) + a(G/e) = a(G)$. The test of `examples/D3/digraph` counts the acyclic orientations of random small graphs and compares the count with the chromatic polynomial.

::: check chk:dig-gallai-roy
1. Find an orientation of the 5-cycle with $\ell(D) = 2$. Why does no orientation have $\ell(D) = 1$?
2. Count the acyclic orientations of $C_4$ by @thm:vcol-stanley, with $P(C_4, k) = (k - 1)^4 + (k - 1)$.
3. A graph $G$ has an orientation in which every vertex is a source or a sink. What does @thm:dig-gallai-roy say about $G$?
:::
