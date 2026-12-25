---
title: Matchings and vertex covers
---

## Matchings

::: definition def:matching (Matching)
A **matching** in a graph $G$ is a set $M$ of edges of $G$ such that no two edges of $M$ have a common end. A vertex is [covered]{.idx} by $M$ when it is an end of an edge of $M$, and [free]{.idx} otherwise.
:::

::: lean def:matching
:::

A matching with the largest number of edges is a [maximum matching]{.idx}, and its size is written $\nu(G)$. A matching is [maximal]{.idx} when no edge of $G$ can be added to it. Each maximum matching is maximal, but the converse fails: in the path $(a, b, c, d)$ the matching $\{bc\}$ is maximal, and $\{ab, cd\}$ is larger.

In @fig:matching the sides are $X = \{x_1, \dots, x_5\}$ and $Y = \{y_1, \dots, y_5\}$, and the neighbourhoods are
$$ N(x_1) = \{y_1, y_2\}, \quad N(x_2) = \{y_1, y_3\}, \quad N(x_3) = \{y_2, y_4, y_5\}, \quad N(x_4) = \{y_1\}, \quad N(x_5) = \{y_1, y_3\} . $$
The matching $\{x_1 y_2, x_2 y_3, x_3 y_4, x_4 y_1\}$ has 4 edges. We shall see soon why no matching has 5.

::: definition def:perfect-matching (Perfect matching)
A matching $M$ in a graph $G$ is a **perfect matching** when it covers every vertex of $G$.
:::

::: lean def:perfect-matching
:::

A perfect matching of a graph with $n$ vertices has $n/2$ edges, so $n$ must be even. In a bipartite graph with the sides $X$ and $Y$ we often ask for less: a matching that covers $X$. It has $\lvert X \rvert$ edges, and it is perfect when $\lvert X \rvert = \lvert Y \rvert$.

::: example ex:match-count-perfect (Counting perfect matchings)
The complete bipartite graph $K_{n,n}$ has $n!$ perfect matchings: the partner of $x_1$ can be chosen in $n$ ways, then the partner of $x_2$ in $n - 1$ ways, and so on. A perfect matching of $K_{n,n}$ is the same thing as a bijection from $X$ to $Y$. The complete graph $K_{2n}$ has
$$ (2n - 1)(2n - 3) \cdots 3 \cdot 1 = \frac{(2n)!}{2^n \, n!} $$
perfect matchings: the smallest vertex has $2n - 1$ choices of a partner, and the rest is a perfect matching of $K_{2n-2}$. For $K_4$ there are 3, the three ways to split four people into two pairs.
:::

## Vertex covers

To show that a matching is maximum, a list of all matchings is too long. A different object gives a short proof.

::: definition def:vertex-cover (Vertex cover)
A **vertex cover** of a graph $G$ is a set $C$ of vertices of $G$ such that each edge of $G$ has at least one end in $C$.
:::

::: lean def:vertex-cover
:::

The smallest size of a vertex cover is written $\beta(G)$. The set of all vertices is a vertex cover, and so is the set of all vertices but one. In @fig:matching the set $\{x_1, x_3, y_1, y_3\}$ is a vertex cover: the edges at $x_1$ and $x_3$ have an end in it, and each of $x_2$, $x_4$ and $x_5$ has all its neighbours among $y_1$ and $y_3$.

::: proposition prop:match-weak-duality (Matchings are no larger than covers)
Let $M$ be a matching and $C$ a vertex cover of a graph $G$. Then $\lvert M \rvert \le \lvert C \rvert$. So $\nu(G) \le \beta(G)$.
:::

::: proof
Each edge of $M$ has an end in $C$. Choose such an end for each edge of $M$. Two edges of $M$ have no common end, so the chosen vertices are different. So $C$ has at least $\lvert M \rvert$ elements.
:::

::: lean prop:match-weak-duality
:::

The proposition gives a certificate. If a matching $M$ and a vertex cover $C$ have the same size, then no matching is larger than $M$ and no cover is smaller than $C$. In @fig:matching the matching of size 4 and the cover of size 4 prove each other optimal, so $\nu(G) = \beta(G) = 4$, and no matching covers all of $X$.

For other graphs the two numbers can differ. In the cycle $C_5$ a matching has at most 2 edges, since 3 edges would need 6 ends. A vertex cover needs 3 vertices, since 2 vertices touch at most 4 of the 5 edges. So $\nu(C_5) = 2 < 3 = \beta(C_5)$. In the complete graph $K_n$, $\nu(K_n) = \lfloor n/2 \rfloor$, but $\beta(K_n) = n - 1$: if two vertices are outside a set $C$, the edge between them is not covered. @sec:konig-theorem proves that the gap never occurs in a bipartite graph.

::: pitfall pit:match-greedy (A maximal matching need not be maximum)
The greedy rule "take any edge whose ends are both free, until there is none" gives a maximal matching, but not always a maximum one. In @fig:matching, the greedy choice $x_1 y_1$, $x_2 y_3$, $x_3 y_2$ stops with 3 edges: the vertices $x_4$ and $x_5$ have all their neighbours covered. @exr:match-greedy-half shows that a maximal matching has at least half the size of a maximum one, and @sec:augmenting-paths shows how to improve it.
:::

::: check chk:match-basics
1. Find $\nu$ and $\beta$ for the path $P_5$ and the cycle $C_6$.
2. How many perfect matchings do $K_{3,3}$ and $K_6$ have?
3. Show that $\nu(K_{1,n}) = \beta(K_{1,n}) = 1$ for the star. Find $\nu$ and $\beta$ for the triangle $K_3$.
:::
