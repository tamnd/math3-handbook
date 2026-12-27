---
title: The postman
---

A postman starts in the town A of our map. She must go along each of the twelve roads at least once and come back to A. All roads together have 57 km. Is there a walk with 57 km? It would use each road exactly once.

Count the roads at each town. When the walk visits a town, it comes in and goes out. So a walk that uses each road once needs an even number of roads at each town. But A, D, E and H have three roads each. So the postman must use some roads twice. Which ones?

## T-joins

Let $J$ be the set of the roads that she uses twice. If we draw each of these roads a second time, all towns must have an even degree. So $J$ must have an odd number of roads at A, D, E and H, and an even number at each other town.

::: definition def:wmat-t-join (T-join) {lean="none: Mathlib has the degree sum formula, but no T-joins"}
Let $G = (V, E)$ be a graph and $T \subseteq V$. A set $J \subseteq E$ is a **T-join** if $T$ is the set of all vertices of odd degree in the graph $(V, J)$.
:::

Two examples are already known. The edges of a path from $s$ to $t \ne s$ are a $T$-join for $T = \{s, t\}$. A perfect matching is a $T$-join for $T = V$. The empty set is a $T$-join for $T = \emptyset$, and so is each cycle.

::: figure fig:wmat-t-join {fig=c7-wmat-t-join width=0.8}
A $T$-join in a grid, drawn thick. The four filled squares are the vertices of $T$. The $T$-join consists of a solid path, a dashed path and a dotted cycle, without common edges. A path may go through a vertex of the other path or of the cycle.
:::

We write $X \mathbin{\triangle} Y$ for the set of all elements that are in exactly one of the sets $X$ and $Y$. We use one rule again and again:
$$ J \text{ is a } T\text{-join and } J' \text{ is a } T'\text{-join} \implies J \mathbin{\triangle} J' \text{ is a } (T \mathbin{\triangle} T')\text{-join} . $$ {#eq:wmat-join-sum}
For at each vertex the degree in $J \mathbin{\triangle} J'$ is the sum of the two degrees, minus 2 for each common edge.

::: lemma lem:wmat-join-paths (Paths in a T-join) {lean="none: Mathlib has no T-joins"}
Let $J$ be a $T$-join. Then $\lvert T \rvert$ is even in each component of $G$, and $J$ contains $\lvert T \rvert / 2$ paths without common edges that join the vertices of $T$ in pairs.
:::

::: proof
In each component $K$ of the graph $(V, J)$ the sum of the degrees is even. So $K$ contains an even number of vertices of odd degree. A component of $G$ is a union of such components, and this gives the first claim. If $T$ is not empty, take $s \in T$. Its component in $(V, J)$ contains another vertex $t \in T$ and so a path $P$ from $s$ to $t$ in $J$. By @eq:wmat-join-sum the set $J \setminus P = J \mathbin{\triangle} P$ is a $T \setminus \{s, t\}$-join with fewer edges. Go on with it until $T$ is empty.
:::

What is left at the end has only even degrees. @fig:wmat-t-join shows the paths and such a rest.

## A cheapest T-join

For the postman we need a cheapest $T$-join. The lemma tells us what to do. The paths join the vertices of $T$ in pairs, and each path is at least as long as a shortest path. So we look for the best pairs, and this is a cheapest perfect matching.

::: theorem thm:wmat-t-join (Cheapest T-joins) {lean="none: Mathlib has no T-joins"}
Let $G$ be a graph with costs $c \ge 0$, and let $T$ be a set with an even number of vertices in each component of $G$. Let $d(s, t)$ be the length of a shortest path between $s$ and $t$. Let $K$ be the graph on $T$ with an edge $st$ of the cost $d(s, t)$ for each two vertices of $T$ in the same component of $G$. Let $N$ be a cheapest perfect matching of $K$, and choose a shortest path $P_{st}$ for each $st \in N$. Then the symmetric difference of the edge sets of all these paths is a cheapest $T$-join, and its cost is $d(N)$.
:::

::: proof
The graph $K$ has a perfect matching, because $T$ has an even number of vertices in each component. Let $J$ be the symmetric difference of the paths. By @eq:wmat-join-sum it is a $T$-join. Each edge of $J$ is in at least one of the paths, and no cost is negative, so $c(J) \le d(N)$.

Let $J'$ be any $T$-join. By @lem:wmat-join-paths it contains paths without common edges that join the vertices of $T$ in pairs. These pairs form a perfect matching $N'$ of $K$, since the ends of a path are in one component. The other edges of $J'$ cost at least 0. So $c(J') \ge d(N') \ge d(N) \ge c(J)$. This proves that $J$ is a cheapest $T$-join. With $J' = J$ we get $c(J) = d(N)$.
:::

If two of the shortest paths share an edge of positive cost, then the symmetric difference costs less than $d(N)$. The theorem says that this cannot happen for a cheapest matching. The distances take $O(n^3)$ steps by @thm:gra-floyd-warshall. The matching takes $O(\lvert T \rvert^4)$ steps by @thm:wmat-edmonds-weighted. For $T = \{s, t\}$ the theorem gives a shortest path, and for $T = V$ in a complete graph with the triangle inequality it gives a cheapest perfect matching.

*Negative costs.* Now let some costs be negative. Let $N$ be the set of all edges of negative cost, and let $T_N$ be the set of the vertices of odd degree in $(V, N)$. Start with $N$, and correct it. By @eq:wmat-join-sum the set $J$ is a $T$-join if and only if $J \mathbin{\triangle} N$ is a $T \mathbin{\triangle} T_N$-join. For the costs we have
$$ c(J) = c(N) + \sum_{e \in J \triangle N} \lvert c_e \rvert . $$ {#eq:wmat-join-negative}
You can check this for each edge: a negative edge that is missing in $J$ is counted in $c(N)$, and the sum takes it back. So we solve the problem for the set $T \mathbin{\triangle} T_N$ with the costs $\lvert c_e \rvert$, and take the symmetric difference of the answer with $N$. In @exr:wmat-negative-join you find a test for optimal $T$-joins that works for costs of any sign.

::: pitfall pit:wmat-negative-path (Negative edges without a direction)
The distances of @thm:gra-floyd-warshall do not work for undirected edges of negative cost. A program can go back and forth along such an edge and get as low as it likes. The way through $T \mathbin{\triangle} T_N$ avoids this. It is a real use of matchings: a shortest path in an undirected graph with negative edges, but without negative cycles, is a cheapest $T$-join.
:::

## The walk

::: theorem thm:wmat-postman (The walk of the postman) {lean="none: Mathlib has Euler walks, but no T-joins"}
Let $G = (V, E)$ be a connected graph with at least one edge and with lengths $c \ge 0$. Let $T$ be the set of the vertices of odd degree. The least length of a closed walk that uses each edge at least once is
$$ c(E) + \min \{ c(J) : J \text{ is a } T\text{-join} \} . $$ {#eq:wmat-postman}
If $J$ is a cheapest $T$-join, then some closed walk uses the edges of $J$ exactly twice and all other edges exactly once, and it has this length.
:::

::: proof
Let a closed walk use the edge $e$ exactly $k_e \ge 1$ times. It enters each vertex as often as it leaves it. So the sum of $k_e$ over the edges at a vertex is even. Let $J'$ be the set of the edges with even $k_e$. At a vertex $v$ the number of edges of $J'$ has the same parity as the sum of $k_e - 1$ over the edges at $v$. This sum has the same parity as the degree of $v$. So $J'$ is a $T$-join. Each edge of $J'$ is used at least twice, and each other edge at least once. So the length is at least $c(E) + c(J')$, and this is at least the number in @eq:wmat-postman.

Now let $J$ be a cheapest $T$-join. It exists, since $\lvert T \rvert$ is even in a connected graph. Add a parallel copy of each edge of $J$ to $G$. In the new graph each degree is even, and the graph is connected. By @thm:euler-trail it has a closed walk that uses each edge once. In $G$ this is a walk as claimed.
:::

To find such a walk is the **Chinese postman problem**. The name honors Kwan Mei-Ko, who asked the question in 1960 [@kwan1962].

::: example ex:wmat-postman (Twelve roads)
Here $T = \{A, D, E, H\}$. The distances are $d(A, H) = 5$, $d(D, E) = 4$, $d(A, E) = 9$, $d(D, H) = 8$, $d(A, D) = 11$ and $d(E, H) = 4$. The three pairings cost
$$ AH, DE: \ 5 + 4 = 9, \qquad AE, DH: \ 9 + 8 = 17, \qquad AD, EH: \ 11 + 4 = 15 . $$
So the postman uses the roads AH and DE twice, and the walk has $57 + 9 = 66$ km. @fig:wmat-postman shows one: A, H, A, C, D, E, H, B, C, F, G, D, E, B, A.
:::

::: figure fig:wmat-postman {fig=c7-wmat-postman width=0.85}
A shortest walk through all twelve roads. The numbers give the order of the 14 steps, and the arrows give the directions. The roads AH and DE have two numbers each and are drawn as double lines, one solid and one dashed.
:::

::: check chk:wmat-t-join
1. A graph is a path with four vertices, and $T$ has its first and its third vertex. Find all $T$-joins.
2. The postman may start in A and end in any town. Which roads must she use twice now, and how long is the walk?
3. Where does the proof of @thm:wmat-t-join need $c \ge 0$?
4. Why is the graph with the doubled edges connected?
:::
