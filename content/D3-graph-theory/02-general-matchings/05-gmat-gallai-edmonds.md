---
title: The Gallai-Edmonds structure theorem
---

A graph can have many maximum matchings and many barriers. Gallai and Edmonds found one partition of the vertices that all maximum matchings respect, and one barrier that comes from it.

## The sets D, A and C

::: definition def:gmat-gallai-edmonds-sets (Gallai-Edmonds sets)
Let $G$ be a graph. The set $D(G)$ holds the vertices that some maximum matching of $G$ misses. The set $A(G)$ holds the vertices outside $D(G)$ with a neighbour in $D(G)$. The set $C(G)$ holds all other vertices. The partition $D(G), A(G), C(G)$ is the **Gallai-Edmonds decomposition** of $G$.
:::

::: lean def:gmat-gallai-edmonds-sets
:::

We write $D$, $A$ and $C$ when the graph is clear, and $c(D)$ for the number of components of $G[D]$. If $G$ has a perfect matching, then $D = A = \emptyset$ and $C = V(G)$. If $G$ is factor-critical, then $D = V(G)$. A vertex of $A$ or $C$ is covered by every maximum matching. @fig:gmat-gallai-edmonds shows the three sets.

::: figure fig:gmat-gallai-edmonds {fig=d3-gmat-gallai-edmonds width=0.65}
The Gallai-Edmonds sets of a graph with eleven vertices. The set $D$ has the triangle $d_1 d_2 d_3$ and the single vertices $d_4$ and $d_5$. The set $A$ is $\{a_1, a_2\}$, and $C$ is the 4-cycle $c_1 c_2 c_3 c_4$.
:::

::: theorem thm:gmat-gallai-edmonds (Gallai-Edmonds structure theorem) {lean="none: rests on Gallai's lemma and the Tutte-Berge formula; the proof is long"}
Let $G$ be a graph with $n$ vertices and the sets $D$, $A$ and $C$.

1. Every component of $G[D]$ is factor-critical.
2. The graph $G[C]$ has a perfect matching.
3. The odd components of $G - A$ are the components of $G[D]$, and $A$ is a barrier. So $\nu(G) = \bigl( n - c(D) + \lvert A \rvert \bigr)/2$.
4. Every maximum matching of $G$ consists of a near-perfect matching of each component of $G[D]$, a perfect matching of $G[C]$, and one edge at each vertex of $A$. These edges go to $D$, into different components of $G[D]$.
:::

Here a near-perfect matching of a graph with an odd number of vertices covers all but one vertex. The proof removes the vertices of $A$ one at a time. The next lemma says that this changes neither $D$ nor $C$.

::: lemma lem:gmat-stability (Stability lemma) {lean="none: needs the Gallai-Edmonds sets D, A and C, which are not in Mathlib"}
Let $a \in A(G)$. Then $\nu(G - a) = \nu(G) - 1$, and
$$ D(G - a) = D(G), \qquad A(G - a) = A(G) - a, \qquad C(G - a) = C(G) . $$
:::

The proof is @exr:gmat-stability.

::: proof (Proof of @thm:gmat-gallai-edmonds)
Apply @lem:gmat-stability to the vertices of $A$, one at a time. The graph $G' = G - A$ has $D(G') = D$, $A(G') = \emptyset$, $C(G') = C$ and $\nu(G') = \nu(G) - \lvert A \rvert$. Since $A(G')$ is empty, no edge of $G'$ joins $D$ to $C$. So each component of $G'$ lies in $D$ or in $C$.

A maximum matching of $G'$ consists of maximum matchings of its components. Let $K$ be a component of $G'$ inside $D$. Each vertex of $K$ is missed by some maximum matching of $G'$, so it is missed by some maximum matching of $K$. By @lem:gmat-gallai, $K$ is factor-critical. So the components of $G[D]$ are the components of $G'$ inside $D$, and they are factor-critical. This is the first part. A maximum matching of $G'$ covers every vertex of $C$, so the components of $G'$ inside $C$ have perfect matchings. This is the second part.

Count the edges: $\nu(G') = \bigl( \lvert D \rvert - c(D) + \lvert C \rvert \bigr)/2 = \bigl( n - \lvert A \rvert - c(D) \bigr)/2$. So $\nu(G) = \bigl( n + \lvert A \rvert - c(D) \bigr)/2$. The odd components of $G - A$ are the $c(D)$ components of $G[D]$, so $2\nu(G) = n - \operatorname{odd}(G - A) + \lvert A \rvert$. By @cor:gmat-barrier-maximum, $A$ is a barrier. This is the third part. The second part of that corollary, for the barrier $A$, is the fourth part.
:::

::: example
In @fig:gmat-gallai-edmonds, $\nu = (11 - 3 + 2)/2 = 5$. The matching $\{a_1 d_4, a_2 d_5, d_2 d_3, c_1 c_2, c_3 c_4\}$ misses $d_1$, and $\{a_1 d_1, a_2 d_4, d_2 d_3, c_1 c_2, c_3 c_4\}$ misses $d_5$. The edges $a_1 c_1$ and $a_2 c_4$ lie in no maximum matching, by the fourth part.
:::

The theorem turns @thm:gmat-tutte-berge into a picture. The set $A$ is a canonical barrier: each vertex of $A$ must use one odd component, and each odd component left over costs one free vertex. @sec:gmat-blossom computes $D$, $A$ and $C$ from one maximum matching.

::: check chk:gmat-gallai-edmonds
1. Find $D$, $A$ and $C$ for the star $K_{1,3}$ and for the path $P_4$.
2. A graph has $D$ made of two triangles, $A = \{a\}$, and $C$ a single edge. Find $\nu$ by the third part of the theorem.
3. In @fig:gmat-gallai-edmonds, find a maximum matching that misses $d_2$.
:::
