---
title: Fifteen partitions
---

We start with two lists of fifteen objects. The first list holds the flats of the matroid of the complete graph $K_4$, which Chapter 8 found. The second list holds the set partitions of $\{1, 2, 3, 4\}$, which D2 orders by refinement. The two lists have the same sizes, rank by rank. This section finds the reason, and the rest of the chapter finds the laws that every order of flats obeys.

## The flats of $K_4$

Let $M(K_4)$ be the cycle matroid of $K_4$, with the vertices $1, 2, 3, 4$ and the six edges $12, 13, 14, 23, 24, 34$. By @eq:mtd-graph-rank, a set $A$ of edges has the rank $r(A) = 4 - c(A)$, where $c(A)$ is the number of components of the graph $(V, A)$ with $V = \{1, 2, 3, 4\}$. A [[matroid-flat|flat]] is a set $F$ with $\operatorname{cl}(F) = F$: each edge outside $F$ raises the rank (@def:mtd-flat). @ex:mtd-k4-flats lists the flats by rank.

- Rank 0: the empty set.
- Rank 1: the six sets with one edge.
- Rank 2: the four triangles, such as $\{12, 13, 23\}$, and the three pairs of opposite edges $\{12, 34\}$, $\{13, 24\}$ and $\{14, 23\}$.
- Rank 3: the set of all six edges.

So there are $1, 6, 7, 1$ flats of the ranks $0, 1, 2, 3$, fifteen in total. A set of two edges with a common end, such as $\{12, 23\}$, is not a flat. The edge $13$ closes the cycle $12, 23, 13$, so it does not raise the rank, and $13 \in \operatorname{cl}(\{12, 23\})$.

## The partitions of a set with four elements

A set partition of $\{1, 2, 3, 4\}$ is a set of nonempty disjoint blocks whose union is $\{1, 2, 3, 4\}$. We write $12|34$ for the partition with the blocks $\{1, 2\}$ and $\{3, 4\}$, and $1|2|3|4$ for the partition into single points. The [[partition-lattice|partition lattice]] $\Pi_4$ orders the partitions by refinement (@def:mob-partition-lattice), and a partition with $k$ blocks has the rank $4 - k$ (@sec:dml-semimodular). The partitions by rank are as follows.

- Rank 0: the partition $1|2|3|4$.
- Rank 1: the six partitions with one block of two points, such as $12|3|4$.
- Rank 2: the four partitions such as $123|4$ and the three partitions $12|34$, $13|24$, $14|23$.
- Rank 3: the partition $1234$ with one block.

Again there are $1, 6, 7, 1$ elements of the ranks $0, 1, 2, 3$. The total $15$ is the Bell number $B_4$ (@def:bell-number).

## Which partition goes with which flat?

Send a set $F$ of edges to the partition $\pi(F)$ of $V$ into the components of the graph $(V, F)$. Then $\pi(F)$ has $c(F)$ blocks, so its rank $4 - c(F)$ is the rank $r(F)$. The triangle $\{12, 13, 23\}$ goes to $123|4$, and the pair $\{12, 34\}$ goes to $12|34$. In the other direction, send a partition $\sigma$ to the set $E(\sigma)$ of the edges whose two ends lie in one block of $\sigma$. @fig:glt-partitions shows the flats of the ranks 1 and 2 with their partitions.

The two maps undo each other on flats. First, $E(\sigma)$ is a flat for each partition $\sigma$. An edge $uv$ outside $E(\sigma)$ joins two blocks of $\sigma$. Each block is connected in $(V, E(\sigma))$, so these blocks are two components, and the edge $uv$ joins them. Then $c$ goes down by one and the rank goes up by one. The components of $(V, E(\sigma))$ are the blocks of $\sigma$, so $\pi(E(\sigma)) = \sigma$.

Second, $E(\pi(F)) = F$ for each flat $F$. Each edge of $F$ has its ends in one component, so $F \subseteq E(\pi(F))$. Conversely, let $uv$ be an edge with $u$ and $v$ in one component of $(V, F)$. Then a path of edges of $F$ goes from $u$ to $v$. If $uv \notin F$, this path and $uv$ form a cycle, so $uv$ does not raise the rank, and $uv \in \operatorname{cl}(F) = F$. This is a contradiction, so $uv \in F$.

Both maps keep the order. If $F \subseteq G$, each component of $(V, F)$ lies inside a component of $(V, G)$, so $\pi(F) \le \pi(G)$. If $\sigma \le \tau$, each block of $\sigma$ lies in a block of $\tau$, so $E(\sigma) \subseteq E(\tau)$. Hence the flats of $M(K_4)$, ordered by inclusion, form a poset isomorphic to $\Pi_4$. Nothing in the argument needs four vertices, and @sec:glt-examples does the same for every graph.

A set of edges that is not a flat also has a partition. The set $\{12, 23\}$ goes to $123|4$, the same partition as its closure $\{12, 13, 23\}$. Many sets of edges have one partition, and the flat is the largest of them.

## What the two orders have in common

Two laws hold in both orders. First, each element is a join of elements of rank 1. A flat is the join of the flats $\{e\}$ for its edges $e$, and a partition is the join of the partitions that merge two points of one block. Second, the rank obeys the inequality $\rho(x) + \rho(y) \ge \rho(x \vee y) + \rho(x \wedge y)$ of @thm:dml-semimodular. @prop:dml-partitions proves the inequality for $\Pi_n$, and @fig:dml-partitions shows that it can be strict. @sec:glt-flats shows that these two laws describe the orders of flats exactly.

The numbers in these orders also agree with the colorings of $K_4$. The number of proper colorings of $K_4$ with $t$ colors is $t(t - 1)(t - 2)(t - 3)$. Divided by $t$, it is
$$ (t - 1)(t - 2)(t - 3) = t^3 - 6 t^2 + 11 t - 6 . $$ {#eq:glt-k4-poly}
Here $6$ is the number of flats of rank 1, and $-6 = \mu(\hat{0}, \hat{1})$ in $\Pi_4$ (@thm:mob-partition-lattice). @sec:glt-characteristic explains each coefficient as a sum of Möbius values, and @sec:glt-broken-circuits counts it with sets of edges.

::: check chk:glt-opening

1. Which partition goes with the flat $\{13, 24\}$, and which flat goes with $14|2|3$?
2. Find the closure of $\{12, 13, 24\}$, and the partition of its components.
3. Find all sets of edges whose partition is $123|4$. Which of them are flats?
:::
