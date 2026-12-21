---
title: Thresholds of subgraphs
---

When does $G(n, p)$ contain a triangle? The mean number of triangles is $\binom{n}{3} p^3$, about $n^3 p^3 / 6$, which tends to 0 when $p n \to 0$ and to infinity when $p n \to \infty$. Chapter 3 found the threshold $n^{-2/3}$ of $K_4$ with the variance of such counts. For a general graph $H$ the mean can mislead, and the right quantity is the density of the densest part of $H$.

## Density and balanced graphs

For a graph $H$ write $v_H$ for its number of vertices and $e_H$ for its number of edges. A subgraph $H'$ of $H$ has a vertex set in $V(H)$ and an edge set in $E(H)$ whose ends lie in $V(H')$.

::: definition def:gnp-max-density (Maximum density)
Let $H$ be a graph with $v_H \ge 1$. Its *density* is $d(H) = e_H / v_H$, and its *maximum density* is
$$ m(H) = \max \Big\{ \frac{e_{H'}}{v_{H'}} : H' \subseteq H, \ v_{H'} \ge 1 \Big\} . $$ {#eq:gnp-max-density}
:::

Taking $H' = H$ gives $m(H) \ge d(H)$. A densest subgraph can be taken induced, so $m(H)$ is the largest value of $e_H(S)/\lvert S \rvert$ over the nonempty sets $S$ of vertices, where $e_H(S)$ is the number of edges of $H$ inside $S$.

::: definition def:gnp-balanced (Balanced and strictly balanced graphs)
Let $H$ be a graph with at least one edge.

1. $H$ is a **balanced graph** if $m(H) = d(H)$, that is, no subgraph is denser than $H$.
2. $H$ is a **strictly balanced graph** if $d(H') < d(H)$ for every subgraph $H' \ne H$ with $v_{H'} \ge 1$.
:::

Without the condition "at least one edge", every graph with no edges would be balanced, with all densities 0. A strictly balanced graph is balanced.

::: example ex:gnp-balanced-families (Trees, cycles and complete graphs)
These three families are strictly balanced.

1. A tree $T$ with $k \ge 2$ vertices has $d(T) = (k - 1)/k$. A proper subgraph with $j$ vertices is a forest. If $j < k$, it has at most $j - 1$ edges, and $(j - 1)/j < (k - 1)/k$. If $j = k$, it has fewer than $k - 1$ edges.
2. A cycle $C_k$ has $d(C_k) = 1$. A proper subgraph either misses an edge and is a forest, or it misses a vertex and is a forest again. A forest with $j$ vertices has density at most $(j - 1)/j < 1$.
3. The complete graph $K_k$ with $k \ge 2$ has $d(K_k) = (k - 1)/2$. A subgraph with $j < k$ vertices has at most $\binom{j}{2}$ edges and density at most $(j - 1)/2$. A subgraph with $k$ vertices and fewer edges has a smaller density.
:::

## The threshold of a subgraph

A copy of $H$ in a graph $G$ is a subgraph of $G$ isomorphic to $H$. Let $a_H$ be the number of automorphisms of $H$. Each injective map from $V(H)$ to $[n]$ gives a copy of $H$ in $K_n$, and each copy arises from exactly $a_H$ maps. So $K_n$ contains
$$ N_H = \frac{n^{\underline{v_H}}}{a_H} $$
copies of $H$, with the falling factorial $n^{\underline{v}} = n (n - 1) \cdots (n - v + 1)$. For $n \ge 2 v_H$ each factor is at least $n/2$, and $a_H \le v_H!$, so
$$ \frac{n^{v_H}}{2^{v_H} \, v_H!} \le N_H \le n^{v_H} . $$ {#eq:gnp-copies-count}
Let $X_H$ be the number of copies of $H$ in $G(n, p)$. A copy is present when its $e_H$ edges are, so by linearity of expectation $\mathbb{E} X_H = N_H \, p^{e_H}$.

::: theorem thm:gnp-subgraph-threshold (The threshold of a subgraph)
Let $H$ be a graph with at least one edge, and let $m = m(H)$. Then $n^{-1/m}$ is a threshold function for the property that $G(n, p)$ contains a copy of $H$:

1. if $p \, n^{1/m} \to 0$, then $\mathbb{P}(X_H > 0) \to 0$;
2. if $p \, n^{1/m} \to \infty$, then $\mathbb{P}(X_H > 0) \to 1$.
:::

::: proof
The property is increasing, and it is nontrivial for $n \ge v_H$. Here $p \, n^{1/m} \to 0$ exactly when $n p^m \to 0$, and $p \, n^{1/m} \to \infty$ exactly when $n p^m \to \infty$.

Part 1, the first moment. Let $H'$ be a subgraph of $H$ with $e_{H'} = m \, v_{H'}$. A graph that contains a copy of $H$ contains a copy of $H'$, so by Markov's inequality (@thm:markov-inequality) and @eq:gnp-copies-count,
$$ \mathbb{P}(X_H > 0) \le \mathbb{P}(X_{H'} > 0) \le \mathbb{E} X_{H'} \le n^{v_{H'}} p^{e_{H'}} = (n p^m)^{v_{H'}} \to 0 . $$

Part 2, the second moment. Write $X_H = \sum_A I_A$, where $A$ runs over the copies of $H$ in $K_n$ and $I_A$ is the indicator that all edges of $A$ are present. If $A$ and $B$ have no common edge, then $I_A$ and $I_B$ depend on disjoint sets of pairs and are independent, so their covariance is 0. Otherwise the covariance is at most $\mathbb{E}[I_A I_B]$. Let $K$ be the graph of the common edges of $A$ and $B$. Then
$$ \operatorname{Var} X_H \le \sum_{A, B \text{ share an edge}} \mathbb{E}[I_A I_B] = \sum_{A, B \text{ share an edge}} p^{2 e_H - e_K} . $$
Let $s$ be the number of common vertices of $A$ and $B$, so $s \ge 2$. All edges of $K$ have both ends among these $s$ vertices, and $K$ is isomorphic to a subgraph of $H$ with at most $s$ vertices. So $e_K \le m s$ by the definition of $m(H)$, and $p^{-e_K} \le p^{-ms}$ since $p \le 1$.

Count the pairs $(A, B)$ with $s$ common vertices. There are $N_H$ choices of $A$. The vertex set of $B$ consists of $s$ vertices of $A$, in at most $\binom{v}{s}$ ways with $v = v_H$, and $v - s$ other vertices, in at most $n^{v - s}$ ways. A set of $v$ vertices carries at most $v!$ copies of $H$. So with Chebyshev's inequality (@thm:chebyshev-inequality),
$$ \mathbb{P}(X_H = 0) \le \frac{\operatorname{Var} X_H}{(\mathbb{E} X_H)^2} \le \sum_{s = 2}^{v} \frac{N_H \binom{v}{s} n^{v - s} v! \, p^{2 e_H - ms}}{N_H^2 \, p^{2 e_H}} = \sum_{s = 2}^{v} \binom{v}{s} \frac{v! \, n^{v - s}}{N_H \, p^{ms}} . $$
For $n \ge 2v$, @eq:gnp-copies-count gives $N_H \ge n^v / (2^v v!)$, and the sum is at most
$$ \sum_{s = 2}^{v} \binom{v}{s} \, 2^v (v!)^2 \, (n p^m)^{-s} \to 0 , $$
since $v$ is fixed and $n p^m \to \infty$.
:::

For a balanced graph the threshold $n^{-v_H / e_H}$ is the point where the mean $\mathbb{E} X_H$, of order $n^{v_H} p^{e_H}$, goes from 0 to infinity. So a cycle of each fixed length appears at $1/n$, a tree with $k$ vertices at $n^{-k/(k - 1)}$, and $K_k$ at $n^{-2/(k - 1)}$.

::: example ex:gnp-unbalanced (A graph that is not balanced)
Let $H$ be the graph of @fig:gnp-density. Then $d(H) = 4/3$ and $m(H) = 3/2$, so the threshold is $n^{-2/3}$, the threshold of its $K_4$. Take $p = n^{-0.7}$, which lies between $n^{-3/4}$ and $n^{-2/3}$. The mean number of copies of $H$ is of order $n^6 p^8 = n^{0.4} \to \infty$. But the mean number of copies of $K_4$ is of order $n^4 p^6 = n^{-0.2} \to 0$, so whp there is no $K_4$ and no copy of $H$. The copies of $H$ come in rare clusters: when a $K_4$ appears, it carries about $(np)^2 = n^{0.6}$ pendant paths at once.
:::

::: figure fig:gnp-density {fig=d4-gnp-density width=1}
(a) The graph $H$ made of $K_4$ and a path of two edges, with $v_H = 6$ and $e_H = 8$. (b) The points $(\lvert S \rvert, e_H(S))$ for all nonempty sets $S$ of vertices. The line of slope $d(H) = 4/3$ passes through $(6, 8)$. The steeper line of slope $m(H) = 3/2$ passes through $(4, 6)$, the $K_4$, and no point lies above it.
:::

::: pitfall pit:gnp-mean-count (A large mean does not give a copy)
$\mathbb{E} X \to \infty$ does not imply $\mathbb{P}(X > 0) \to 1$: the mean can be large because of a small event on which the count is huge. Chapter 3 met this for $K_4$ with a pendant edge. Before you use the mean to locate a threshold, check that no subgraph is denser than the whole graph.
:::

## At the threshold

At $p = a \, n^{-1/m}$ with a constant $a > 0$, strictly balanced graphs give a Poisson law.

::: remark rem:gnp-poisson-copies (The Poisson limit at the threshold)
Let $H$ be strictly balanced, with $v = v_H$ and $e = e_H$, and let $p = a \, n^{-v/e}$ with a constant $a > 0$. Then $\mathbb{E} X_H \to \lambda = a^e / a_H$, and $X_H$ tends in law to the Poisson law with mean $\lambda$. So $\mathbb{P}(X_H = 0) \to e^{-\lambda}$. Chapter 9 proves this with the method of factorial moments of @prop:gnp-factorial-moments. For triangles at $p = a/n$, $\lambda = a^3 / 6$, and @prop:gnp-cycles-poisson proves the case of cycles. If $H$ is balanced but not strictly balanced, the limit need not be Poisson.
:::

For a strictly balanced $H$, overlapping copies are rare compared with single copies, so the copies behave like independent rare events. For a triangle with a pendant edge at $p = a/n$ the copies come in clusters around each triangle instead.

::: check chk:gnp-subgraphs
1. Find $m(H)$ and the threshold for the path $P_4$ with 4 vertices and 3 edges.
2. Is $K_{2,3}$ strictly balanced? Find the threshold of its appearance.
3. At $p = n^{-1/2}$, does $G(n, p)$ contain a $K_4$ whp? Does it contain a $K_5$?
:::
