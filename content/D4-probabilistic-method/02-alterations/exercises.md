---
title: Exercises
---

::: exercise exr:altr-ramsey-k6 {level=1}
For $k = 6$, compute $n - \binom{n}{6} 2^{-14}$ for $n = 17, \dots, 22$, and find the $n$ that makes it largest. Which lower bound for $R(6, 6)$ does @thm:altr-ramsey-deletion give? Compare it with the largest $n$ for which $\binom{n}{6} 2^{-14} < 1$, and with Erdős's bound $2^{k/2}$.
:::

::: exercise exr:altr-dominating-cubic {level=1}
Compute the bound of @thm:altr-dominating for graphs with minimum degree $\delta = 3$, as a part of $n$. Apply it to the Petersen graph, and compare it with the lower bound $n / (\Delta + 1)$. Find a dominating set of the Petersen graph with 3 vertices.
:::

::: exercise exr:altr-crossing-k6 {level=1}
Compute the bound $m - 3n + 6$ of @prop:altr-crossing-euler for $K_6$ and for $K_7$. Use @fig:altr-crossing to find $\operatorname{cr}(K_6)$. For $K_7$, compare the bound with Hill's count $H(7)$.
:::

::: exercise exr:altr-codes-15 {level=1}
For $n = 15$ and $d = 5$, compute $V(15, 4)$, the bound of @thm:altr-codes, the greedy bound $2^{15} / V(15, 4)$ and the Hamming bound.
:::

::: exercise exr:altr-independent-p {level=2}
Let $G$ have $n$ vertices and $m \ge n/2$ edges.

1. Redo the proof of @thm:altr-independent with $p$ free, and show that $\alpha(G) \ge np - mp^2$ for each $p \in [0, 1]$.
2. Show that the best $p$ gives $\alpha(G) \ge n^2 / (4m)$, which is the bound of the theorem.
3. Why does the proof need $m \ge n/2$?
:::

::: exercise exr:altr-hypergraph-independent {level=2}
A 3-uniform hypergraph $H$ has $n$ vertices and $m \ge n/3$ edges, each a set of 3 vertices. A set of vertices is independent if it contains no edge. Prove, by a random set and the deletion of one vertex from each edge inside it, that $H$ has an independent set with at least
$$ \frac{2}{3} \, n \sqrt{\frac{n}{3m}} $$
vertices.
:::

::: exercise exr:altr-short-cycles-count {level=2}
1. Show that the mean number of copies of $K_4$ in $G(n, p)$ is $\binom{n}{4} p^6$.
2. Show that the mean number of cycles of length $\ell$ through the vertex 1 in $G(n, p)$ is $(n - 1)^{\underline{\ell - 1}} \, p^\ell / 2$.
3. Sum the answer of part 2 over all $n$ vertices, and explain why the result is $\ell$ times @eq:altr-cycles-mean.
:::

::: exercise exr:altr-greedy-steps {level=2}
Let $u_t$ be the number of undominated vertices after $t$ steps of @alg:altr-greedy-dominating.

1. Show that the greedy set has at most $t + u_t$ vertices, for each $t \ge 0$.
2. Show that $u_t \le n \bigl( 1 - (\delta + 1)/n \bigr)^t$.
3. For $n = 100$ and $\delta = 9$, find the $t$ that makes $t + 100 \cdot 0.9^t$ least. Compare the result with the bound of @thm:altr-dominating.
:::

::: exercise exr:altr-crossing-bipartite {level=2}
1. By @prop:planar-edge-bound, a connected planar graph with $n \ge 3$ vertices and no triangle has at most $2n - 4$ edges. Show that the same bound holds for each planar graph with $n \ge 3$ vertices and no triangle, connected or not.
2. Prove, as in @prop:altr-crossing-euler, that $\operatorname{cr}(G) \ge m - 2n + 4$ for each graph with $n \ge 3$ vertices and no triangle.
3. Deduce $\operatorname{cr}(K_{3,3}) \ge 1$ and $\operatorname{cr}(K_{4,4}) \ge 4$.
:::

::: exercise exr:altr-rich-lines {level=2}
Let $P$ be a set of $n$ points in the plane, and let $r \ge 2$. Use @thm:altr-szemeredi-trotter to show that the number of lines that hold at least $r$ points of $P$ is at most
$$ \frac{4096 \, n^2}{r^3} + \frac{16 n}{r} . $$
:::

::: exercise exr:altr-dominating-exact {level=3}
Let $G$ have $n$ vertices and minimum degree $\delta \ge 1$.

1. Show, as in the proof of @thm:altr-dominating, that $\gamma(G) \le np + n (1 - p)^{\delta + 1}$ for each $p \in [0, 1]$, without the step $1 - p \le e^{-p}$.
2. Find the $p$ that makes the right side least, and show that the least value is
$$ n \left( 1 - \frac{\delta}{\delta + 1} (\delta + 1)^{-1/\delta} \right) . $$
3. Compare it with @eq:altr-dominating for $\delta = 3$.
:::

::: exercise exr:altr-crossing-best-p {level=3}
In the proof of @thm:altr-crossing-lemma, the bound $\operatorname{cr}(G) \ge m/p^2 - 3n/p^3$ holds for each $p \in (0, 1]$. Find the $p$ that makes it largest, and prove that $\operatorname{cr}(G) \ge 4 m^3 / (243 n^2)$ when $m \ge 9n/2$. Compare the constant with $1/64$.
:::

::: exercise exr:altr-unit-circles {level=3}
Let $P$ be a set of $n$ points in the plane.

1. Let $C$ be a set of circles of radius 1. Prove that $I(P, C) \le c \bigl( n^{2/3} \lvert C \rvert^{2/3} + n + \lvert C \rvert \bigr)$ for a constant $c$. Follow the proof of @thm:altr-szemeredi-trotter, with arcs of circles for the edges.
2. Deduce that at most $c' n^{4/3}$ pairs of points of $P$ are at distance 1.
:::

::: exercise exr:altr-r4k {level=3}
Follow the proof of @prop:altr-r3k with copies of $K_4$ in place of triangles, and $p = n^{-1/2}$. Prove that $R(4, k) \ge c (k / \ln k)^2$ for a constant $c > 0$ and all large $k$.
:::

::: exercise exr:altr-ajtai-averaging {level=4 source=ajtai1982}
The first proof of the crossing lemma used no probability [@ajtai1982]. Prove a crossing lemma by an average over sets of a fixed size. Let $G$ have $n$ vertices and $m \ge 4n$ edges, fix a good drawing with $\operatorname{cr}(G)$ crossings, and let $4 \le s \le n$. Average the bound $x_H \ge m_H - 3 n_H$ over all induced subgraphs $H$ with $s$ vertices. Choose $s$ to prove $\operatorname{cr}(G) \ge c \, m^3 / n^2$ for a constant $c > 0$.
:::

::: exercise exr:altr-distinct-distances {level=4 source=szekely1997}
Székely used the crossing lemma for a question of Erdős on distances [@szekely1997]. Let $P$ be a set of $n$ points in the plane, and let $t$ be the number of distinct distances between them. Prove that $t \ge c \, n^{4/5}$ for a constant $c > 0$. Draw the $nt$ circles centered at the points of $P$ with the $t$ distances as radii. Join consecutive points of $P$ on each circle that holds at least 3 of them. Bound the number of edges that join the same pair of points many times.
:::

::: exercise exr:altr-dominating-compute {level=2 compute=true}
Use `Random`, `RandomDominating` and `GreedyDominating` of `examples/D4/deletion`. For $n = 400$ and $q = 0.02, 0.05, 0.1, 0.2$, draw a graph $G(n, q)$, find its minimum degree $\delta$, and compute the bound of @thm:altr-dominating. Run the random method 20 times with $p = \ln(\delta + 1)/(\delta + 1)$, and compare the mean size and the greedy size with the bound. Which method gives smaller sets? Does the mean of the random method stay below the bound?
:::

::: exercise exr:altr-lean-complement {level=2 lean=true}
In Mathlib, a graph is a `SimpleGraph V`, its complement is `Gᶜ`, and `G.IsIndepSet s` says that no two vertices of the set `s` are adjacent in `G`. State and prove in Lean that `s` is an independent set of `G` exactly when it is a clique of `Gᶜ`. Use `SimpleGraph.isClique_compl`. Then explain why @thm:altr-independent gives a clique of $\overline{G}$ with at least $n/(2d)$ vertices.
:::
