---
title: Thresholds of subgraphs
---

The mean number of triangles in $G(n, p)$ is about $n^3 p^3 / 6$, and Chapter 3 found the threshold $n^{-2/3}$ of $K_4$ with the variance. For a general graph $H$ the mean can mislead, and the right quantity is the density of the densest part of $H$.

## Density and balanced graphs

A graph $H$ has $v_H$ vertices and $e_H$ edges.

::: definition def:gnp-max-density (Maximum density)
Let $H$ be a graph with $v_H \ge 1$. Its *density* is $d(H) = e_H / v_H$, and its *maximum density* is
$$ m(H) = \max \Big\{ \frac{e_{H'}}{v_{H'}} : H' \subseteq H, \ v_{H'} \ge 1 \Big\} . $$ {#eq:gnp-max-density}
:::

::: lean def:gnp-max-density
:::

So $m(H) \ge d(H)$, and $m(H)$ is the largest $e_H(S)/\lvert S \rvert$ over nonempty vertex sets $S$, with $e_H(S)$ the number of edges inside $S$.

::: definition def:gnp-balanced (Balanced and strictly balanced graphs)
Let $H$ be a graph with at least one edge.

1. $H$ is a **balanced graph** if $m(H) = d(H)$, that is, no subgraph is denser than $H$.
2. $H$ is a **strictly balanced graph** if $d(H') < d(H)$ for every subgraph $H' \ne H$ with $v_{H'} \ge 1$.
:::

::: lean def:gnp-balanced
:::

::: example ex:gnp-balanced-families (Trees, cycles and complete graphs)
These three families are strictly balanced.

1. A tree $T$ with $k \ge 2$ vertices has $d(T) = (k - 1)/k$. A proper subgraph with $j < k$ vertices has at most $j - 1$ edges, and $(j - 1)/j < (k - 1)/k$; with $j = k$ it has fewer edges.
2. A cycle $C_k$ has $d(C_k) = 1$. A proper subgraph with $j$ vertices is a forest, with density at most $(j - 1)/j < 1$.
3. $K_k$ with $k \ge 2$ has $d(K_k) = (k - 1)/2$. A subgraph with $j < k$ vertices has density at most $(j - 1)/2 < (k - 1)/2$; with $j = k$ a proper subgraph has fewer edges.
:::

## The threshold of a subgraph

A copy of $H$ is a subgraph isomorphic to $H$. If $H$ has $a_H$ automorphisms, each copy in $K_n$ arises from $a_H$ injective maps $V(H) \to [n]$, so $K_n$ contains
$$ N_H = \frac{n^{\underline{v_H}}}{a_H} $$
copies, with $n^{\underline{v}} = n (n - 1) \cdots (n - v + 1)$. For $n \ge 2 v_H$ each factor is at least $n/2$, and $a_H \le v_H!$, so
$$ \frac{n^{v_H}}{2^{v_H} \, v_H!} \le N_H \le n^{v_H} . $$ {#eq:gnp-copies-count}
Let $X_H$ be the number of copies of $H$ in $G(n, p)$. Then $\mathbb{E} X_H = N_H \, p^{e_H}$.

::: theorem thm:gnp-subgraph-threshold (The threshold of a subgraph) {lean="none: first and second moments of subgraph counts in `G(n, p)`; the proof is long"}
Let $H$ be a graph with at least one edge, and let $m = m(H)$. Then $n^{-1/m}$ is a threshold function for the property that $G(n, p)$ contains a copy of $H$:

1. if $p \, n^{1/m} \to 0$, then $\mathbb{P}(X_H > 0) \to 0$;
2. if $p \, n^{1/m} \to \infty$, then $\mathbb{P}(X_H > 0) \to 1$.
:::

::: proof
Here $p \, n^{1/m} \to 0$ or $\infty$ exactly when $n p^m$ does.

Part 1, the first moment. Let $H' \subseteq H$ have $e_{H'} = m \, v_{H'}$. A copy of $H$ contains a copy of $H'$, so by @thm:markov-inequality and @eq:gnp-copies-count,
$$ \mathbb{P}(X_H > 0) \le \mathbb{P}(X_{H'} > 0) \le \mathbb{E} X_{H'} \le n^{v_{H'}} p^{e_{H'}} = (n p^m)^{v_{H'}} \to 0 . $$

Part 2, the second moment. Write $X_H = \sum_A I_A$ over the copies $A$ of $H$ in $K_n$. If $A$ and $B$ have no common edge, $I_A$ and $I_B$ are independent. Otherwise the covariance is at most $\mathbb{E}[I_A I_B]$. With $K$ the graph of common edges,
$$ \operatorname{Var} X_H \le \sum_{A, B \text{ share an edge}} \mathbb{E}[I_A I_B] = \sum_{A, B \text{ share an edge}} p^{2 e_H - e_K} . $$
Let $s \ge 2$ be the number of common vertices. $K$ is a subgraph of $H$ on at most $s$ vertices, so $e_K \le m s$ and $p^{-e_K} \le p^{-ms}$.

With $v = v_H$, there are $N_H$ choices of $A$, then at most $\binom{v}{s} n^{v - s}$ vertex sets for $B$, each with at most $v!$ copies. By @thm:chebyshev-inequality,
$$ \mathbb{P}(X_H = 0) \le \frac{\operatorname{Var} X_H}{(\mathbb{E} X_H)^2} \le \sum_{s = 2}^{v} \frac{N_H \binom{v}{s} n^{v - s} v! \, p^{2 e_H - ms}}{N_H^2 \, p^{2 e_H}} = \sum_{s = 2}^{v} \binom{v}{s} \frac{v! \, n^{v - s}}{N_H \, p^{ms}} . $$
For $n \ge 2v$, @eq:gnp-copies-count gives $N_H \ge n^v / (2^v v!)$, and the sum is at most
$$ \sum_{s = 2}^{v} \binom{v}{s} \, 2^v (v!)^2 \, (n p^m)^{-s} \to 0 , $$
since $v$ is fixed and $n p^m \to \infty$.
:::

For a balanced graph the threshold $n^{-v_H / e_H}$ is where $\mathbb{E} X_H$ goes from 0 to infinity. So a cycle appears at $1/n$, a tree with $k$ vertices at $n^{-k/(k - 1)}$, and $K_k$ at $n^{-2/(k - 1)}$.

::: example ex:gnp-unbalanced (A graph that is not balanced)
Let $H$ be the graph of @fig:gnp-density. Then $d(H) = 4/3$ and $m(H) = 3/2$, so the threshold is $n^{-2/3}$, the threshold of its $K_4$. At $p = n^{-0.7}$ the mean number of copies of $H$ is of order $n^6 p^8 = n^{0.4} \to \infty$. But the mean number of $K_4$ is of order $n^4 p^6 = n^{-0.2} \to 0$, so whp there is no copy of $H$. A rare $K_4$ carries about $(np)^2 = n^{0.6}$ pendant paths.
:::

::: figure fig:gnp-density {fig=d4-gnp-density width=1}
(a) $H$ is $K_4$ with a path of two edges. (b) The points $(\lvert S \rvert, e_H(S))$ for the vertex sets $S$, with the lines of slope $d(H) = 4/3$ and $m(H) = 3/2$; no point lies above the second.
:::

::: pitfall pit:gnp-mean-count (A large mean does not give a copy)
$\mathbb{E} X \to \infty$ does not imply $\mathbb{P}(X > 0) \to 1$: a small event can carry a huge count. Before you use the mean to locate a threshold, check that no subgraph is denser than the whole graph.
:::

## At the threshold

::: remark rem:gnp-poisson-copies (The Poisson limit at the threshold)
Let $H$ be strictly balanced, with $v = v_H$ and $e = e_H$, and let $p = c \, n^{-v/e}$ with a constant $c > 0$. Then $\mathbb{E} X_H \to \lambda = c^e / a_H$, and $X_H$ tends in law to the Poisson law with mean $\lambda$. The proof uses @prop:gnp-factorial-moments, as @prop:gnp-cycles-poisson does for cycles; we do not give it here. If $H$ is not strictly balanced, the limit need not be Poisson.
:::

For a strictly balanced $H$, overlapping copies are rare, so the copies behave like independent rare events.

::: check chk:gnp-subgraphs
1. Find $m(H)$ and the threshold for the path $P_4$ with 4 vertices and 3 edges.
2. Is $K_{2,3}$ strictly balanced? Find the threshold of its appearance.
3. At $p = n^{-1/2}$, does $G(n, p)$ contain a $K_4$ whp? Does it contain a $K_5$?
:::
