---
title: Few triangles, few deletions
---

In a random graph with density $p$ about $p^3 \lvert X \rvert \lvert Y \rvert \lvert Z \rvert$ triangles have their vertices in three given sets $X$, $Y$, $Z$. Regular pairs behave in the same way. This is the first *counting lemma*, for triangles.

## Triangles in regular pairs

::: lemma lem:rmvl-triangle-counting (Counting triangles)
Let $\varepsilon > 0$, and let $X$, $Y$, $Z$ be nonempty sets of vertices of a graph. Let the pairs $(X, Y)$, $(X, Z)$ and $(Y, Z)$ be $\varepsilon$-regular with the densities $d_{XY}$, $d_{XZ}$, $d_{YZ}$, all at least $2\varepsilon$. Then at least
$$ (1 - 2\varepsilon) (d_{XY} - \varepsilon) (d_{XZ} - \varepsilon) (d_{YZ} - \varepsilon) \, \lvert X \rvert \, \lvert Y \rvert \, \lvert Z \rvert $$
of the triples $(x, y, z) \in X \times Y \times Z$ form a triangle.
:::

The plan: most vertices $x$ have many neighbors in $Y$ and many in $Z$. These two sets of neighbors are large parts of the regular pair $(Y, Z)$, so there are many edges between them. Each such edge gives a triangle with $x$. @fig:rmvl-counting shows the step for one vertex.

::: figure fig:rmvl-counting {fig=d7-rmvl-counting width=0.8}
Counting triangles at one vertex $x$ of $X$. The shaded parts of $Y$ and $Z$ are the neighbors of $x$. They have at least $(d_{XY} - \varepsilon) \lvert Y \rvert$ and $(d_{XZ} - \varepsilon) \lvert Z \rvert$ vertices for all $x$ outside the hatched part of $X$, which has at most $2 \varepsilon \lvert X \rvert$ vertices. The band between the shaded parts has a density of at least $d_{YZ} - \varepsilon$, and each of its edges closes a triangle with $x$.
:::

::: proof
The densities are at most 1, so $2\varepsilon \le 1$. By @lem:szrl-degrees for the pair $(X, Y)$, with the whole set $Y$ as the set of neighbors, fewer than $\varepsilon \lvert X \rvert$ vertices $x \in X$ have fewer than $(d_{XY} - \varepsilon) \lvert Y \rvert$ neighbors in $Y$. The same holds for $Z$. So at least $(1 - 2\varepsilon) \lvert X \rvert$ vertices $x$ have
$$ \lvert N(x) \cap Y \rvert \ge (d_{XY} - \varepsilon) \lvert Y \rvert \quad \text{and} \quad \lvert N(x) \cap Z \rvert \ge (d_{XZ} - \varepsilon) \lvert Z \rvert . $$
Let $x$ be such a vertex. The two sets have at least $\varepsilon \lvert Y \rvert$ and $\varepsilon \lvert Z \rvert$ vertices, since the densities are at least $2 \varepsilon$. The pair $(Y, Z)$ is $\varepsilon$-regular, so the density between the two sets is at least $d_{YZ} - \varepsilon$. So the number of the triangles with this $x$ is at least
$$ (d_{YZ} - \varepsilon) \cdot (d_{XY} - \varepsilon) \lvert Y \rvert \cdot (d_{XZ} - \varepsilon) \lvert Z \rvert . $$
The sum over all these $x$ is the claim.
:::

For three densities $\frac{2}{5}$ and $\varepsilon = \frac{1}{20}$ the lemma gives at least $0.9 \cdot 0.35^3 \ge 0.038$ of all triples. A random graph has about $0.4^3 = 0.064$ of them. For a fixed density the bound tends to the number of the random graph as $\varepsilon$ tends to 0.

::: pitfall pit:rmvl-density-only (Density is not enough)
Split each of $X$, $Y$, $Z$ into two halves, with the indices 1 and 2. Join all vertices of $X_1$ to $Y_1$ and $Z_2$, all of $X_2$ to $Y_2$ and $Z_1$, all of $Y_1$ to $Z_1$ and all of $Y_2$ to $Z_2$. The three densities are $\frac{1}{2}$, but there is no triangle: a vertex of $X_1$ has its neighbors in $Y_1$ and $Z_2$, and between these two sets there is no edge. No pair here is $\frac{1}{3}$-regular.
:::

## Cleaning a graph

The regularity lemma gives a partition in which most pairs are regular. We delete all edges that are not in a regular pair with a good density. Then each edge that is left lies in a place where the counting lemma works. The next lemma collects this step, since we need it several times.

::: lemma lem:rmvl-cleaning (Cleaning)
Let $0 < \varepsilon \le 1$ and $0 < \rho \le 1$. There is an integer $M$ that depends only on $\varepsilon$ with the following property. Let $G$ be a graph with $n \ge M$ vertices. Then there are a partition $\{V_1, \dots, V_k\}$ of its vertex set with $k \le M$ and a graph $G'$ on the same vertices such that

1. $\lvert V_i \rvert \ge \frac{n}{2M}$ for each $i$;
2. $G'$ arises from $G$ by the deletion of at most $\left( \varepsilon + \frac{\rho}{2} \right) n^2$ edges;
3. if $xy$ is an edge of $G'$ with $x \in V_i$ and $y \in V_j$, then $i \ne j$, and in $G$ the pair $(V_i, V_j)$ is $\varepsilon$-regular with $d(V_i, V_j) \ge \rho$.
:::

::: proof
Let $m_0 = \left\lceil \frac{2}{\varepsilon} \right\rceil$, and let $M$ be the number of @cor:szrl-equitable-weights for $\varepsilon$ and $m_0$. We may assume that $M \ge m_0$. For $n \ge M$ this corollary gives an $\varepsilon$-regular partition with $k \le M$ parts, and
$$ \frac{n}{2M} \le \lvert V_i \rvert \le \frac{2n}{m_0} \le \varepsilon n $$
for each part. Let $G'$ have the edges of $G$ between parts that are adjacent in the reduced graph with the parameters $\varepsilon$ and $\rho$. This is condition 3. By @prop:szrl-cleaning with $\beta = \varepsilon$ and $\delta = \rho$ at most $\frac{2 \varepsilon + \rho}{2} n^2$ edges of $G$ are missing in $G'$.
:::

@fig:rmvl-cleaning shows the three types of edges that are deleted.

::: figure fig:rmvl-cleaning {fig=d7-rmvl-cleaning width=1}
Cleaning a graph with a partition into five parts. (a) The edges of the graph, as bands between the parts: gray bands are regular pairs with a good density, dashed bands are pairs that are not regular, and thin lines are regular pairs with a density below $\rho$. The small loops are the edges inside the parts. (b) What is left after the deletion of the last three types. A triangle of the new graph lies over a triangle of bands.
:::

## The removal lemma

::: theorem thm:rmvl-triangle-removal (Triangle removal lemma, Ruzsa and Szemerédi)
For each $\varepsilon > 0$ there is a $\delta > 0$ that depends only on $\varepsilon$ with the following property. For all $n \ge 1$, every graph on $n$ vertices with at most $\delta n^3$ triangles can be made triangle-free by the deletion of at most $\varepsilon n^2$ edges.
:::

This is the **triangle removal lemma**. The plan of the proof: clean the graph. If a triangle survives, then its three vertices lie in three parts that are pairwise regular and dense. The counting lemma then gives not one triangle but $\delta n^3$ of them.

::: proof
A graph has fewer than $\frac{n^2}{2}$ edges, so we may assume that $\varepsilon \le \frac{1}{2}$. Let $\eta = \frac{\varepsilon}{2} \le \frac{1}{4}$, let $M$ be the number of @lem:rmvl-cleaning for $\eta$, and let
$$ \delta = \frac{\eta^3}{20 M^3} . $$
It depends only on $\varepsilon$. Let $G$ be a graph on $n$ vertices with at most $\delta n^3$ triangles.

If $n < M$, then $\delta n^3 < 1$, so $G$ has no triangle, and nothing must be deleted.

Let $n \ge M$. Take the partition and the graph $G'$ of @lem:rmvl-cleaning for $\eta$ and $\rho = 2\eta$. At most $2 \eta n^2 = \varepsilon n^2$ edges are deleted. Suppose that $G'$ has a triangle $xyz$, with $x \in V_i$, $y \in V_j$ and $z \in V_l$. By condition 3 the indices $i, j, l$ are different, and the three pairs of parts are $\eta$-regular in $G$ with densities of at least $2 \eta$. By @lem:rmvl-triangle-counting the graph $G$ has at least
$$ (1 - 2\eta) \, \eta^3 \, \lvert V_i \rvert \, \lvert V_j \rvert \, \lvert V_l \rvert \ge \frac{\eta^3}{2} \left( \frac{n}{2M} \right)^3 = \frac{\eta^3}{16 M^3} \, n^3 > \delta n^3 $$
triangles. This is a contradiction, so $G'$ has no triangle.
:::

The converse is easy: an edge is in fewer than $n$ triangles. So a graph that becomes triangle-free after the deletion of $\varepsilon n^2$ edges has at most $\varepsilon n^3$ triangles.

We often use the theorem in this form: if more than $\varepsilon n^2$ edges must be deleted from a graph to destroy all its triangles, then it has more than $\delta n^3$ triangles.

::: example ex:rmvl-few (What "few" means)
A graph with $n = 10^6$ vertices has fewer than $5 \cdot 10^{11}$ edges, and it can have more than $10^{17}$ triangles. Let it have $10^{12}$ triangles. This is only the part $10^{-6}$ of $n^3$, but it is still more triangles than edges. The deletion of one edge from each triangle can therefore not explain the theorem. An edge that is deleted must destroy many triangles, and the partition shows which edges do this.
:::

The number $M$ comes from the regularity lemma, so $\frac{1}{\delta}$ is at most a tower of twos whose height is a power of $\frac{1}{\varepsilon}$ (@prop:szrl-tower). J. Fox found a proof without the regularity lemma in which the height is $O\left( \log \frac{1}{\varepsilon} \right)$. @exr:rmvl-fox proves this for triangles. On the other side, $\delta$ cannot be a fixed power of $\varepsilon$. This follows from the sets of the next section.

::: check chk:rmvl-triangle-removal
1. Where does the proof of @lem:rmvl-triangle-counting use that $(Y, Z)$ is regular? Where does it use that the densities are at least $2 \varepsilon$?
2. Which of the three types of deleted edges can contain a triangle by itself?
3. Let $G$ be a graph with $n$ vertices and $5n$ triangles. Show without the theorem that few deletions are enough.
:::
