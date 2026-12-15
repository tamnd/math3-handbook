---
title: Exercises
---

::: exercise exr:vcol-degeneracy-small {level=1}
Find the degeneracy, the coloring number and the chromatic number of the octahedron $K_{2,2,2}$, of the $3 \times 3$ grid and of $K_{3,5}$.
:::

::: exercise exr:vcol-mycielski-path {level=1}
Let $P_3$ be the path $v_1 v_2 v_3$. Draw $M(P_3)$, count its vertices and edges, and find $\chi(M(P_3))$ and $\omega(M(P_3))$. Find a cycle of length 5 in $M(P_3)$.
:::

::: exercise exr:vcol-poly-small {level=1 compute=true}
Compute by deletion and contraction the chromatic polynomials of $K_4 - e$ and of the [bowtie]{.idx}, two triangles that share one vertex. Check both results with `ChromaticPolynomial` in `examples/D3/coloring`.
:::

::: exercise exr:vcol-petersen-girth {level=2}
1. Describe the Petersen graph by the 2-element subsets of $\{1, \dots, 5\}$, two of them adjacent when they are disjoint. Show that it has no cycle of length 3 or 4, so its girth is 5.
2. Show that a 3-regular graph of girth at least 5 has at least 10 vertices.
:::

::: exercise exr:vcol-edges-bound {level=2}
Use @thm:vcol-szekeres-wilf to show that every graph with $m$ edges has
$$ \chi(G) \le \frac{1}{2} + \sqrt{2m + \frac{1}{4}} . $$
For which graphs does equality hold?
:::

::: exercise exr:vcol-critical-connected {level=2}
Let $G$ be $k$-critical.

1. Show that $G$ is connected.
2. Show that $\chi(G - v) = \chi(G - e) = k - 1$ for every vertex $v$ and every edge $e$.
3. Let $k \ge 4$. Use Brooks's theorem to show that a $(k - 1)$-regular $k$-critical graph is $K_k$.
:::

::: exercise exr:vcol-wheel-polynomial {level=2 compute=true}
Let $W_n$ be the wheel with a rim of $n$ vertices. Show that
$$ P(W_n, k) = k \bigl( (k - 2)^n + (-1)^n (k - 2) \bigr) . $$
Deduce $\chi(W_n)$ for even and for odd $n$. Check the formula for $3 \le n \le 8$ with `ChromaticPolynomial` and the graph `Wheel(n)` of `examples/D1/coloring`.
:::

::: exercise exr:vcol-components {level=2}
1. Show that the chromatic polynomial of a disjoint union is the product of the polynomials of the parts.
2. Let $G$ be connected with $n$ vertices. Show that the coefficient $c_1$ of $k$ in $P(G, k)$ has $(-1)^{n-1} c_1 > 0$.
3. Deduce that the number of components of $G$ is the least $i$ with $c_i \ne 0$.
:::

::: exercise exr:vcol-critical-small {level=2 compute=true}
Use `ChromaticNumber` of `examples/D1/coloring`.

1. Check that $W_5$ and the Moser spindle of @fig:vcol-hajos have $\chi = 4$, and that removing any one edge gives $\chi = 3$.
2. Explain why this test of the edges shows that both graphs are 4-critical.
3. Why is no wheel with an even rim 4-critical?
:::

::: exercise exr:vcol-zykov {level=3}
Prove @thm:vcol-zykov. For the lower bound, take a coloring with $k$ colors, and choose $x_1, x_2, \dots$ in turn so that $x_i$ has a color that $x_1, \dots, x_{i-1}$ do not have.
:::

::: exercise exr:vcol-hajos-critical {level=3}
Let $G_1$ and $G_2$ be $k$-critical with $k \ge 3$. Prove that their Hajós join is $k$-critical.
:::

::: exercise exr:vcol-chordal-polynomial {level=3 compute=true}
Let $v_1, \dots, v_n$ be a perfect elimination order of $G$, and let $d_i$ be the number of neighbours of $v_i$ that come after it.

1. Prove that $P(G, k) = \prod_{i=1}^{n} (k - d_i)$. So the chromatic polynomial of a chordal graph has only integer roots.
2. Compute $P(G, k)$ for the graph of @fig:vcol-chordal, and check it with `ChromaticPolynomial`.
3. Show that $C_4$ is not chordal by its polynomial.
:::

::: exercise exr:vcol-interval-chordal {level=3}
1. Show that in an interval graph, the interval with the leftmost right end is a simplicial vertex. Deduce that interval graphs are chordal.
2. Let $S$ be the tree that comes from the star $K_{1,3}$ when each edge gets one new vertex in its middle. Show that $S$ is chordal and not an interval graph.
:::

::: exercise exr:vcol-brooks-paper {level=4}
R. L. Brooks stated his theorem in the following form [@brooks1941]. Let $G$ be a graph with $\Delta(G) = \Delta \ge 3$ that does not contain $K_{\Delta + 1}$. Prove that $\chi(G) \le \Delta$. Show by an example that the condition $\Delta \ge 3$ is needed.
:::

::: exercise exr:vcol-lovasz-paper {level=4}
Lovász's proof [@lovasz1975] does not need the order by distance. Let $x, y, z$ be as in @lem:vcol-lovasz-triple, and let $T$ be any spanning tree of $G - y - z$ with the root $x$.

1. Show that greedy in the order $y$, $z$, then any order of $G - y - z$ in which each vertex comes before its parent in $T$, uses at most $\Delta$ colors.
2. Show that a 3-connected graph that is not complete can be colored in this way in time $O(n + m)$.
:::

::: exercise exr:vcol-mycielski-critical {level=4 compute=true}
Prove that Mycielski's construction [@mycielski1955] keeps criticality: if $G$ is $k$-critical with $k \ge 2$, then $M(G)$ is $(k + 1)$-critical. Treat the three kinds of edges $v_i v_j$, $u_i v_j$ and $u_i w$ one at a time. Use the program to check that the Grötzsch graph is 4-critical.
:::

::: exercise exr:vcol-erdos-independence {level=4}
Use the proof of @thm:vcol-erdos-girth with $g = 3$, as in Erdős's paper [@erdos1959]. Show that for every $\varepsilon > 0$ and every large $N$, there is a triangle-free graph with $N$ vertices and $\alpha(G) < N^{2/3 + \varepsilon}$.
:::

::: exercise exr:vcol-dirac-small {level=4}
In the spirit of Dirac [@dirac1952b], prove that no $k$-critical graph has exactly $k + 1$ vertices. First show that if $\chi(G) = n - 1$, then $\overline{G}$ is a star together with isolated vertices. Give a 4-critical graph with 6 vertices.
:::
