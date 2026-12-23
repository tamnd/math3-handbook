---
title: Exercises
---

::: exercise exr:esst-three-densities {level=1}
Find the Turán density of the Petersen graph, of the graph of the cube, and of $K_7$. For each of the three, say for which graphs with density above this number the theorem of Erdős and Stone promises a copy.
:::

::: exercise exr:esst-five {level=1}
The value $\operatorname{ex}(5, K_4^{(3)}) = 7$ says that at least 3 triples must be missing.

1. Show this again by looking at the missing triples only: each of the five sets of 4 vertices must contain one. How many of these sets contain a given triple?
2. Find all sets of 3 missing triples that work. How many are there up to a new naming of the vertices?
:::

::: exercise exr:esst-turan-ten {level=1}
How many edges does Turán's construction have for $n = 10$ with the classes of sizes 4, 3, 3? Compute the density, and explain why a density above $\frac{5}{9}$ does not contradict the conjecture of Turán.
:::

::: exercise exr:esst-partite-density {level=1}
Compute the density of $K^{(3)}(a)$ as a hypergraph on $3a$ vertices for $a = 1, 2, 3, 10$, and the limit for $a \to \infty$. Compare the limit with the Turán density $\pi(K^{(3)}(a))$ for a fixed $a$, and explain the difference.
:::

::: exercise exr:esst-c4-quotient {level=2}
The values of $\operatorname{ex}(n, C_4)$ for $n = 4, \dots, 8$ are $4, 6, 7, 9, 11$.

1. Compute the quotients of @prop:esst-density-exists, and check that they do not increase.
2. For each step from $n$ to $n + 1$ with $4 \le n \le 7$, compare the true value with the bound from @eq:esst-average after rounding down. In which steps is the bound met?
3. Which bound do you get for $\operatorname{ex}(9, C_4)$, and which bound for $\pi(C_4)$? What is $\pi(C_4)$?
:::

::: exercise exr:esst-bipartite {level=2}
Let $H$ be a bipartite graph and let $\delta > 0$.

1. Deduce from @thm:tur-kst that there is an $n_0$ such that every graph on $n \ge n_0$ vertices with at least $\delta n^2$ edges contains $H$.
2. Let $H = C_6$ and $\delta = \frac{1}{10}$. Show that $n_0 = 300$ works.
:::

::: exercise exr:esst-delta-triangle {level=2}
Let $H = K_3$ and $\varepsilon = \frac{1}{10}$ in @thm:esst-supersaturation.

1. Find the least $m \ge 3$ with $\operatorname{ex}(m, K_3) \le (\frac{1}{2} + \frac{\varepsilon}{2}) \binom{m}{2}$.
2. Show that a graph on $n \ge m$ vertices with at least $\frac{3}{5} \binom{n}{2}$ edges has at least $\binom{n}{3}/3300$ triangles by the proof of the theorem.
3. Which bound does @prop:tur-triangle-count give for the same graphs?
:::

::: exercise exr:esst-finite-family {level=2}
Let $\mathcal{F}$ be a finite nonempty family of graphs, each with at least one edge.

1. Prove that $\pi(\mathcal{F}) = \min_{H \in \mathcal{F}} \pi(H)$.
2. Is the same true for an infinite family of graphs?
3. Which inequality holds for families of $k$-uniform hypergraphs with $k \ge 3$, and which step of your proof uses graphs?
:::

::: exercise exr:esst-unequal-parts {level=2}
Let $r \ge 1$ and $\varepsilon > 0$. Prove that there are $c > 0$ and $n_0$ with the following property. Every graph on $n \ge n_0$ vertices with at least $(1 - \frac{1}{r} + \varepsilon) \frac{n^2}{2}$ edges contains a complete multipartite graph with $r + 1$ parts, where $r$ parts have size at least $c \log n$ and the last part has size at least $n^{1/2}$. Then replace the exponent $\frac{1}{2}$ by any fixed $\beta < 1$, where $c$ may depend on $\beta$.
:::

::: exercise exr:esst-inside-edges {level=2}
Let $G$ be the join of a graph $G_A$ on $A$ and a graph $G_B$ on $B$, where $\lvert A \rvert \ge 2$ and $\lvert B \rvert \ge 2$. @sec:esst-opening shows that an octahedron in $G$ uses at least 4 edges inside $A$ and $B$.

1. Prove that $G$ contains an octahedron exactly when $G_A$ or $G_B$ contains $C_4$, or both $G_A$ and $G_B$ contain a path with 3 vertices.
2. Which sets of 4 edges can we add to the Turán graph $T_2(n)$, with $n \ge 8$, such that an octahedron appears?
:::

::: exercise exr:esst-decaen-five {level=2}
Let $\mathcal{G}$ be a $K_5^{(3)}$-free 3-uniform hypergraph on $n \ge 5$ vertices with $e > 0$ edges and $q$ copies of $K_4^{(3)}$.

1. Count the pairs $(Q, Q')$ such that $Q$ is a copy of $K_4^{(3)}$, $Q'$ is a set of 4 vertices that is not a copy, and $\lvert Q \cap Q' \rvert = 3$. Show that there are at least $2(n - 4) q$ pairs, and deduce $q \le \frac{n - 2}{8} e$.
2. Change the lower bound in the proof of @thm:esst-decaen to $\lvert P \rvert \ge (n - 3) e - 4q$.
3. Conclude that $\operatorname{ex}(n, K_5^{(3)}) \le \left( 1 - \frac{n - 4}{6(n - 2)} \right) \binom{n}{3}$ and $\pi(K_5^{(3)}) \le \frac{5}{6}$.
:::

::: exercise exr:esst-linear {level=2}
Let $\mathcal{G}$ be a 3-uniform hypergraph on $n$ vertices in which each pair of vertices lies in at most one edge.

1. Show that $\mathcal{G}$ has at most $\frac{n(n-1)}{6}$ edges, and that the Fano plane meets this bound.
2. So the Fano plane has few edges: 7 of 35 triples. Prove that its Turán density is nevertheless not 0. Do not use the stated value $\frac{3}{4}$.
:::

::: exercise exr:esst-search-six {level=2 compute=true}
Write a program that finds the least number of missing triples of a $K_4^{(3)}$-free hypergraph on 6 vertices, without the bound from averaging. Then list all sets of missing triples of this size. How many are there, and how many up to a new naming of the vertices? Compare them with Turán's construction.
:::

::: exercise exr:esst-lean-density {level=2 lean=true}
Mathlib has the Turán density as `SimpleGraph.turanDensity`, and a form of the theorem of Erdős and Stone with the smallest degree in place of the number of edges: `SimpleGraph.eventually_completeEquipartiteGraph_isContained_of_minDegree`.

1. Let $H$ be a finite graph with a proper coloring with 3 colors, and let $\varepsilon > 0$. Prove in Lean that for all large $n$ each graph on $n$ vertices with smallest degree at least $(\frac{1}{2} + \varepsilon) n$ contains $H$.
2. Let $H$ be a graph with no proper coloring with 2 colors. Prove in Lean that $\pi(H) \ge \frac{1}{2}$.
3. On paper, pass from edges to degrees: show that a graph on $n$ vertices with at least $(\frac{1}{2} + \varepsilon) \binom{n}{2}$ edges has, for large $n$, an induced subgraph on $n' \ge \frac{\sqrt{\varepsilon}}{2} n$ vertices with smallest degree at least $(\frac{1}{2} + \frac{\varepsilon}{4}) n'$. Conclude that $\pi(H) = \frac{1}{2}$ for each graph $H$ with chromatic number 3.
:::

::: exercise exr:esst-random-partite {level=3}
Let $k \ge 2$ and $t \ge 2$. Prove that there is a $c > 0$, which depends on $k$ and $t$, such that for every $n \ge k$ some $k$-uniform hypergraph on $n$ vertices has at least
$$ c \, n^{k - \beta} \quad \text{edges, with } \beta = \frac{k(t-1)}{t^k - 1}, $$
and contains no $K^{(k)}(t)$. Compare the exponent with @thm:esst-erdos-partite for $k = 3$ and $t = 2$.
:::

::: exercise exr:esst-minus-edge {level=3}
Let $K_4^{(3)-}$ be the hypergraph with 4 vertices and 3 edges. Take the vertices $0, 1, 2, 3, 4, \infty$, and the ten triples $\{\infty, i, i+1\}$ and $\{i, i+1, i+3\}$ for $i = 0, \dots, 4$, where the numbers are read modulo 5.

1. Show that each set of 4 vertices contains exactly 2 of the ten triples.
2. Replace each vertex by a class of $6^{j-1}$ vertices, take all triples that correspond to the ten, and repeat the construction inside each class. Show that the result on $6^j$ vertices contains no $K_4^{(3)-}$.
3. Deduce that $\pi(K_4^{(3)-}) \ge \frac{2}{7}$.
:::

::: exercise exr:esst-graph-jumps {level=3}
1. Prove that every $\alpha \in [0, 1)$ is a jump for $k = 2$, and find a constant $c$ for each $\alpha$.
2. Deduce, without chromatic numbers, that the Turán density of each nonempty family of graphs, each with at least one edge, is one of the numbers $1 - \frac{1}{r}$ with $r \ge 1$.
:::

::: exercise exr:esst-larger-tripartite {level=3}
Let $t \ge 2$. Let $G$ be the join of a $K_{t,t}$-free graph on $A$ and a matching on $B$.

1. Prove that $G$ contains no $K_3(t)$.
2. Deduce that there is a $c > 0$, which depends on $t$, such that $\operatorname{ex}(n, K_3(t)) \ge \frac{n^2}{4} + c \, n^{2 - 2/(t+1)}$ for all large $n$.
:::

::: exercise exr:esst-second-construction {level=4 source=kostochka1982}
Kostochka found a large class of hypergraphs that have as many edges as Turán's construction [@kostochka1982]. This exercise gives some of them, with an orientation of the pairs that goes back to Fon-Der-Flaass [@razborov2011].

Let $S$ be a finite list of $m \ge 1$ real numbers, with repetitions allowed, such that $x + y \ne 0$ for all $x, y$ in $S$, also for $x = y$. Take three classes $V_0, V_1, V_2$ of $m$ vertices. In each class give the numbers of $S$ to the vertices. Join each pair of vertices from different classes by one arrow. Let $u \in V_i$ have the number $x$, and let $w \in V_{i+1}$ have the number $y$. The arrow goes from $u$ to $w$ if $x + y < 0$, and from $w$ to $u$ if $x + y > 0$. A triple is an edge if at least two of its pairs have arrows and no vertex of the triple sends arrows to both others.

1. Show that this is Turán's construction if all numbers in $S$ are negative.
2. Show that a $K_4^{(3)}$ has two vertices in each of two classes, and that its arrows form a directed 4-cycle. Deduce that the hypergraph contains no $K_4^{(3)}$.
3. Show that each vertex sends exactly $m$ arrows, and deduce that the number of edges is $\frac{1}{2}(5m^3 - 3m^2)$ for each choice of $S$.
4. Let $m \ge 3$, and let $S$ have the number $1$ once and the number $-2$ exactly $m - 1$ times. Show that the hypergraph is not isomorphic to Turán's construction.
:::

## Talk about it

1. Explain to a friend why a graph with a few more edges than $\frac{n^2}{4}$ has not only a triangle but also an octahedron. Use the words "many copies" and "dense set of triples".
2. For graphs the Turán densities are $0, \frac{1}{2}, \frac{2}{3}, \dots$. What would you try first to find a hypergraph with a Turán density a little above $\frac{2}{9}$? What makes the question hard?
3. A search on 7 vertices proves a statement about all hypergraphs with 1000 vertices. Which step makes this possible, and what does it lose?
4. Small project: take a 3-uniform hypergraph with 3 edges of your choice. Find $\operatorname{ex}(n, \mathcal{H})$ for $n \le 7$ with the program, run the chain of @alg:esst-average, and compare it with a construction that you find by hand.
