---
title: Counting and removal for each graph
---

Now let $H$ be any fixed graph with the vertices $1, \dots, h$. We want to find $H$ in regular pairs, to count its copies, and to remove them. The first lemma finds one copy, and it works even if $H$ is large, as long as its degrees are small.

## Finding a copy

::: lemma lem:rmvl-embedding (Embedding lemma)
Let $H$ be a graph with the vertices $1, \dots, h$ and the largest degree $\Delta \ge 1$. Let $0 < \varepsilon < d \le 1$ with
$$ (d - \varepsilon)^{\Delta} \ge 2 \Delta \varepsilon . $$ {#eq:rmvl-embedding-condition}
Let $V_1, \dots, V_h$ be sets of vertices of a graph $G$, not necessarily different, such that for each edge $ij$ of $H$ the pair $(V_i, V_j)$ is $\varepsilon$-regular with a density of at least $d$. If $\lvert V_i \rvert \ge \frac{h}{\Delta \varepsilon}$ for each $i$, then there are $h$ different vertices $x_i \in V_i$ such that $x_i x_j$ is an edge of $G$ for each edge $ij$ of $H$.
:::

This is the **embedding lemma**. We choose $x_1, x_2, \dots, x_h$ one after the other. For each vertex $j$ of $H$ that has no image yet we keep a set $C_j \subseteq V_j$ of *candidates*, the vertices that are adjacent to all $x_i$ chosen so far with $ij \in E(H)$. Each choice makes some of these sets smaller, and we choose such that no set shrinks too much. @fig:rmvl-embedding shows the candidates for a 4-cycle.

::: figure fig:rmvl-embedding {fig=d7-rmvl-embedding width=1}
The sets of candidates while the 4-cycle with the vertices 1, 2, 3, 4 is placed. Each panel has the four sets $V_1, \dots, V_4$, and the shaded part of a set shows its candidates. (a) After the choice of $x_1$ the candidates in $V_2$ and $V_4$ are the neighbors of $x_1$. (b) The choice of $x_2$ makes the candidates in $V_3$ smaller. (c) The choice of $x_3$ halves the candidates in $V_4$, which must be adjacent to $x_1$ and to $x_3$. Any vertex that is left there can be $x_4$.
:::

::: proof
At the start $C_j = V_j$. When $x_i$ is chosen, each neighbor $j > i$ of $i$ gets the new set $C_j \cap N(x_i)$. We keep the property that
$$ \lvert C_j \rvert \ge (d - \varepsilon)^{s_j} \lvert V_j \rvert , $$ {#eq:rmvl-candidates}
where $s_j$ is the number of the neighbors of $j$ with a chosen image. As $s_j \le \Delta$ and $0 < d - \varepsilon < 1$, the condition @eq:rmvl-embedding-condition gives $\lvert C_j \rvert \ge 2 \Delta \varepsilon \lvert V_j \rvert$ at all times.

Suppose that $x_1, \dots, x_{i-1}$ are chosen. Let $j > i$ be a neighbor of $i$. The set $C_j$ has at least $\varepsilon \lvert V_j \rvert$ vertices. So by @lem:szrl-degrees fewer than $\varepsilon \lvert V_i \rvert$ vertices of $V_i$ have fewer than $(d - \varepsilon) \lvert C_j \rvert$ neighbors in $C_j$. There are at most $\Delta$ such $j$. So fewer than $\Delta \varepsilon \lvert V_i \rvert$ vertices of $V_i$ are bad for some $j$. We also must not use $x_1, \dots, x_{i-1}$ again. The set $C_i$ still has more than
$$ 2 \Delta \varepsilon \lvert V_i \rvert - \Delta \varepsilon \lvert V_i \rvert - (h - 1) \ge h - (h - 1) = 1 $$
vertices that are neither bad nor used. Choose $x_i$ among them. Then @eq:rmvl-candidates holds again. The vertex $x_i \in C_i$ is adjacent to all $x_j$ with $j < i$ and $ij \in E(H)$.
:::

The sets $V_i$ may be equal, for example for two vertices of $H$ that are not adjacent. In this way a graph with many vertices fits into few parts. The number $h$ may even grow in proportion to the sizes of the parts, while $d$, $\varepsilon$ and $\Delta$ are fixed. So a graph with $cn$ vertices and bounded degrees can be found in a graph with $n$ vertices.

## Counting copies

The embedding lemma gives one copy. The next theorem gives their number, from above and from below. Its proof is short, since it uses regularity through one inequality.

::: theorem thm:rmvl-counting (Counting lemma)
Let $H$ be a graph with the vertices $1, \dots, h$, let $\varepsilon > 0$, and let $V_1, \dots, V_h$ be nonempty sets of vertices of a graph $G$, not necessarily different. For each edge $ij$ of $H$ let the pair $(V_i, V_j)$ be $\varepsilon$-regular with the density $d_{ij}$. Let $N$ be the number of the $h$-tuples $(x_1, \dots, x_h) \in V_1 \times \dots \times V_h$ such that $x_i x_j$ is an edge of $G$ for each edge $ij$ of $H$. Then
$$ \Bigl\lvert N - \prod_{ij \in E(H)} d_{ij} \cdot \prod_{i=1}^{h} \lvert V_i \rvert \Bigr\rvert \le \varepsilon \, e(H) \prod_{i=1}^{h} \lvert V_i \rvert . $$
:::

This is the **counting lemma**. The vertices $x_i$ need not be different here. The plan of the proof: we replace the edges of $H$ one after the other by their densities. Each replacement changes the count by at most $\varepsilon \prod \lvert V_i \rvert$.

::: proof
*One pair.* Let $(A, B)$ be $\varepsilon$-regular with the density $d$. Then for all $X \subseteq A$ and $Y \subseteq B$
$$ \bigl\lvert e(X, Y) - d \lvert X \rvert \lvert Y \rvert \bigr\rvert \le \varepsilon \lvert A \rvert \lvert B \rvert . $$ {#eq:rmvl-one-pair}
If $\lvert X \rvert \ge \varepsilon \lvert A \rvert$ and $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$, the left side is at most $\varepsilon \lvert X \rvert \lvert Y \rvert$ by regularity. If one of the two sets is smaller, then $\lvert X \rvert \lvert Y \rvert \le \varepsilon \lvert A \rvert \lvert B \rvert$. Both $e(X, Y)$ and $d \lvert X \rvert \lvert Y \rvert$ lie between 0 and $\lvert X \rvert \lvert Y \rvert$, so their difference is at most $\varepsilon \lvert A \rvert \lvert B \rvert$.

*One replacement.* Write $E(x, y) = 1$ if $xy$ is an edge of $G$, and $E(x, y) = 0$ if not. Let $e_1, \dots, e_m$ be the edges of $H$, and for an edge $e_s = ij$ write $E_s(x) = E(x_i, x_j)$ and $d_s = d_{ij}$. For $0 \le s \le m$ let
$$ N_s = \sum_{x \in V_1 \times \dots \times V_h} d_1 \cdots d_s \cdot E_{s+1}(x) \cdots E_m(x) . $$
Then $N_0 = N$, and $N_m = \prod d_{ij} \prod \lvert V_i \rvert$. We compare $N_{s-1}$ with $N_s$. Let $e_s = ij$. We have
$$ N_{s-1} - N_s = \sum_x d_1 \cdots d_{s-1} \, \bigl( E(x_i, x_j) - d_{ij} \bigr) \, E_{s+1}(x) \cdots E_m(x) . $$
Fix all coordinates of $x$ except $x_i$ and $x_j$. None of the edges $e_{s+1}, \dots, e_m$ contains both $i$ and $j$. So the product $E_{s+1} \cdots E_m$ is a product of a factor for $x_i$ and a factor for $x_j$, each equal to 0 or 1, and a constant. The two factors are 1 on sets $X \subseteq V_i$ and $Y \subseteq V_j$. So the sum over $x_i$ and $x_j$ is $e(X, Y) - d_{ij} \lvert X \rvert \lvert Y \rvert$, times a number between 0 and 1. By @eq:rmvl-one-pair its absolute value is at most $\varepsilon \lvert V_i \rvert \lvert V_j \rvert$. The sum over the other coordinates gives $\lvert N_{s-1} - N_s \rvert \le \varepsilon \prod \lvert V_i \rvert$.

The sum over $s = 1, \dots, m$ proves the theorem.
:::

::: example ex:rmvl-cycle-count (4-cycles in one pair)
Let $(A, B)$ be $\varepsilon$-regular with the density $d$. Take $H = C_4$ with $V_1 = V_3 = A$ and $V_2 = V_4 = B$. The number of $(x_1, x_2, x_3, x_4)$ that go around a 4-cycle, where $x_1 = x_3$ or $x_2 = x_4$ is allowed, lies between $(d^4 - 4 \varepsilon) \lvert A \rvert^2 \lvert B \rvert^2$ and $(d^4 + 4 \varepsilon) \lvert A \rvert^2 \lvert B \rvert^2$. For $d = \frac{1}{2}$ and $\varepsilon = \frac{1}{100}$ this is between $0.0225$ and $0.1025$ of all quadruples.
:::

::: pitfall pit:rmvl-epsilon-small ($\varepsilon$ must be small compared with the product)
The lower bound of @thm:rmvl-counting is positive only if $\varepsilon \, e(H)$ is less than the product of the densities. For three densities $\frac{2}{5}$ and $\varepsilon = \frac{1}{20}$ it is $0.064 - 0.15 < 0$, while @lem:rmvl-triangle-counting still gives $0.038$. The lemma multiplies the errors, the theorem adds them. So one chooses $\varepsilon$ after $d$ and $H$.
:::

## Removal

::: theorem thm:rmvl-graph-removal (Graph removal lemma)
Let $H$ be a graph with $h$ vertices and at least one edge. For each $\varepsilon > 0$ there is a $\delta > 0$ that depends only on $H$ and $\varepsilon$ with the following property. For all $n \ge 1$, every graph on $n$ vertices with at most $\delta n^h$ copies of $H$ can be made $H$-free by the deletion of at most $\varepsilon n^2$ edges.
:::

This is the **graph removal lemma**. For triangles it is @thm:rmvl-triangle-removal. The proof has the same plan. One point is new: two vertices of a copy of $H$ can lie in the same part. So the counting lemma is used with equal sets $V_i$, and we subtract the tuples in which a vertex is used twice.

::: proof
We may assume that $\varepsilon \le 1$. Let $m = e(H) \ge 1$ and
$$ \eta = \frac{\varepsilon^m}{2m} \le \frac{\varepsilon}{2} . $$
Let $M$ be the number of @lem:rmvl-cleaning for $\eta$. We define
$$ \kappa = \frac{\varepsilon^m}{2 (2M)^h} , \qquad n_1 = \max\left( M, \left\lceil \frac{h^2}{\kappa} \right\rceil \right) , \qquad \delta = \min\left( \frac{\kappa}{4 \, h!}, \frac{1}{2 \, n_1^h} \right) . $$
Let $G$ be a graph on $n$ vertices with at most $\delta n^h$ copies of $H$. If $n < n_1$, then $\delta n^h < 1$, so $G$ is $H$-free.

Let $n \ge n_1$. Take the partition and the graph $G'$ of @lem:rmvl-cleaning for $\eta$ and $\rho = \varepsilon$. At most $(\eta + \frac{\varepsilon}{2}) n^2 \le \varepsilon n^2$ edges are deleted. Suppose that $G'$ has a copy of $H$ with the vertices $y_1, \dots, y_h$, and let $U_i$ be the part that contains $y_i$. For each edge $ij$ of $H$ the pair $(U_i, U_j)$ is $\eta$-regular in $G$ with a density of at least $\varepsilon$. By @thm:rmvl-counting the number of the tuples in $U_1 \times \dots \times U_h$ with all edges of $H$ is at least
$$ (\varepsilon^m - m \eta) \prod_{i=1}^{h} \lvert U_i \rvert \ge \frac{\varepsilon^m}{2} \left( \frac{n}{2M} \right)^h = \kappa n^h . $$
At most $\binom{h}{2} n^{h-1}$ tuples use a vertex twice. For $n \ge \frac{h^2}{\kappa}$ this is at most $\frac{\kappa}{2} n^h$. So at least $\frac{\kappa}{2} n^h$ tuples have different vertices, and each of them gives a copy of $H$ in $G$. A copy has $h$ vertices, so it comes from at most $h!$ tuples. So $G$ has at least $\frac{\kappa}{2 h!} n^h > \delta n^h$ copies of $H$, a contradiction. So $G'$ is $H$-free.
:::

If $H$ is bipartite, the theorem is easy: a graph with few copies of $H$ has at most $\varepsilon n^2$ edges by supersaturation (@thm:esst-supersaturation), and we delete all of them. The strength of the theorem shows for graphs with a larger chromatic number.

::: pitfall pit:rmvl-deletion (Deletion creates no copies)
A subgraph of an $H$-free graph is $H$-free. So in the proof we never create new copies when we delete an edge. This is false for induced copies: if we delete an edge from a complete graph, we get an induced path with 3 vertices. The removal lemma for induced subgraphs in @sec:rmvl-testing needs a harder proof.
:::

::: check chk:rmvl-graph-removal
1. In @lem:rmvl-embedding let $H = K_3$ and $d = \frac{1}{2}$. Is $\varepsilon = \frac{1}{20}$ small enough? Is $\varepsilon = \frac{1}{10}$?
2. Apply @thm:rmvl-counting to a graph $H$ with one edge. What does it say, and what is the best bound?
3. How many tuples of different vertices give the same copy of $C_4$?
:::
