---
title: Exercises
---

::: exercise exr:szrl-three-densities {level=1}
Let $G$ have the vertices $1, \dots, 8$, and let $i$ and $j$ be adjacent if $i - j$ is congruent to $1$, $-1$ or $4$ modulo 8. Let $A = \{1, 2, 3, 4\}$ and $B = \{5, 6, 7, 8\}$. Find $d(V, V)$, $d(A, B)$ and $d(\{1, 4\}, \{5, 8\})$. For which $\varepsilon$ is the last pair a witness that $(A, B)$ is not $\varepsilon$-regular?
:::

::: exercise exr:szrl-complement {level=1}
1. Let $A$ and $B$ be disjoint, and let $(A, B)$ be $\varepsilon$-regular in $G$. Show that $(A, B)$ is $\varepsilon$-regular in the complement of $G$, with the density $1 - d(A, B)$.
2. Show with a graph on 2 vertices that this is false for the pair $(V, V)$.
:::

::: exercise exr:szrl-single-vertices {level=1}
Let $G$ have $n$ vertices and $m$ edges. Find the energy of the partition into single vertices, and conclude that every partition has an energy of at most $\frac{2m}{n^2}$. Find all three energies for the 4-cycle: one part, its two pairs of opposite vertices, and single vertices.
:::

::: exercise exr:szrl-sparse-pair {level=1}
Let $0 < \varepsilon \le 1$. Show that a pair $(A, B)$ with $d(A, B) \le \varepsilon^3$ is $\varepsilon$-regular. Show the same for $d(A, B) \ge 1 - \varepsilon^3$.
:::

::: exercise exr:szrl-slicing-constants {level=2}
Let $A$ and $B$ be disjoint with $\lvert A \rvert = \lvert B \rvert$, and let $A_0 \subseteq A$ and $B_0 \subseteq B$ have $\rho \lvert A \rvert$ vertices each. Join all vertices of $A_0$ to all vertices of $B_0$. There are no other edges between $A$ and $B$.

1. Let $\varepsilon = \frac{1}{4}$ and $\rho = \frac{1}{8}$. Show that $(A, B)$ is $\varepsilon$-regular.
2. Let $A' \supseteq A_0$ and $B' \supseteq B_0$ contain half of the vertices of $A$ and $B$. Find $d(A', B')$, and show that $(A', B')$ is not $\frac{1}{4}$-regular. Compare this with @lem:szrl-slicing.
3. Let $\varepsilon = s^{-2}$ with an integer $s \ge 2$, and let $\alpha$ be a rational number with $\varepsilon \le \alpha \le 1$. Find an $\varepsilon$-regular pair and parts of it with the share $\alpha$ that are not a $\frac{\varepsilon^{3/2}}{\alpha}$-regular pair. What does this say about the number $\varepsilon'$ in the lemma?
:::

::: exercise exr:szrl-random-pair {level=2}
Let $A$ and $B$ be disjoint sets with $k$ vertices each, and let $0 \le p \le 1$. Join each $a \in A$ to each $b \in B$ with probability $p$, all choices independent. Let $0 < \varepsilon \le 1$.

1. Show that $(A, B)$ is $\varepsilon$-regular with a probability of at least $1 - 2 \cdot 4^k e^{-\varepsilon^4 k^2 / 2}$.
2. Let $\varepsilon = 0.1$. Show that $k = 28\,000$ vertices are enough for a probability of at least $0.99$.
3. Conclude that for all $\varepsilon > 0$ and all large $k$ there is an $\varepsilon$-regular pair with $k$ and $k$ vertices and a density between $p - \varepsilon$ and $p + \varepsilon$.
:::

::: exercise exr:szrl-variance {level=2}
Let $\mathcal{P}$ be a partition of the vertex set of $G$, with $n$ vertices and $m$ edges. Choose vertices $u$ and $v$ independently, each with probability $\frac{1}{n}$. Let $Z_{\mathcal{P}} = d(V_i, V_j)$ if $u \in V_i$ and $v \in V_j$.

1. Show that $\mathbb{E}[Z_{\mathcal{P}}] = d(V, V)$ and $q(\mathcal{P}) = d(V, V)^2 + \operatorname{Var}(Z_{\mathcal{P}})$.
2. Let $\mathcal{Q}$ refine $\mathcal{P}$. Show that $\operatorname{Var}(Z_{\mathcal{Q}}) = \operatorname{Var}(Z_{\mathcal{P}}) + \mathbb{E}\big[ (Z_{\mathcal{Q}} - Z_{\mathcal{P}})^2 \big]$.
3. When is $q(\mathcal{P}) = \frac{2m}{n^2}$? Describe the graph $G$ in this case.
:::

::: exercise exr:szrl-unequal-parts {level=2}
Let $G$ have $n$ vertices, and let $\mathcal{P}$ consist of one part $W$ with $n - k + 1$ vertices and $k - 1$ single vertices, where $2 \le k \le n$.

1. Show that for each $\varepsilon > 0$ at most $2k - 1$ of the $k^2$ ordered pairs of parts are not $\varepsilon$-regular. So for $k \ge \frac{2}{\varepsilon}$ these are at most $\varepsilon k^2$ pairs, for every graph $G$.
2. Let $n \ge 40$ be even, let $G$ consist of two disjoint copies of $K_{n/2}$, and let $k - 1 \le \frac{n}{4}$. Show that $\mathcal{P}$ is not $\frac{1}{3}$-regular in the sense of @def:szrl-regular-partition.
3. Why does @def:szrl-regular-partition use weights, and why does @thm:szrl-equitable not need them?
:::

::: exercise exr:szrl-sparse-graphs {level=2}
Let $0 < \varepsilon \le 1$, and let $G$ have $n$ vertices and $m$ edges.

1. Show that the partition with one part is $\varepsilon$-regular if $2m \le \varepsilon^3 n^2$. Conclude that this holds for all graphs with $m \le n^{1.9}$ and $n \ge \left( \frac{2}{\varepsilon^3} \right)^{10}$.
2. Let $m \le n^{1.9}$, and let $k \le n$ and $\delta > 0$ be fixed. Show that for large $n$ the reduced graph of every equitable partition into $k$ parts has no edge, whatever $\varepsilon$ is.
3. What does the regularity lemma tell us about such a graph?
:::

::: exercise exr:szrl-four-cycles {level=2}
Let $G$ have $n$ vertices and $m$ edges, and let $d = \frac{2m}{n^2}$.

1. Prove $\hom(C_4, G) \ge d^4 n^4$ with the inequality of Cauchy and Schwarz and without eigenvalues.
2. Conclude that $G$ has at least $d^4 n^4 - 2n^3$ labeled 4-cycles. These are the injective maps from the vertices of $C_4$ that take edges to edges.
3. How many 4-cycles must a graph with 100 vertices and 2500 edges have by part 2? How many does $K_{50,50}$ have?
:::

::: exercise exr:szrl-paley-17 {level=2}
1. List the nonzero squares modulo 17. Find the degree and the numbers of common neighbors in the Paley graph $P(17)$, and compute $\hom(C_4, P(17))$ from them.
2. Find the eigenvalues with their multiplicities, and compute the same number from them.
3. Show for each prime $n \equiv 1 \pmod 4$ that $\hom(C_4, P(n)) = \left( \frac{n-1}{2} \right)^4 + \frac{(n-1)(n^2 + 6n + 1)}{16}$.
4. How many triangles does $P(17)$ have? Compare with the number $\frac{1}{6} \cdot \frac{17^3}{8}$ from property (b).
:::

::: exercise exr:szrl-wrong-eigenvalues {level=2}
1. For even $n$ let $G_n$ consist of two disjoint copies of $K_{n/2}$. Show that $2e(G_n) = \frac{1}{2} n^2 + o(n^2)$. Check each of the properties (a), (c), (d) and (e) of @thm:szrl-quasirandom for $p = \frac{1}{2}$ directly.
2. For $n$ divisible by 3 let $T_n$ be the complete 3-partite graph with parts of size $\frac{n}{3}$. Find its eigenvalues. Show that $\lambda_2 = o(n)$, but that the graphs $T_n$ are not quasirandom with the density $\frac{2}{3}$. Which part of (e) fails?
:::

::: exercise exr:szrl-compute-energy {level=2 compute=true}
Use `Hidden`, `Energy` and `Greedy` of `examples/D7/regularity`.

1. Take four hidden groups of 60 vertices, the seed 7, and the probabilities with the rows $(0.8, 0.2, 0.5, 0.1)$, $(0.2, 0.7, 0.1, 0.6)$, $(0.5, 0.1, 0.3, 0.9)$ and $(0.1, 0.6, 0.9, 0.2)$. Start with one part and run six steps of `Greedy` with $\eta = 0.02$. Give the number of parts and the energy after each step. Compare with the energy of the hidden groups.
2. Do the same for one group of 240 vertices with the probability $0.5$ and the seed 7. How can you see from the energies that this graph has no hidden groups?
:::

::: exercise exr:szrl-lean-energy {level=2 lean=true}
In Mathlib, `P : Finpartition (univ : Finset V)` is a partition of a finite type, `P.parts` is the set of its parts, and `G.edgeDensity A B` is $d(A, B)$ as a rational number.

1. Mathlib has its own energy `P.energy G`. Look up its definition and say how it differs from @def:szrl-energy. Prove that it is at most 1.
2. Define the energy of @def:szrl-energy, and prove that it is at most 1 if `V` is nonempty.
:::

::: exercise exr:szrl-several-graphs {level=3}
Let $G_1, \dots, G_r$ be graphs on the same vertex set $V$, for example the $r$ colors in a coloring of the edges of a complete graph. Let $0 < \varepsilon \le 1$.

1. Show that there is a number $M(\varepsilon, r)$, which does not depend on the graphs, and a partition of $V$ into at most $M(\varepsilon, r)$ parts that is $\varepsilon$-regular for each $G_t$. (Add the $r$ energies.)
2. Bound the number of steps. How does it depend on $r$?
3. A student applies @thm:szrl-regularity to each graph and takes the common refinement of the $r$ partitions. Show that this can fail: for all large even $n$ there is a graph with $n$ vertices for which $\{V\}$ is $\frac{1}{4}$-regular, but a partition into pairs of vertices is not. (Take a random graph.)
:::

::: exercise exr:szrl-equitable-refinement {level=3}
Let $0 < \varepsilon \le 1$ and $m_0 \ge 1$. Prove that there is $M = M(\varepsilon, m_0)$ with the following property. Let $G$ be a graph with $n \ge M$ vertices, and let $\mathcal{A}$ be a partition of $V$ with at most $m_0$ parts. Then there is an equitable partition with $k \le M$ parts such that at most $\varepsilon k^2$ ordered pairs of parts are not $\varepsilon$-regular, and all but at most $\varepsilon k$ of its parts lie inside parts of $\mathcal{A}$.

1. Find an equitable partition with exactly $k_0 = m_0 \lceil \frac{1}{\varepsilon} \rceil$ parts of which fewer than $m_0$ do not lie inside parts of $\mathcal{A}$.
2. In each step of the proof of @thm:szrl-equitable replace $\mathcal{Q}$ by its common refinement with $\mathcal{A}$. What happens to the energy and to the number of parts?
3. Choose the numbers $k_s$ and finish the proof.
:::

::: exercise exr:szrl-half-graph-count {level=3}
Let $H_n$ be the half graph.

1. Let $k \ge 1$ and $n \ge 8k$. Show that every equitable partition of the $2n$ vertices of $H_n$ into $k$ parts has more than $\frac{k}{9}$ ordered pairs that are not $\frac{1}{16}$-regular. (Use the sets $I$ and $J$ of the proof of @prop:szrl-half-graph. How many numbers $x$ can belong to the same pair $(P, Q)$?)
2. Let $k$ be even, and let $n$ be divisible by $\frac{k}{2}$. Find an equitable partition into $k$ parts in which at most $k$ ordered pairs are not regular, for each $\varepsilon > 0$.
3. How many parts does an $\varepsilon$-regular partition of the half graph need at most if $n$ is large? Compare with @prop:szrl-tower.
:::

::: exercise exr:szrl-bipartite {level=3}
Let $0 \le p \le 1$. For each $n$ let $G_n$ be a bipartite graph with the sides $A_n$ and $B_n$ of $n$ vertices each, and let $e(A_n, B_n) = pn^2 + o(n^2)$. For $u, v \in A_n$ let $c(u, v) = \lvert N(u) \cap N(v) \rvert$. Prove that the following properties are equivalent.

(a) The largest value of $\big\lvert e(X, Y) - p \lvert X \rvert \lvert Y \rvert \big\rvert$ over all $X \subseteq A_n$ and $Y \subseteq B_n$ is $o(n^2)$.

(b) $\sum_{u, v \in A_n} c(u, v)^2 \le p^4 n^4 + o(n^4)$.

(c) $\sum_{u, v \in A_n} \lvert c(u, v) - p^2 n \rvert = o(n^3)$.

(d) For each $\varepsilon > 0$ the pair $(A_n, B_n)$ is $\varepsilon$-regular for all large $n$.

(Go from (a) to (b), (c), (d) and back to (a). For (c) to (d) use @prop:szrl-codegree-test.)
:::

::: exercise exr:szrl-common-neighbors {level=4 source=alonduke1994}
Let $A$ and $B$ be nonempty sets of vertices with $a = \lvert A \rvert$, $b = \lvert B \rvert$ and $d = d(A, B)$, and let $c(u, v) = \lvert N(u) \cap N(v) \cap B \rvert$ for $u, v \in A$. Let $0 < \varepsilon \le 1$ and $\theta = \frac{\varepsilon^5}{16}$. You prove that common neighbors decide regularity up to a power of $\varepsilon$; see [@alonduke1994] for this idea.

1. Show that $\sum_{u, v \in A} \big( c(u, v) - d^2 b \big) \ge 0$.
2. Suppose that $c(u, v) \le (d^2 + \theta) b$ for all but at most $\theta a^2$ of the $a^2$ ordered pairs $(u, v)$. Show that $\sigma(A, B) \le 4 \theta a^2 b$, and conclude that $(A, B)$ is $\varepsilon$-regular.
3. Now let $(A, B)$ be $\gamma$-regular with $0 < \gamma \le 1$. Show that $\lvert c(u, v) - d^2 b \rvert \le 2 \gamma b$ for all but at most $4 \gamma a^2$ ordered pairs $(u, v)$. (Fix $u$ with a typical degree. Treat the case $\lvert N(u) \cap B \rvert < \gamma b$ separately.)
4. Conclude: if one counts the ordered pairs $(u, v)$ with $c(u, v) > (d^2 + \theta) b$, then the number tells either that $(A, B)$ is $\varepsilon$-regular, or that it is not $\frac{\varepsilon^5}{64}$-regular.
:::

## Talk about it

- Explain to a friend who knows no graph theory what the regularity lemma says about a large black-and-white picture that is symmetric about its diagonal. What does the lemma allow you to do with the rows, and what may still look bad at the end?
- The energy, the number of 4-cycles and the sum of squares in the proof of @prop:szrl-rectangles are all sums of squares. What does each proof gain from a square that a sum of the numbers themselves does not show?
- *Teach it.* Draw the half graph with 8 and 8 vertices as a matrix on a blackboard. Let the class cut the rows and the columns into two, then into four intervals, and mark the blocks that are not an even gray. How many are there after each cut? Then ask whether another choice of the parts can avoid them.
- Project: Take a real network with a few hundred vertices, for example the links between the pages of a small website. Run `Greedy` with several values of $\eta$ and plot the energy against the steps. Compare with a random graph with the same number of edges. Do the parts have a meaning?
