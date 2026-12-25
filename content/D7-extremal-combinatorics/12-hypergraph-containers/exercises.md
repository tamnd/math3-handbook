---
title: Exercises
---

::: exercise exr:hcon-two-densities {level=1}
Compute $m_2(K_{3,3})$ and $m_2(K_5)$. Do not forget the proper subgraphs. Which powers $n^{-1/m_2(H)}$ belong to these graphs?
:::

::: exercise exr:hcon-four-cycles {level=1}
Let $n \ge 5$. Let $\mathcal{C}_n$ be the 4-uniform hypergraph whose vertices are the pairs in $[n]$ and whose edges are the edge sets of the 4-cycles in $K_n$.

1. How many vertices and edges does it have?
2. Compute $\Delta_1, \Delta_2, \Delta_3$ and $\Delta_4$.
3. What is the largest $r$ that the condition @eq:hcon-condition with $\ell = 1$ allows?
:::

::: exercise exr:hcon-maximal-five {level=1}
Let $G$ be a triangle-free graph on five vertices such that each new edge makes a triangle.

1. Show that $G$ is a 5-cycle or a complete bipartite graph.
2. How many such graphs are there on the vertex set $[5]$?
:::

::: exercise exr:hcon-sum-free-four {level=1}
List all sum-free subsets of $[4]$. Which of them are not contained in a larger one?
:::

::: exercise exr:hcon-path-seven {level=2}
Run @alg:hcon-graph-container with $R = 3$ on the path with the vertices $1, 2, \dots, 7$ in this order.

1. Find $S(I)$ and $A(I)$ for $I = \{2, 5, 7\}$ and for $I = \{1, 3, 7\}$.
2. Make the list of all fingerprints with their sets $A(I)$. How many independent sets belong to each of them?
:::

::: exercise exr:hcon-same-fingerprint {level=2}
Let $G$ be a graph with an order of its vertices, and let $R \ge 0$.

1. Let $I$ be an independent set, $S = S(I)$ and $A = A(I)$ as in @alg:hcon-graph-container. Show that the independent sets with the fingerprint $S$ are exactly the sets $S \cup T$, where $T$ is an independent subset of $A$. Check the numbers in the table of @ex:hcon-cycle with this.
2. We change step 3. If some vertices of largest degree are in $I$, take the first one of these. If not, take the first vertex of largest degree. Now the choice depends on $I$. Show that still two independent sets with the same fingerprint have the same container. (Which vertex does the algorithm take if we give it $S$ in place of $I$?)
:::

::: exercise exr:hcon-regular {level=2}
Let $G$ be a graph with $n$ vertices in which each vertex has degree $d \ge 1$, and let $0 < \varepsilon \le 1$.

1. Show that $2 e(G[U]) \ge d (2 \lvert U \rvert - n)$ for each set $U$ of vertices.
2. Use @alg:hcon-graph-container with $R = (1 + \varepsilon) \frac n2$. Show that each fingerprint has at most $\frac{n}{\varepsilon d}$ elements.
3. Conclude that the number of independent sets of $G$ is at most $2^{(1/2 + \eta(d)) n}$, where $\eta(d)$ does not depend on $n$ or $G$, and $\eta(d) \to 0$ as $d \to \infty$.
4. Let $2d$ divide $n$. Find a graph with at least $2^{n/2}$ independent sets.
:::

::: exercise exr:hcon-few-triangles {level=2}
Let $W$ be a graph on 1000 vertices with at most $10^6$ triangles.

1. Let $W$ have $245\,000$ edges. Show that it becomes bipartite if we delete a suitable set of at most $11\,000$ edges.
2. What is the largest number of edges that $W$ can have by @lem:tstb-far?
3. The graph $K_{1000}$ has $\binom{1000}{3}$ triangles. What part of them is $10^6$?
:::

::: exercise exr:hcon-lower-bound {level=2}
Subgraphs of one fixed graph give the lower bound $F_n(K_3) \ge 2^{\lfloor n^2/4 \rfloor}$. Now we use all graphs that are isomorphic to the Turán graph.

1. For $n \ge 4$ let $A \cup B = [n]$ be a partition with $\lvert A \rvert = \lfloor n/2 \rfloor$. Join each pair of a vertex in $A$ and a vertex in $B$ with probability $\frac12$, independently. Show that the graph is connected with a probability that tends to 1 as $n \to \infty$. (When do two vertices in $A$ have a common neighbor?)
2. Conclude that $F_n(K_3) \ge \big( \frac12 - o(1) \big) \binom{n}{\lfloor n/2 \rfloor} 2^{\lfloor n^2/4 \rfloor}$.
3. Why does this not contradict @thm:hcon-count?
:::

::: exercise exr:hcon-density {level=2}
Let $H$ be a graph with a cycle.

1. Show that $m_2(H) > 1$.
2. Show that $m_2(H) > \frac{e(H)}{v(H)}$, and conclude that $m_2(H) > \frac{e(F)}{v(F)}$ for each subgraph $F$ of $H$ with at least one vertex.
3. What does this say about the density $n^{-1/m_2(H)}$ and the threshold for a copy of $H$ in $G(n, p)$ (@thm:gnp-subgraph-threshold)?
4. For which graphs $H$ with at least one edge and at least three vertices is $m_2(H) < \frac{e(H)}{v(H)}$?
:::

::: exercise exr:hcon-progression-degrees {level=2}
Let $k \ge 3$ and $n \ge 4(k-1)$. Let $\mathcal{P}$ be the $k$-uniform hypergraph with the vertex set $[n]$ whose edges are the arithmetic progressions $\{a, a + d, \dots, a + (k-1) d\} \subseteq [n]$ with $d \ge 1$.

1. Show that $e(\mathcal{P}) \ge \frac{n^2}{4(k-1)}$.
2. Show that $\Delta_1(\mathcal{P}) \le 2n$, and that $\Delta_\ell(\mathcal{P}) \le \binom k2$ for $2 \le \ell \le k$.
3. Let $n \ge 8(k-1)$. Show that the condition @eq:hcon-condition holds for $r = \big\lfloor \frac{n}{8(k-1)} \big\rfloor$ and $b = \big\lceil k^2 n^{1 - 1/(k-1)} \big\rceil$.
:::

::: exercise exr:hcon-count-containers {level=2}
A shorter proof of @thm:hcon-random-turan does not use that $S$ lies in $G(n, p)$. It takes the union bound over all containers, with the probability $\exp \big( {-\frac{\varepsilon^2}{20} p \binom n2} \big)$ for each container. For which $p$ does this proof work? Compare with the theorem.
:::

::: exercise exr:hcon-two-uniform {level=3}
Let $G$ be a graph with $N$ vertices in which each vertex has degree $d \ge 1$. It is a 2-uniform hypergraph.

1. Choose $b$ and $r$ in @lem:hcon-container, with $r$ as large as possible and then $b$ as small as possible. What does the lemma give?
2. Use @alg:hcon-graph-container with $R = \frac34 N$ in place of the lemma. (Part 1 of @exr:hcon-regular helps.) Which bounds do you get for the fingerprint and for the container?
3. What is the main difference between the first round of the lemma for $k = 2$ and @alg:hcon-graph-container? Which part of the proof of the lemma has no counterpart in @sec:hcon-graphs?
:::

::: exercise exr:hcon-k2t {level=3}
Let $t \ge 2$ be fixed. Show that there are at most $2^{C n^{3/2}}$ graphs on $[n]$ without a subgraph $K_{2,t}$, where $C$ depends only on $t$. Follow the proof of @thm:hcon-c4-free with the same names. By @thm:tur-kst we have $d \le c_0 \sqrt m$ with a constant $c_0$ that depends on $t$, and as before only $d > \sqrt m/\log(m+1)$ matters, for large $m$. Let $D = d - 1$.

1. Show that no $t$ members of $I$ have a common neighbor in $F_m$. Show also that $\ell \ge 2$ vertices of $F_m$ have at most $t - 1$ common neighbors.
2. Let $U$ be a set of $u \ge 2tm/D$ vertices of $F_m$, and let $w = \lfloor Du/(2m) \rfloor$. For each $x \in U$ choose $D$ neighbors in $F_m$. For each vertex $z$ let $U_z$ be the set of all $x \in U$ that chose $z$. Cut $U_z$ into blocks with exactly $w$ elements and a rest with fewer than $w$ elements. Show that there are at least $\frac{Du}{2w}$ blocks.
3. Let $\mathcal{H}$ be the $t$-uniform hypergraph on $U$ whose edges are all $t$-element subsets of blocks. Show that $\mathcal{H}$ has at least $\frac{Du}{2t} \binom{w-1}{t-1}$ edges, that $\Delta_1(\mathcal{H}) \le D \binom{w-1}{t-1}$, and that $\Delta_\ell(\mathcal{H}) \le (t-1) \binom{w-\ell}{t-\ell}$ for $\ell \ge 2$.
4. Use @lem:hcon-container with $r = \lfloor \frac{u}{2t} \rfloor$ again and again, until fewer than $2tm/D$ vertices are left. Show that all fingerprints together have at most $m^{1/2 - \gamma}$ elements for a constant $\gamma > 0$ and all large $m$.
5. Finish the proof.
:::

::: exercise exr:hcon-random-progressions {level=3}
Let $0 < \delta \le 1$. This exercise shows that there is a constant $C$ with the following property. If $C n^{-1/2} \le p \le 1$, then with probability tending to 1 a random subset $V_p$ of $[n]$ with density $p$ is such that each part of it with at least $\delta p n$ members contains a progression with three terms. Let $\eta = \frac{\delta}{4}$.

1. By @cor:rmvl-roth there is a number $M$ such that each subset of $[M]$ with at least $\frac{\eta}{4} M$ members contains a progression with three terms. Let $A \subseteq [n]$ have at least $\eta n$ members. For $d \ge 1$ look at all progressions $Q = \{a, a + d, \dots, a + (M-1)d\} \subseteq [n]$. Show that for $d \le \frac{\eta n}{4M}$ at least $\frac{\eta n}{4}$ of them contain at least $\frac \eta4 M$ members of $A$.
2. Conclude that for $n \ge 4M/\eta$ the set $A$ contains at least $c n^2$ progressions with three terms, where $c = \frac{\eta^2}{32 M^3}$.
3. Compute bounds for the degrees of the hypergraph of all progressions with three terms in $[n]$, and use @cor:hcon-iterate.
4. Finish the proof with @lem:hcon-union.
:::

::: exercise exr:hcon-two-colors {level=3}
Show that there is a constant $C$ with the following property. If $C n^{-1/2} \le p \le 1$, then with probability tending to 1 each coloring of the edges of $G(n, p)$ with two colors has a triangle with three edges of one color. Use @thm:hcon-containers for the triangle with $\varepsilon = \frac{1}{1000}$, and let $K$ be its constant.

1. Let $W_1$ and $W_2$ be graphs on $[n]$, each with fewer than $\varepsilon n^3$ triangles, and let $D$ be the set of the pairs in $[n]$ that are in neither of them. Show that $\lvert D \rvert \ge \frac{n^2}{60}$ for all large $n$. (Each coloring of the edges of $K_6$ with two colors has a triangle of one color.)
2. Suppose that there is a coloring of $G(n, p)$ without a triangle of one color. What follows for the fingerprints $S_1$, $S_2$ of the two color classes and for the set $D$ of their containers?
3. Show that the probability of such a coloring is at most
$$ e^{-p n^2/60} \sum_{s \le 2 K n^{3/2}} \binom{\binom n2}{s} (3p)^s , $$
and that this tends to 0 for a suitable $C$.
:::

::: exercise exr:hcon-explicit {level=4 source=baloghmorris2018}
Let $0 < \varepsilon \le 1$. This exercise gives a number $C$ for the triangle in @thm:hcon-random-turan: if $C n^{-1/2} \le p \le 1$, where $C = 3 \cdot 10^9/\varepsilon^4$, then with probability tending to 1 each triangle-free subgraph of $G(n, p)$ has at most $\big( \frac12 + \varepsilon \big) p \binom n2$ edges. Let $N = \binom n2$ and $\varepsilon' = \frac{\varepsilon}{100}$.

1. Use @cor:hcon-iterate for the hypergraph $\mathcal{T}_n$ of @ex:hcon-triangles with $E = \varepsilon' n^3$, $r = \lfloor \varepsilon' n^2 \rfloor$ and $b = \lceil n^{3/2} \rceil$. Show that for large $n$ the fingerprints have at most $K n^{3/2}$ elements, where $K = 100 \cdot 2^{14}/\varepsilon$.
2. Show with @lem:tstb-far that for $n \ge 6/\varepsilon$ each container has at most $\big( \frac12 + \frac \varepsilon4 \big) N$ edges.
3. Let $S$ be a fingerprint with $s$ edges, and let $P_S$ be the probability that $G(n, p)$ contains a triangle-free graph with the fingerprint $S$ and with at least $\big( \frac12 + \varepsilon \big) p N$ edges. Suppose that $s \le \frac{\varepsilon}{4} pN$. Show that $P_S \le p^s e^{-\varepsilon^2 p N/20}$.
4. Let $q = K n^{3/2}$. Show that for $n \ge 2$ and $p \ge C n^{-1/2}$ we have $q \le \lambda p N$ with $\lambda = \frac{\varepsilon^3}{400}$. Then show that $\sum_{s \le q} \binom Ns p^s \le \big( \frac e\lambda \big)^{\lambda p N}$.
5. Finish the proof.
:::

::: exercise exr:hcon-count-sum-free {level=2 compute=true}
Let $s(n)$ be the number of sum-free subsets of $[n]$.

1. Write a program that finds $s(n)$ for $0 \le n \le 24$.
2. Look at $s(n)/2^{n/2}$. How do the values for even $n$ and for odd $n$ behave?
3. Why is $s(n) \ge s(n-1) + 2^{\lfloor n/2 \rfloor}$ for odd $n$?
:::

::: exercise exr:hcon-lean-path {level=2 lean=true}
State and prove in Lean with Mathlib: the path with 5 vertices has exactly 13 independent sets. Use `SimpleGraph.pathGraph` and `SimpleGraph.IsIndepSet`, and let the kernel look at the $2^5 = 32$ subsets of the vertices.
:::

## Talk about it

- A container is allowed to contain a few triangles, and this makes the short list possible. Where else in mathematics does a problem become easier when we allow a small error?
- *Teach it.* Play the game of @fig:hcon-graph-algorithm with a group. One person hides an independent set of the 8-cycle. The others ask about vertices, always about a vertex with the most open neighbors. How many answers "yes" do they need until at most four vertices are open? Then let one person write down only the vertices with the answer "yes", and let another group find the container from them.
- Project: Write a program for @alg:hcon-round, and run it for the triples $\{x, y, x+y\}$ in $[n]$. The proof uses the bound $\delta = 2^{-k(k+1)}$ for the part that is excluded. How large is this part in your runs, and which step of the proof loses the most?
