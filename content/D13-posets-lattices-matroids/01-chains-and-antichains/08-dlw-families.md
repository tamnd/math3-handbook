---
title: Families of antichains and perfect graphs
---

The two theorems have a short translation into graph theory: they say that two classes of graphs are perfect. They also have an extension, from one antichain to the union of several. This section proves the translation and the easy half of the extension, and it states the full extension.

::: definition def:dlw-comparability-graph (Comparability graph) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset. Its **comparability graph** $G(P)$ has the vertex set $P$ and an edge $xy$ for each pair of different comparable elements $x$ and $y$. A graph is a comparability graph if it is isomorphic to $G(P)$ for some poset $P$.
:::

A [[clique|clique]] of $G(P)$ is a chain of $P$, and an [[independent-set|independent set]] is an antichain. So the clique number of $G(P)$ is $h(P)$. A proper coloring of $G(P)$ gives the same color only to pairwise incomparable elements, so its color classes form an antichain partition. In the [[complement-graph|complement]] of $G(P)$, two different elements are adjacent when they are incomparable. A clique of the complement is an antichain, and the color classes of a proper coloring of the complement form a chain partition.

The path $P_4$ is a comparability graph: the order $a < b$, $c < b$, $c < d$ gives the edges $ab$, $bc$ and $cd$. The cycle $C_4$ is the comparability graph of $a < c$, $a < d$, $b < c$, $b < d$. The cycle $C_5$ is not one, by the next proposition, since its chromatic number is $3$ and its clique number is $2$.

::: proposition prop:dlw-perfect (Comparability graphs are perfect) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset. The comparability graph $G(P)$ and its complement are [[perfect-graph|perfect]] (@def:vcol-perfect).
:::

::: proof
Let $H$ be an induced subgraph of $G(P)$ with the vertex set $Q \subseteq P$. Two elements of $Q$ are comparable in the order of $P$ restricted to $Q$ exactly when they are comparable in $P$. So $H = G(Q)$. In the same way, the induced subgraph of the complement on $Q$ is the complement of $G(Q)$. So it is sufficient to show, for each finite poset $Q$, that the chromatic number equals the clique number for $G(Q)$ and for its complement.

Each proper coloring needs at least as many colors as a clique has vertices. For $G(Q)$, the levels of @thm:dlw-mirsky are $h(Q)$ antichains, and coloring each level with its own color gives a proper coloring with $h(Q)$ colors, the clique number. For the complement, the $w(Q)$ chains of @thm:dlw-dilworth give a proper coloring with $w(Q)$ colors, and an antichain with $w(Q)$ elements is a clique of the complement.
:::

The perfect graph theorem of L. Lovász (@thm:vcol-perfect-graph, stated in D3 without proof) says that the complement of each perfect graph is perfect. With it, each of the two claims gives the other. The proof above needs no such theorem: Mirsky gives the first claim and Dilworth the second.

Now let $k \ge 0$. We write $d_k(P)$ for the largest number of elements of a union of $k$ antichains of $P$. So $d_0(P) = 0$ and $d_1(P) = w(P)$. A union of $k$ antichains has at most $k$ elements on each chain. Also $d_k(P) \le \lvert P \rvert$, and by @thm:dlw-mirsky $d_k(P) = \lvert P \rvert$ when $k \ge h(P)$, since the levels are $h(P)$ antichains that cover $P$.

::: proposition prop:dlw-greene-kleitman-easy (A chain partition bounds unions of antichains) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $C_1, \dots, C_m$ be a chain partition of a finite poset $P$, and let $k \ge 0$. Then
$$ d_k(P) \le \sum_{i=1}^{m} \min(k, \lvert C_i \rvert) . $$ {#eq:dlw-gk-bound}
:::

::: proof
Let $U = A_1 \cup \dots \cup A_k$ be a union of $k$ antichains. For each $i$, the set $U \cap C_i$ has at most $\lvert C_i \rvert$ elements, and at most $k$ elements, since each $A_j$ meets $C_i$ at most once (@prop:dlw-easy). The chains are disjoint and cover $P$, so
$$ \lvert U \rvert = \sum_{i=1}^{m} \lvert U \cap C_i \rvert \le \sum_{i=1}^{m} \min(k, \lvert C_i \rvert) . $$
:::

For a cover with overlaps, the equality $\lvert U \rvert = \sum_i \lvert U \cap C_i \rvert$ becomes the inequality $\le$, and the bound stays true. But @prop:dlw-partition makes the chains smaller, so a partition gives a bound at least as good. For $k = 1$ the bound is $w(P) \le m$, the bound of @prop:dlw-easy, and Dilworth's theorem says that some partition reaches it.

A chain partition is *$k$-saturated* if it gives equality in @eq:dlw-gk-bound. The **Greene-Kleitman theorem** says that for each $k \ge 0$ some chain partition is $k$-saturated and $(k + 1)$-saturated at the same time. It has the names of C. Greene and D. J. Kleitman, who published "The structure of Sperner $k$-families" in 1976 [@greenekleitman1976b]. A paper of M. Saks from 1979 has the title "A short proof of the existence of $k$-saturated partitions of partially ordered sets" [@saks1979]. This chapter does not prove these results, and no proof in this volume rests on them.

::: example ex:dlw-ten-saturated (A partition that is saturated for all k)
For the numbers 1 to 10, a program gives $d_k = 0, 5, 8, 9, 10$ for $k = 0, 1, 2, 3, 4$. The partition @eq:dlw-five-chains has chains with $4, 2, 2, 1, 1$ elements. So the bound @eq:dlw-gk-bound is
$$ 5, \quad 2 + 2 + 2 + 1 + 1 = 8, \quad 3 + 2 + 2 + 1 + 1 = 9, \quad 10 $$
for $k = 1, 2, 3, 4$. The partition is $k$-saturated for each $k$. The unions of the levels from above, $\{6, \dots, 10\}$, then $\{3, 4, 5\}$, then $\{2\}$, reach the values $5, 8, 9$.
:::

::: remark rem:dlw-not-all-k (No partition for all k at once)
Not every poset has a partition that is $k$-saturated for all $k$. The poset with six elements of @exr:dlw-six has $d_k = 0, 2, 4, 5, 6$. A 1-saturated partition has two chains, with six elements in all. A 3-saturated partition must contain a chain with four elements, and in that poset no partition with two chains does.
:::

What comes next. The chains and antichains of this chapter look at a poset in parts. Chapter 2 looks at all elements at once. It puts them in one line, in an order that respects the order of $P$, and it counts the ways to do this.

::: check chk:dlw-families

1. What is the comparability graph of a chain with $n$ elements, and of an antichain with $n$ elements?
2. Compute $d_1$ and $d_2$ for the disjoint union of two chains with three elements, and compare them with the bound of a chain partition into the two chains.
3. Draw the comparability graph of the divisors of $12$, and find a proper coloring with four colors and a clique with four vertices.
:::
