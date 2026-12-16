---
title: Exercises
---

::: exercise exr:srg-check-parameters {level=1 compute=true}
Decide which of these graphs are strongly regular, and give the parameters of those that are: the cycle $C_6$, the cube $Q_3$, the complete bipartite graph $K_{4,4}$ and the line graph of $K_{3,3}$. Check your answers with `Parameters` in `examples/D3/srg`.
:::

::: exercise exr:srg-degree-two {level=1}
Find all connected strongly regular graphs of degree 2.
:::

::: exercise exr:srg-squares-29 {level=1 compute=true}
List the squares modulo 29, and give the parameters and the eigenvalues of $P(29)$. Check the parameters with a program.
:::

::: exercise exr:srg-rook-line-graph {level=2}
Show that the rook's graph of the $m \times m$ board is the line graph of $K_{m,m}$. Which graph has the line graph $T(m)$?
:::

::: exercise exr:srg-clebsch {level=2 compute=true}
The Clebsch graph has the 16 binary words of length 4 as its vertices, and two words are adjacent when they differ in exactly one place or in all four places.

1. Show that it is strongly regular with the parameters $(16, 5, 0, 2)$.
2. Show that the neighbours of a vertex induce a graph with no edges, and that the 10 vertices at distance 2 induce the Petersen graph.
3. Check both facts with a program.
:::

::: exercise exr:srg-families-spectra {level=2}
1. Show that the rook's graph of the $m \times m$ board has the eigenvalues $2(m - 1)$, $m - 2$ and $-2$, with the multiplicities $1$, $2(m - 1)$ and $(m - 1)^2$.
2. Show that $T(m)$ has the eigenvalues $2(m - 2)$, $m - 4$ and $-2$, with the multiplicities $1$, $m - 1$ and $m(m - 3)/2$.
:::

::: exercise exr:srg-disconnected {level=2}
Let $G$ be strongly regular with the parameters $(n, k, a, c)$.

1. Show that $G$ is connected if and only if $c > 0$, and that then its diameter is 2.
2. Show that if $c = 0$, then $G$ is a disjoint union of copies of $K_{k + 1}$.
3. Show that the complement of $G$ is connected if and only if $c < k$. Describe $G$ when $c = k$.
:::

::: exercise exr:srg-minus-one {level=2}
Let $p$ be a prime with $p \equiv 3 \pmod 4$. Show that $-1$ is not a square modulo $p$. Use Fermat's little theorem (@thm:fermat-little).
:::

::: exercise exr:srg-converse {level=3}
Let $G$ be a connected $k$-regular graph with exactly three distinct eigenvalues. Show that $G$ is strongly regular. Start from the second part of @exr:gmx-three-eigenvalues.
:::

::: exercise exr:srg-paley-tournament {level=3}
Let $p$ be a prime with $p \equiv 3 \pmod 4$. Draw an arc from $x$ to $y$ when $y - x$ is a nonzero square modulo $p$.

1. Show that this gives a tournament in which every vertex has the out-degree $(p - 1)/2$.
2. Show that for each two vertices $x$ and $y$, exactly $(p - 3)/4$ vertices $z$ have arcs from both $x$ and $y$.
:::

::: exercise exr:srg-infinite-friendship {level=3}
Let $G_0 = C_5$. For $i \ge 0$, build $G_{i + 1}$ from $G_i$ as follows: for each pair of vertices of $G_i$ with no common neighbour in $G_i$, add a new vertex adjacent to both. Let $G$ be the union of all the $G_i$. Show that $G$ is an infinite friendship graph that is not a windmill.
:::

::: exercise exr:srg-hs-girth {level=3 compute=true}
Build the Hoffman-Singleton graph from the pentagons and pentagrams of @sec:srg-moore. Check with a program that it has the parameters $(50, 7, 0, 1)$ and the girth 5. Then use the ratio bound @eq:gmx-ratio-bound to show that it has no independent set of more than 15 vertices.
:::

::: exercise exr:srg-hs-paper {level=4}
A. J. Hoffman and R. R. Singleton also studied the Moore graphs of diameter 3 [@hoffmansingleton1960]. Such a graph is $k$-regular, has diameter 3 and girth 7, and has $1 + k + k(k - 1) + k(k - 1)^2$ vertices. Read their proof that the only one is $C_7$, and compare its use of eigenvalues with @thm:srg-hoffman-singleton.
:::

::: exercise exr:srg-bose-paper {level=4}
R. C. Bose introduced the term strongly regular graph [@bose1963]. Find his definition and his form of the parameter relation @eq:srg-relation, and explain how a partial geometry gives a strongly regular graph.
:::

::: exercise exr:srg-huneke-paper {level=4}
C. Huneke gave a proof of the friendship theorem that uses no eigenvalues [@huneke2002]. Let $G$ be a $k$-regular friendship graph with $k \ge 3$, so that $A^2 = (k - 1)I + J$ and $n = k^2 - k + 1$.

1. Let $p$ be a prime that divides $k - 1$. Show that $A^p \equiv J \pmod p$, entry by entry, and deduce $\operatorname{tr} A^p \equiv 1 \pmod p$.
2. Show that the number of closed walks of length $p$ is a multiple of $p$, by rotating each walk.
3. Conclude that $k - 1$ has no prime divisor, and finish the proof.
:::

::: exercise exr:srg-ers-paper {level=4}
P. Erdős, A. Rényi and V. T. Sós stated the friendship theorem in another form [@erdos1966]. If every two vertices of a finite graph are joined by a path of length 2 and the graph has no 4-cycle, then the graph consists of triangles with one common vertex. Show that this form is equivalent to @thm:srg-friendship. Then find the theorem in their paper, and compare their proof with ours.
:::
