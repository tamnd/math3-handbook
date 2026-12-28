---
title: One problem inside another
---

## Translate, solve, translate back

A routine solves one problem, and you have another one. Often you can translate your instance, let the routine work, and turn its answer back. D12 used [[polynomial-time-reduction|reductions]] to prove that a problem is hard (@def:npc-reduction). Here we use them to solve problems, so we also need the way back for the solutions.

## Matchings of largest weight

Two questions about matchings look different. The first one asks for a matching of the largest total weight, which can leave vertices free. The second one asks for a perfect matching of the smallest cost.

Start with a triangle $x, y, z$ with the weights $xy = 5$, $yz = 4$ and $xz = 3$. A matching has at most one edge, so the largest weight is 5. No perfect matching exists, since three is odd. How can a routine for perfect matchings help? Take a second copy $x', y', z'$ of the triangle, and join each vertex to its copy. The vertex $z$ that stays free can now be matched to $z'$, and $x'y'$ copies the edge $xy$. So the six vertices have the perfect matching $xy$, $x'y'$, $zz'$.

::: proposition prop:gopt-matching-transform (Largest weight and perfect matchings) {lean="none: Mathlib has no matchings with weights"}
1. Let $G$ have $n$ vertices and $m$ edges with weights $w(e)$. Let $G_2$ consist of two copies of $G$ and an edge $vv'$ from each vertex $v$ to its copy $v'$. An edge $e$ of the first copy has the cost $-w(e)$, and all other edges have the cost 0. Then $G_2$ has $2n$ vertices, $2m + n$ edges and a perfect matching, and
$$
\begin{aligned} & \min \{ \text{cost of a perfect matching of } G_2 \} \\ & \qquad = - \max \{ w(M) : M \text{ is a matching of } G \} . \end{aligned}
$$
The edges of an optimal perfect matching in the first copy form a matching of $G$ of the largest weight.
2. Let $G$ have $n$ vertices and edges with costs $c(e)$. Put $K = 1 + \sum_{e} \lvert c(e) \rvert$, and give each edge the weight $K - c(e)$. Let $M$ be a matching of the largest weight. If $M$ has $n / 2$ edges, it is a perfect matching of the smallest cost. Otherwise $G$ has no perfect matching.
:::

::: proof
*Part 1.* The edges $vv'$ are a perfect matching of $G_2$. Let $M$ be a matching of $G$. Take $M$ in the first copy, the same edges in the second copy, and the edge $vv'$ for each vertex $v$ that $M$ leaves free. This is a perfect matching $N$ of $G_2$ with the cost $-w(M)$. So the minimum on the left is at most the number on the right.

Now let $N$ be any perfect matching of $G_2$. Its edges in the first copy form a matching $M$ of $G$. All other edges of $N$ cost nothing, so the cost of $N$ is $-w(M)$. This gives the other inequality. It also shows that an optimal $N$ gives an optimal $M$.

*Part 2.* Let $M_1$ and $M_2$ be matchings, and let $M_2$ have more edges than $M_1$. The new weight of a matching is $K$ times its number of edges, minus its cost. So the weight of $M_2$ minus the weight of $M_1$ is at least
$$
K - c(M_2) + c(M_1) = K - c(M_2 \setminus M_1) + c(M_1 \setminus M_2) \ge K - \sum_{e} \lvert c(e) \rvert = 1 .
$$
Hence a matching of the largest weight has the largest possible number of edges. If $G$ has a perfect matching, this number is $n/2$. Then $M$ is perfect, and among the perfect matchings, which all have the weight $K n / 2 - c$, it has the smallest cost $c$. If $G$ has no perfect matching, then $M$ has fewer than $n/2$ edges.
:::

The weights and the costs can be negative in both parts, and $G$ can have parallel edges. The size of $K$ is at most about twice the size of the input, so the second translation makes no long numbers.

For the pairs of the four towns in @sec:gopt-instance, the sum of the costs is 34, so $K = 35$. The weights are 30, 29, 30, 30, 31 and 26 for AB, AC, AH, BC, BH and CH. The largest weight of two disjoint pairs is $29 + 31 = 30 + 30 = 60 = 2 \cdot 35 - 10$, and 10 is the smallest cost of @sec:gopt-instance. Chapter 5 gives an algorithm for one of the two problems, and so it solves both.

## Walks through all towns

A driver would ask the tour question in another way: what is the shortest [[walk|walk]] on the roads that starts and ends in the same town and visits every town at least once? The driver may go through a town twice. In the network on the left of @fig:gopt-closure this is necessary. The town T has only one road, so no tour on the roads exists.

::: figure fig:gopt-closure {fig=c7-gopt-closure width=0.95}
Left: five towns with five roads and their lengths. The arrows show the closed walk P, Q, T, Q, R, S, P of length 15, which uses the road QT twice. Right: the metric closure of this network. Each pair of towns has an edge with the length of a shortest way. The thick edges are the tour P, Q, T, R, S, also of length 15.
:::

Let $G$ be a connected graph with costs $c(e) \ge 0$. The **metric closure of a graph** $G$ is the [[complete-graph|complete graph]] on the vertices of $G$. In it the edge $uv$ has the cost $d(u, v)$, the smallest cost of a path from $u$ to $v$ in $G$.

These costs satisfy the [[triangle-inequality|triangle inequality]] $d(u, w) \le d(u, v) + d(v, w)$, because a path from $u$ to $v$ and one from $v$ to $w$ give a walk from $u$ to $w$. If some costs are 0, two different vertices can have the distance 0. The algorithm of Floyd and Warshall computes all distances with $O(n^3)$ steps.

::: proposition prop:gopt-metric-closure (Closed walks and tours) {lean="none: Mathlib has no metric closure of a weighted graph"}
Let $G$ be a connected graph with $n \ge 3$ vertices and costs $c(e) \ge 0$.

1. Let $W$ be a closed walk in $G$ that visits every vertex. The order of the first visits is a tour of the metric closure, and its cost is at most the cost of $W$.
2. Let $C$ be a tour of the metric closure. Replace each edge $uv$ of $C$ by a path from $u$ to $v$ in $G$ of cost $d(u, v)$. The result is a closed walk in $G$ that visits every vertex, and it has the same cost as $C$.

So the smallest cost of a closed walk through all vertices of $G$ equals the smallest cost of a tour of the metric closure.
:::

::: proof
*Part 1.* Let $v_1, \dots, v_n$ be the vertices in the order of their first visits, where $W$ starts and ends in $v_1$. Each vertex occurs once in this list, so $v_1, \dots, v_n, v_1$ is a tour. Cut $W$ at the first visits. The piece from $v_i$ to $v_{i+1}$ is a walk in $G$, and so is the last piece from $v_n$ back to $v_1$. Since the costs are nonnegative, a walk from $u$ to $v$ costs at least $d(u, v)$. The pieces together are $W$. Add the $n$ inequalities.

*Part 2.* The paths fit together, since each one starts where the one before it ends. The walk passes every vertex, because the tour does. Its cost is the sum of the distances, which is the cost of $C$.

Tours are finitely many, so the smallest cost $t$ of a tour exists. By part 2 there is a closed walk of cost $t$ through all vertices. By part 1 no such walk costs less.
:::

In the network of @fig:gopt-closure the first visits of the walk P, Q, T, Q, R, S, P have the order P, Q, T, R, S. The tour uses the pair TR of cost 3, which stands for the way T, Q, R. For the eight towns the shortest tour A, B, C, F, G, D, E, H uses only pairs that are roads, so here a driver does not have to visit a town twice.

The condition $c \ge 0$ is necessary. If an edge has a negative cost, a walk can go back and forth along it as often as it wants, and no shortest walk exists. If $G$ is not connected, there is no closed walk through all vertices, and the closure would have infinite distances.

A method for tours with the triangle inequality is now a method for closed walks in every connected network, and Chapter 12 uses this. If the walk has to visit only some of the towns, take the metric closure and keep only these towns (@exr:gopt-some-towns).

::: pitfall pit:gopt-ratio-transform (A translation can lose the ratio)
Part 2 of @prop:gopt-matching-transform keeps optimal solutions. It does not keep a ratio. In the example with $K = 35$, the pairs AB and CH have the weight 56, which is more than 0.93 of the largest weight 60. Their cost is 14 against 10. The large constant hides the difference of the costs. Check for each translation what happens to solutions that are only near to the best.
:::

::: check chk:gopt-transform
1. How many vertices and edges has $G_2$ for the map with its eight towns and twelve roads?
2. In part 2 of @prop:gopt-matching-transform, let $G$ be a path with three edges of costs 1, 10 and 1, but put $K = 0$. Which matching has the largest weight?
3. Compute the distances of S and T and of Q and S in the network of @fig:gopt-closure.
:::
