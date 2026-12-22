---
title: Factors and factorizations
---

A perfect matching is a spanning subgraph in which each vertex has degree 1. This section names the spanning subgraphs with a fixed degree and the ways to split a graph into them.

## Factors

::: definition def:fctr-factor (Factor)
A **factor** of a graph $G$ is a spanning subgraph of $G$, that is, a subgraph $H$ with $V(H) = V(G)$.
:::

::: lean def:fctr-factor
:::

A factor is given by its set of edges, and we often identify the two.

::: definition def:fctr-k-factor ($k$-factor)
Let $k \ge 0$. A **k-factor** of $G$ is a factor of $G$ in which every vertex has degree $k$.
:::

::: lean def:fctr-k-factor
:::

The edges of a 1-factor form a perfect matching, and each perfect matching is the edge set of a 1-factor. A 2-factor is a set of disjoint cycles that together pass through all vertices. A Hamiltonian cycle is a 2-factor with one cycle. A $k$-factor of a graph with $n$ vertices has $kn/2$ edges, so $kn$ is even. In particular a graph with an odd number of vertices has no 1-factor.

::: definition def:fctr-factorization (Factorization)
A *factorization* of $G$ is a set of factors of $G$ whose edge sets partition $E(G)$. A **1-factorization** is a factorization into 1-factors, and a **2-factorization** is a factorization into 2-factors. A graph is *1-factorable* or *2-factorable* when it has one.
:::

::: lean def:fctr-factorization
:::

A graph with a $k$-factorization is regular, and its degree is a multiple of $k$. A 1-factorization of an $r$-regular graph is the same as an edge coloring with $r$ colors: each color class is a perfect matching. So an $r$-regular graph $G$ is 1-factorable if and only if $\chi'(G) = r$. Chapter 6 studies edge colorings in this light.

## Complete graphs and bipartite graphs

The tournament of @fig:fctr-opening is a 1-factorization of $K_6$. The same construction works for all even complete graphs.

::: theorem thm:fctr-complete-one-factorization (Complete graphs of even order) {lean="none: Mathlib has no 1-factorizations; the explicit construction is long"}
For every $n \ge 1$ the complete graph $K_{2n}$ has a 1-factorization.
:::

::: proof
@prop:col-round-robin gives an edge coloring of $K_{2n}$ with $2n - 1$ colors. Each color class is a matching, so it has at most $n$ edges. There are $n(2n - 1)$ edges in $2n - 1$ classes, so each class has exactly $n$ edges and is a perfect matching.

Here is the coloring in explicit form. Take the vertices $\infty$ and $0, 1, \dots, 2n - 2$, with arithmetic modulo $2n - 1$. The factor $F_i$ for $i = 0, \dots, 2n - 2$ has the edge $\infty i$ and the edges $\{i - j, i + j\}$ for $j = 1, \dots, n - 1$. An edge $ab$ with $a, b \ne \infty$ lies in $F_i$ when $a + b \equiv 2i$. Since $2n - 1$ is odd, 2 has an inverse modulo $2n - 1$, so there is exactly one such $i$. The edge $\infty a$ lies only in $F_a$.
:::

The proof of the next theorem removes one perfect matching at a time.

::: theorem thm:fctr-regular-bipartite (Kőnig) {lean="none: Mathlib has Hall's theorem, but the induction on k that removes one perfect matching at a time is long"}
Let $k \ge 1$. Every $k$-regular bipartite graph has a 1-factorization.
:::

::: proof
Induction on $k$. By @cor:match-regular the graph $G$ has a perfect matching $M$. Then $G - M$ is a $(k - 1)$-regular bipartite graph. For $k = 1$ it has no edges, and $\{M\}$ is the factorization. For $k \ge 2$ it has a 1-factorization by induction, and $M$ completes it.
:::

The proof of @cor:match-regular counts edges and does not use that the graph is simple. So the theorem also holds for bipartite multigraphs.

A regular graph that is not bipartite need not be 1-factorable, even when it has a 1-factor. The Petersen graph of @fig:fctr-every-edge is cubic and has a perfect matching, but it has no 1-factorization. Chapter 6 proves this by edge colorings. In @sec:fctr-petersen a bridge gives a simpler obstacle.

::: check chk:fctr-factors
1. Write down the round of @fig:fctr-opening that contains the edge $5\,2$.
2. Let $G$ be a $k$-regular bipartite graph with sides $X$ and $Y$ and $k \ge 1$. Show that $\lvert X \rvert = \lvert Y \rvert$.
3. For which $n$ and $r$ can an $r$-regular graph with $n$ vertices have a 1-factor?
:::
