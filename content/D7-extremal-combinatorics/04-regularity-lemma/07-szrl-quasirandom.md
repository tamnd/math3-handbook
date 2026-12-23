---
title: Quasirandom graphs
---

## Five ways to look random

A random graph with edge probability $p$ has many typical properties: large sets have about the expected number of edges between them, two vertices have about $p^2 n$ common neighbors, and so on. Does one of these properties imply the others? The answer is a surprise. One number, the number of 4-cycles, controls all of them.

These are statements about graphs that grow. For the whole section let $0 \le p \le 1$ be fixed, let $S$ be an infinite set of positive integers, and for each $n \in S$ let $G_n$ be a graph with $n$ vertices and
$$ 2 e(G_n) = p n^2 + o(n^2) $$
as $n \to \infty$ in $S$, where $e(G_n)$ is the number of its edges. So the density $d(V, V)$ has the limit $p$. A symbol $o(f(n))$ stands for an error that is smaller than $\eta f(n)$ for each fixed $\eta > 0$ and all large $n \in S$.

::: definition def:szrl-quasirandom (Quasirandom graphs)
The sequence of the graphs $G_n$ is **quasirandom** with the density $p$ if the largest value of
$$ \big\lvert e(X, Y) - p \, \lvert X \rvert \, \lvert Y \rvert \big\rvert $$
over all sets $X, Y \subseteq V(G_n)$ is $o(n^2)$.
:::

One also says that a single large graph $G_n$ is a quasirandom graph. This means that the largest value above is a small part of $n^2$. The definition says that the partition with one part describes the graph in the sense of @thm:szrl-weak.

The other properties need a notation. For a graph $H$ let $v(H)$ and $e(H)$ be the numbers of its vertices and edges, and let $\hom(H, G)$ be the number of maps from the vertices of $H$ to the vertices of $G$ that take each edge of $H$ to an edge of $G$. The images of two vertices may be equal if they are not adjacent. For example, $\hom(C_4, G)$ counts the closed walks $u, x, v, y, u$ of length 4. For fixed $u$ and $v$ there are $\lvert N(u) \cap N(v) \rvert$ choices for each of $x$ and $y$. So
$$ \hom(C_4, G) = \sum_{u, v \in V} \lvert N(u) \cap N(v) \rvert^2 = \lambda_1^4 + \dots + \lambda_n^4 , $$ {#eq:szrl-hom-c4}
where $\lambda_1 \ge \dots \ge \lambda_n$ are the eigenvalues of the adjacency matrix. The second equation holds because both sides are the trace of the fourth power of this matrix (@thm:walks, @thm:trace-det-eigenvalues).

A map that is not injective gives two vertices the same image, so there are at most $\binom{v(H)}{2} n^{v(H) - 1}$ of these maps. For a fixed graph $H$ this is $o(n^{v(H)})$. So it does not matter below whether we count all maps or only the injective ones, the labeled copies of $H$.

::: theorem thm:szrl-quasirandom (Chung, Graham and Wilson)
For the graphs $G_n$ with $2e(G_n) = p n^2 + o(n^2)$ as above, the following properties are equivalent.

(a) The sequence is quasirandom with the density $p$.

(b) $\hom(H, G_n) = p^{e(H)} n^{v(H)} + o(n^{v(H)})$ for each fixed graph $H$.

(c) $\hom(C_4, G_n) \le p^4 n^4 + o(n^4)$.

(d) $\displaystyle \sum_{u, v \in V(G_n)} \big\lvert \lvert N(u) \cap N(v) \rvert - p^2 n \big\rvert = o(n^3)$.

(e) $\lambda_1 = pn + o(n)$, and the largest $\lvert \lambda_i \rvert$ with $i \ge 2$ is $o(n)$.
:::

@fig:szrl-quasirandom shows the implications that we prove. Property (c) looks much weaker than (b), which speaks about all graphs $H$. But the arrows go around.

::: figure fig:szrl-quasirandom {fig=d7-szrl-quasirandom width=0.8}
The five properties and the implications in the proof. The step from (a) to (b) replaces the edges of $H$ one after the other. The steps from (c) to (d) and from (d) to (a) use the inequality of Cauchy and Schwarz. The two steps between (c) and (e) use traces.
:::

::: proof
Plan: we go around the circle from (a) to (b), (c), (d) and back to (a), and then connect (e) with (c).

*(a) implies (b).* Let $\delta_n n^2$ be the largest value in @def:szrl-quasirandom, so $\delta_n \to 0$. Let $e_1, \dots, e_r$ be the edges of $H$ and $h = v(H)$. For $0 \le j \le r$ let $S_j$ be the sum over all maps $\varphi \colon V(H) \to V(G_n)$ of the product of $r$ factors, one for each edge $e_i = xy$: the factor is $p$ for $i \le j$, and for $i > j$ it is 1 if $\varphi(x)\varphi(y)$ is an edge and 0 if not. Then $S_0 = \hom(H, G_n)$ and $S_r = p^r n^h$. We compare $S_{j-1}$ with $S_j$. Let $e_j = xy$, and fix the images of all other vertices of $H$. No other factor depends on both $\varphi(x)$ and $\varphi(y)$. So the product of the other factors is $p^{j-1}$ if $\varphi(x)$ lies in a certain set $X$ and $\varphi(y)$ in a certain set $Y$, and 0 otherwise. The sum over $\varphi(x)$ and $\varphi(y)$ contributes $p^{j-1} \big( e(X, Y) - p \lvert X \rvert \lvert Y \rvert \big)$ to $S_{j-1} - S_j$, at most $\delta_n n^2$ in absolute value. There are $n^{h-2}$ choices for the other images. So $\lvert S_{j-1} - S_j \rvert \le \delta_n n^h$, and
$$ \big\lvert \hom(H, G_n) - p^r n^h \big\rvert \le r \, \delta_n n^h = o(n^h) . $$

*(b) implies (c).* Take $H = C_4$.

*(c) implies (d).* Let $c(u, v) = \lvert N(u) \cap N(v) \rvert$. Each vertex $w$ is a common neighbor of $d(w)^2$ ordered pairs, where $d(w)$ is its degree. With the inequality of Cauchy and Schwarz
$$ \sum_{u, v} c(u, v) = \sum_w d(w)^2 \ge \frac{1}{n} \Big( \sum_w d(w) \Big)^2 = p^2 n^3 + o(n^3) . $$ {#eq:szrl-codegree-sum}
By (c) and @eq:szrl-hom-c4 the sum of all $c(u, v)^2$ is at most $p^4 n^4 + o(n^4)$. So
$$ \sum_{u, v} \big( c(u, v) - p^2 n \big)^2 = \sum_{u, v} c(u, v)^2 - 2 p^2 n \sum_{u, v} c(u, v) + p^4 n^4 \le o(n^4) . $$
There are $n^2$ pairs. By Cauchy and Schwarz the sum in (d) is at most $\big( n^2 \cdot o(n^4) \big)^{1/2} = o(n^3)$.

*(d) implies (a).* First we show that almost all degrees are near $pn$. By (d) and the first equation of @eq:szrl-codegree-sum $\sum_w d(w)^2 = p^2 n^3 + o(n^3)$, and $\sum_w d(w) = p n^2 + o(n^2)$. So
$$ \sum_w \big( d(w) - pn \big)^2 = p^2 n^3 - 2pn \cdot p n^2 + p^2 n^3 + o(n^3) = o(n^3) , $$
and by Cauchy and Schwarz $\sum_w \lvert d(w) - pn \rvert = o(n^2)$. Now let $X, Y \subseteq V(G_n)$, and for each vertex $y$ let $f(y) = \lvert N(y) \cap X \rvert - p \lvert X \rvert$. Then
$$ \sum_{y \in V} f(y)^2 = \sum_{u, v \in X} c(u, v) - 2p \lvert X \rvert \sum_{u \in X} d(u) + p^2 \lvert X \rvert^2 n . $$
The first sum is $p^2 n \lvert X \rvert^2 + o(n^3)$ by (d), and the second one is $pn \lvert X \rvert + o(n^2)$ by the claim on the degrees. So the right side is $o(n^3)$, with an error that does not depend on $X$. It follows that
$$ \big\lvert e(X, Y) - p \lvert X \rvert \lvert Y \rvert \big\rvert = \Big\lvert \sum_{y \in Y} f(y) \Big\rvert \le \Big( \lvert Y \rvert \sum_{y \in V} f(y)^2 \Big)^{1/2} = o(n^2) . $$

*(c) implies (e).* The largest eigenvalue is at least the average degree (@thm:gmx-degree-bounds), so $\lambda_1 \ge pn + o(n)$. By (c) and @eq:szrl-hom-c4 $\lambda_1^4 \le p^4 n^4 + o(n^4)$, so $\lambda_1 = pn + o(n)$. Then $\sum_{i \ge 2} \lambda_i^4 \le p^4 n^4 + o(n^4) - \lambda_1^4 = o(n^4)$, and each $\lvert \lambda_i \rvert$ with $i \ge 2$ is $o(n)$.

*(e) implies (c).* The sum of all $\lambda_i^2$ is the trace of the square of the adjacency matrix, $2e(G_n) \le n^2$. If $\lvert \lambda_i \rvert \le \mu$ for all $i \ge 2$, then
$$ \hom(C_4, G_n) = \lambda_1^4 + \sum_{i \ge 2} \lambda_i^4 \le \lambda_1^4 + \mu^2 n^2 . $$
With $\lambda_1 = pn + o(n)$ and $\mu = o(n)$ this is $p^4 n^4 + o(n^4)$.
:::

The proof of (c) shows that the number of 4-cycles has a minimum: a graph with $2e(G) = d n^2$ has $\hom(C_4, G) \ge \lambda_1^4 \ge d^4 n^4$. So the quasirandom sequences are those that have the least possible number of 4-cycles for their density, up to a small error.

::: example ex:szrl-random-graph (Random graphs are quasirandom)
Let each pair of $n$ vertices be an edge with probability $p$, all choices independent. For fixed $X$ and $Y$ the number $e(X, Y)$ is a sum over the $\binom{n}{2}$ pairs $\{u, v\}$. Each edge counts 0, 1 or 2 times. By @thm:hoeffding, $e(X, Y)$ differs from its mean by at least $\eta n^2$ with a probability of at most
$$ 2 \exp \Big( - \frac{2 \eta^2 n^4}{4 \binom{n}{2}} \Big) \le 2 e^{-\eta^2 n^2} . $$
The mean is $p \, \lvert X \rvert \, \lvert Y \rvert - p \, \lvert X \cap Y \rvert$, because a vertex is not adjacent to itself. The last term is at most $n$. There are $4^n$ pairs $(X, Y)$, and $4^n \cdot 2 e^{-\eta^2 n^2} \to 0$ for each fixed $\eta > 0$. So with a probability that tends to 1 all errors are at most $(\eta + \frac{1}{n}) n^2$ at the same time.
:::

## Paley graphs

A quasirandom graph does not have to come from a random choice. The Paley graph $P(n)$ for a prime $n \equiv 1 \pmod 4$ has the residues modulo $n$ as vertices, and $x$ and $y$ are adjacent if $x - y$ is a nonzero square (@def:srg-paley-graph).

::: proposition prop:szrl-paley (Paley graphs are quasirandom)
The Paley graphs $P(n)$, for the primes $n \equiv 1 \pmod 4$, are quasirandom with the density $\frac{1}{2}$.
:::

::: proof
By @thm:srg-paley each vertex has the degree $\frac{n-1}{2}$, two adjacent vertices have $\frac{n - 5}{4}$ common neighbors, and two different vertices that are not adjacent have $\frac{n-1}{4}$. So $2e = \frac{n(n-1)}{2} = \frac{1}{2} n^2 + o(n^2)$. In the sum of (d) with $p = \frac{1}{2}$ the terms with $u \ne v$ are at most $\frac{5}{4}$, and the $n$ terms with $u = v$ are at most $\frac{n}{4}$. The sum is at most $\frac{5}{4} n^2 + \frac{1}{4} n^2 = o(n^3)$.
:::

So all five properties hold for Paley graphs, although each of these graphs is given by a short rule. For example, (b) for the triangle says that $P(n)$ has about $\frac{1}{6} \cdot \frac{n^3}{8}$ triangles. (a) is a statement on numbers: if $X$ and $Y$ are large sets of residues, then about half of the differences $x - y$ are squares.

::: example ex:szrl-paley-13 (The Paley graph with 13 vertices)
The nonzero squares modulo 13 are $1, 3, 4, 9, 10, 12$. Each vertex has 6 neighbors, adjacent vertices have 2 common neighbors, and other pairs have 3. For fixed $u$ there are one vertex $v = u$ with 6 common neighbors, six with 2 and six with 3. So by @eq:szrl-hom-c4
$$ \hom(C_4, P(13)) = 13 \cdot (6^2 + 6 \cdot 2^2 + 6 \cdot 3^2) = 13 \cdot 114 = 1482 . $$
The eigenvalues give the same number. They are $6$, once, and $\frac{-1 + \sqrt{13}}{2} \approx 1.303$ and $\frac{-1 - \sqrt{13}}{2} \approx -2.303$, six times each (@thm:srg-multiplicities). The squares of the last two are $\frac{7 \mp \sqrt{13}}{2}$, and their fourth powers have the sum $\frac{2 (49 + 13)}{4} = 31$. So the sum of all fourth powers is $6^4 + 6 \cdot 31 = 1296 + 186 = 1482$.

The minimum for this density is $6^4 = 1296$. The prediction $\frac{1}{16} \cdot 13^4 \approx 1785$ is larger, because the density $\frac{6}{13}$ is still far from $\frac{1}{2}$.
:::

For general $n$ the same computation gives the eigenvalues $\frac{n-1}{2}$ and $\frac{-1 \pm \sqrt{n}}{2}$. The second kind has the order $\sqrt{n}$, much smaller than the bound $o(n)$ of (e).

::: pitfall pit:szrl-edges-needed (Each property needs the number of edges)
The assumption $2 e(G_n) = p n^2 + o(n^2)$ is a part of the theorem. Property (c) with $p = \frac{1}{2}$ is true for graphs with no edge, but they are not quasirandom with the density $\frac{1}{2}$. And the theorem is about a fixed $p$. For graphs with $o(n^2)$ edges it holds with $p = 0$, and all five properties are true for trivial reasons.
:::

The connection with regular pairs is short. Let $p$ and $\varepsilon > 0$ be fixed. If the $G_n$ are quasirandom, then for large $n$ the pair $(V, V)$ is $\varepsilon$-regular: for $\lvert X \rvert, \lvert Y \rvert \ge \varepsilon n$ the error $o(n^2)$ in $e(X, Y)$ is an error $o(1)$ in the density. So the regularity lemma says that every large graph is made of a bounded number of pieces, and almost all pairs of pieces are quasirandom.

::: check chk:szrl-quasirandom
1. Find $\hom(K_2, G)$ and $\hom(K_3, G)$ for a graph with $m$ edges and $t$ triangles.
2. The complete bipartite graphs $K_{n,n}$ with $2n$ vertices have the density $d(V, V) = \frac{1}{2}$. Which of the properties (a), (c) and (e) fail? Check each of them directly.
3. Where does the proof that (d) implies (a) use the number of edges?
:::
