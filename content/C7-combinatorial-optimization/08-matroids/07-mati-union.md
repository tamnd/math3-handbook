---
title: "Matroid union: packing and covering"
---

The edges of $K_4$ can be split into two spanning trees: the path $1, 2, 3, 4$ and the path $3, 1, 4, 2$. So a network on $K_4$ survives the loss of any one edge in the best way: at least one of the two trees stays whole. Can the Petersen graph be split like this? It has 10 vertices and 15 edges. Two spanning trees need $2 \cdot 9 = 18$ edges, so the answer is no. But two forests are enough to cover all edges, as we shall see below.

Both questions are about several independent sets at the same time. We build one matroid from them.

## The union theorem

::: theorem thm:mati-union (Matroid union) {lean="none: not in Mathlib; checked by the Go tests"}
Let $M_1, \dots, M_k$ be matroids on $E$ with the rank functions $r_1, \dots, r_k$. The sets $I_1 \cup \dots \cup I_k$, where $I_i$ is independent in $M_i$, are the independent sets of a matroid on $E$. It is called the **matroid union** $M_1 \vee \dots \vee M_k$. Its rank function is
$$ r(S) = \min_{T \subseteq S} \Big( \lvert S \setminus T \rvert + \sum_{i=1}^{k} r_i(T) \Big) . $$ {#eq:mati-union-rank}
:::

The exchange axiom needs one good choice. The formula follows from the intersection theorem: we give each $M_i$ its own copy of $E$, and a partition matroid forbids to use an element twice.

::: proof
*A matroid.* The first two axioms are clear. For the exchange let $I$ and $J$ be two such sets with $\lvert I \rvert < \lvert J \rvert$. Write $I$ as the union of disjoint sets $I_1, \dots, I_k$ and $J$ as the union of disjoint sets $J_1, \dots, J_k$, where $I_i$ and $J_i$ are independent in $M_i$. Among all these ways choose one with the largest value of $\sum_i \lvert I_i \cap J_i \rvert$. Some $i$ has $\lvert I_i \rvert < \lvert J_i \rvert$. So there is an $e \in J_i \setminus I_i$ such that $I_i + e$ is independent in $M_i$. If $e \notin I$, then $I + e$ is the set that we look for. If $e \in I$, then $e \in I_j$ for some $j \ne i$. Move $e$ from $I_j$ to $I_i$. This is another way to write $I$. Since $e \in J_i$ and $e \notin J_j$, the sum grows by one. This contradicts the choice.

*The rank.* It is enough to take $S = E$, because we can restrict all matroids to $S$. Let $P$ be the set of all pairs $(e, i)$ with $e \in E$ and $1 \le i \le k$. In the matroid $N_1$ a set of pairs is independent if for each $i$ the elements $e$ of its pairs $(e, i)$ are independent in $M_i$. In the partition matroid $N_2$ each $e$ may occur in at most one pair. A common independent set is the same as disjoint sets $I_1, \dots, I_k$ with $I_i$ independent in $M_i$. So $r(E)$ is the largest size of a common independent set, and @thm:mati-intersection gives
$$ r(E) = \min_{Q \subseteq P} \Big( \sum_{i=1}^{k} r_i(Q_i) + \lvert \{ e : (e, i) \notin Q \text{ for some } i \} \rvert \Big) , \qquad Q_i = \{ e : (e, i) \in Q \} . $$
Let $T = Q_1 \cap \dots \cap Q_k$. The second term is $\lvert E \setminus T \rvert$. If we replace each $Q_i$ by $T$, the second term stays the same and the first term does not grow. So it is enough to look at such $Q$, and this is @eq:mati-union-rank for $S = E$.
:::

::: corollary cor:mati-pack-cover (Packing bases and covering by independent sets) {lean="none: two cases of the union theorem"}
Let $M$ be a matroid on $E$ with the rank function $r$, and let $k \ge 1$.

1. $M$ has $k$ bases, no two with a common element, if and only if $\lvert E \setminus T \rvert \ge k \, (r(E) - r(T))$ for each $T \subseteq E$.
2. $E$ is the union of $k$ independent sets if and only if $\lvert T \rvert \le k \, r(T)$ for each $T \subseteq E$.
:::

::: proof
Take the union of $k$ copies of $M$. The first claim says that its rank is $k \, r(E)$, and the second one that its rank is $\lvert E \rvert$. The rank is never larger than these numbers. By @eq:mati-union-rank it is as large if and only if $\lvert E \setminus T \rvert + k \, r(T)$ is at least $k \, r(E)$, or at least $\lvert E \rvert$, for each $T$.
:::

## Packing spanning trees

::: theorem thm:mati-tree-packing (Tutte and Nash-Williams: disjoint spanning trees) {lean="none: not in Mathlib; checked by the Go tests"}
Let $G = (V, E)$ be a graph, in which parallel edges are allowed, and let $k \ge 1$. $G$ has $k$ spanning trees, no two with a common edge, if and only if for each partition of $V$ into $p \ge 1$ classes at least $k(p - 1)$ edges have their ends in different classes.
:::

::: proof
Let the trees exist. Each of them joins the $p$ classes, so it has at least $p - 1$ edges between different classes. No edge is counted twice.

Conversely let the condition hold. The partitions into two classes show that $G$ is connected. Let $n = \lvert V \rvert$, so $r(E) = n - 1$ in the matroid of $G$. For $T \subseteq E$ take the components of $(V, T)$ as the classes, and let $p$ be their number. Then $r(T) = n - p$. No edge of $T$ joins two classes. So $\lvert E \setminus T \rvert \ge k(p - 1) = k(r(E) - r(T))$, and @cor:mati-pack-cover gives $k$ bases without a common element.
:::

@fig:mati-packing shows a graph with two such trees. The partition is a certificate, as the set $S$ was before: the partition into two boxes forbids three trees.

::: figure fig:mati-packing {fig=c7-mati-packing width=0.8}
Two copies of $K_4$ joined by two edges. The solid edges and the dashed edges are two spanning trees, and they use all 14 edges. Three spanning trees without a common edge do not exist: only 2 edges run between the two boxes, and three trees need 3 such edges.
:::

It is not enough to count all edges. Two copies of $K_5$ joined by a single edge have 10 vertices and 21 edges, and two spanning trees need only 18. But the single edge would be in both trees. The partition into the two copies shows this: $1 < 2 \cdot 1$. On the other hand, a graph with many edges in each cut always has many trees. If $G$ is $2k$-edge-connected, it has $k$ spanning trees without a common edge (@exr:mati-edge-connected).

For digraphs we know a sibling of this theorem, @thm:spst-disjoint-arborescences. There it was enough to look at the cuts. For undirected graphs we need partitions with more than two classes. A cycle with 3 vertices has 2 edges in each cut, but it does not contain two spanning trees without a common edge.

## Covering by forests

::: definition def:mati-arboricity (Arboricity)
Let $G$ be a graph without loops. The **arboricity** of $G$ is the least number $k$ such that the edges of $G$ are the union of $k$ forests.
:::

::: theorem thm:mati-arboricity (Nash-Williams: the number of forests) {lean="none: not in Mathlib; checked by the Go tests"}
Let $G = (V, E)$ be a graph without loops and with at least one edge. Parallel edges are allowed. Its arboricity is
$$ \max_{U \subseteq V, \ \lvert U \rvert \ge 2} \left\lceil \frac{\lvert E[U] \rvert}{\lvert U \rvert - 1} \right\rceil , $$
where $E[U]$ is the set of the edges with both ends in $U$.
:::

::: proof
A forest has at most $\lvert U \rvert - 1$ edges in $E[U]$. So $k$ forests cover at most $k(\lvert U \rvert - 1)$ of them, and the arboricity is at least the maximum.

Now let $k$ be the maximum. Let $T \subseteq E$, and let $U_1, \dots, U_q$ be the vertex sets of the components of $(V, T)$ that have at least two vertices. Since there are no loops, each edge of $T$ is in some $E[U_j]$. So
$$ \lvert T \rvert \le \sum_{j=1}^{q} \lvert E[U_j] \rvert \le \sum_{j=1}^{q} k \, (\lvert U_j \rvert - 1) = k \, r(T) , $$
and $E$ is the union of $k$ forests by @cor:mati-pack-cover.
:::

::: example ex:mati-petersen (The Petersen graph)
Let the outer cycle have the vertices $1, \dots, 5$ and the inner star the vertices $1', \dots, 5'$. The edges are the outer edges $12, 23, 34, 45, 51$, the five spokes $ii'$, and the inner edges $1'3', 2'4', 3'5', 4'1', 5'2'$. The set $U$ of all vertices gives $\lceil 15 / 9 \rceil = 2$, so one forest is not enough. Two forests are. The first one is a spanning tree: the five spokes, the path $1, 2, 3, 4$ and the edge $5'2'$. The other six edges are the path $4, 5, 1$ and the path $2', 4', 1', 3', 5'$. So the arboricity is 2. By @thm:mati-tree-packing with ten classes, two spanning trees without a common edge do not exist, since $15 < 18$.
:::

The number of forests is a good measure for how dense a graph is in its densest part. A graph can have few edges in total and a large arboricity, if a small set $U$ contains most of them. Each planar graph without loops and parallel edges has the arboricity at most 3, because $\lvert E[U] \rvert \le 3 \lvert U \rvert - 6$ for $\lvert U \rvert \ge 3$.

The proof of the union theorem is also an algorithm. We run @alg:mati-intersection on $k \lvert E \rvert$ pairs. The result is $k$ disjoint sets with the largest union, and the set $T$ of the formula. For graphs, $T$ gives the partition that forbids more trees. Section 8.9 shows the program.

::: check chk:mati-union
1. Let $M_1 = U_{1,4}$ and $M_2 = U_{2,4}$ on the same set. Which matroid is $M_1 \vee M_2$?
2. Which partition shows that $K_4$ does not have three spanning trees without a common edge?
3. A graph has 7 vertices and 13 edges. Why can it not be the union of two forests?
4. Why does @thm:mati-arboricity exclude loops, and why does @thm:mati-tree-packing not need to?
:::
