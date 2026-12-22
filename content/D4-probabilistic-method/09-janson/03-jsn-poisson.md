---
title: The Poisson paradigm
---

When $\Delta$ is small against $\mu$, Janson's inequality puts $\mathbb{P}(X = 0)$ near $e^{-\mu}$. That is the probability of $0$ under the Poisson law with mean $\mu$ (@def:poisson). The **Poisson paradigm** is the rule that the number of rare events with weak dependence has nearly a Poisson law. This section proves it for the full law, with the sums of Brun's sieve.

## Brun's sieve

Let $A_1, \dots, A_m$ be events in a probability space, and let $X$ be the number of them that occur. For $r \ge 1$ let
$$ S_r = \sum_{I \subseteq [m], \; \lvert I \rvert = r} \mathbb{P}\Big( \bigcap_{i \in I} A_i \Big) , $$ {#eq:jsn-sieve-sums}
and let $S_0 = 1$. The number of $r$-sets of events that occur is $\binom{X}{r}$, so $S_r = \mathbb{E} \binom{X}{r}$.

::: theorem thm:jsn-brun (Brun's sieve) {lean="none: Bonferroni bounds and the Poisson limit; the proof is long"}
1. With the notation above, for each integer $t \ge 0$,
$$ \sum_{j=0}^{2t+1} (-1)^j S_j \le \mathbb{P}(X = 0) \le \sum_{j=0}^{2t} (-1)^j S_j . $$ {#eq:jsn-bonferroni}
2. Let $\lambda \ge 0$. For each $n$ let $X_n$ be the number of events that occur in a finite family, with the sums $S_r(n)$. If $S_r(n) \to \lambda^r / r!$ for each $r \ge 1$, then $\mathbb{P}(X_n = k) \to e^{-\lambda} \lambda^k / k!$ for each $k \ge 0$.
:::

::: proof
1. As in the proof of @thm:bonferroni, we compare the two sides at each point of the space. Let $s \ge 0$. If $X = 0$, then $\sum_{j=0}^{s} (-1)^j \binom{X}{j} = 1$. If $X \ge 1$, the sum is $(-1)^s \binom{X - 1}{s}$ by @lem:ie-partial-binomial. So the difference $\sum_{j=0}^{s} (-1)^j \binom{X}{j} - \mathbf{1}[X = 0]$ is at least $0$ for even $s$ and at most $0$ for odd $s$. Take expectations, with $s = 2t$ and with $s = 2t + 1$.
2. First let $\lambda > 0$. Since $X^{\underline{r}} = r! \binom{X}{r}$, we get $\mathbb{E}[X_n^{\underline{r}}] = r! \, S_r(n) \to \lambda^r$. Each $X_n$ is bounded, so it has finite moments, and @prop:gnp-factorial-moments gives the limit. Now let $\lambda = 0$. Then $\mathbb{P}(X_n \ge 1) \le \mathbb{E} X_n = S_1(n) \to 0$. So $\mathbb{P}(X_n = 0) \to 1$, and $\mathbb{P}(X_n = k) \to 0$ for $k \ge 1$.
:::

Part 1 is @thm:bonferroni for probabilities, and for $t = 0$ its lower bound is the union bound. Part 2 needs only the sums over sets of events. Each of them is a sum of probabilities of intersections, which we can often compute from the overlaps of the sets.

## Copies of a strictly balanced graph

Let $H$ be a graph with $v$ vertices, $e \ge 1$ edges and $a_H$ automorphisms. As in Chapter 4, $K_n$ holds $N_H = n^{\underline{v}} / a_H$ copies of $H$, and $X_H$ is the number of copies in $G(n, p)$.

::: theorem thm:jsn-balanced-poisson (Copies at the threshold) {lean="none: rests on thm:jsn-brun"}
Let $H$ be strictly balanced (@def:gnp-balanced), let $c > 0$ be a constant, let $p = c \, n^{-v/e}$, and let $\lambda = c^e / a_H$. Then $X_H$ tends in law to the Poisson law with mean $\lambda$.
:::

::: proof
For a copy $F$ of $H$ in $K_n$, let $A_F$ be the event that all edges of $F$ are in $G(n, p)$. Then $X_H$ counts the events $A_F$. Fix $r \ge 1$. By @thm:jsn-brun it is sufficient to show $S_r \to \lambda^r / r!$. Let $S'_r$ be the part of the sum over the $r$-sets of pairwise vertex-disjoint copies, and $S''_r$ the part over the other $r$-sets.

Vertex-disjoint copies have no common edge, so an $r$-set of them occurs with probability $p^{re}$. The ordered $r$-tuples of pairwise disjoint copies number at most $N_H^r$. After $j < r$ copies, at least $n - rv$ vertices are free, and they hold at least $(n - rv)^{\underline{v}} / a_H$ copies. So
$$ \Big( \frac{(n - rv)^{\underline{v}}}{a_H} \Big)^r p^{re} \le r! \, S'_r \le \big( N_H \, p^e \big)^r . $$
Since $n^v p^e = c^e$ and $(n - rv)^{\underline{v}} / n^v \to 1$, both sides tend to $\lambda^r$.

Now take $r$ distinct copies $H_1, \dots, H_r$ that are not pairwise vertex-disjoint, in an order in which $H_1$ and $H_2$ share a vertex. Let $F_j = H_1 \cup \dots \cup H_j$, and put $\varphi(F) = v_F - (v/e) \, e_F$ for a graph $F$ with $v_F$ vertices and $e_F$ edges. For $j \ge 2$, let $K_j$ be the subgraph of $H_j$ formed by its vertices and edges in $F_{j-1}$. Adding $H_j$ adds $v - v_{K_j}$ vertices and $e - e_{K_j}$ edges, so
$$ \varphi(F_j) - \varphi(F_{j-1}) = -v_{K_j} + \frac{v}{e} \, e_{K_j} . $$
This is $0$ if $v_{K_j} = 0$ or $K_j = H_j$. Otherwise $e_{K_j} / v_{K_j} < e / v$, since $H$ is strictly balanced, and the change is negative. Also $\varphi(F_1) = 0$. The graph $K_2$ has a vertex, and $K_2 \ne H_2$, since $H_2 \subseteq H_1$ would give $H_2 = H_1$. So $\varphi(F_r) < 0$.

Fix a graph $F$, and let $b_F$ be the number of $r$-sets of copies of $H$ with union $F$. There are at most $n^{v_F}$ copies of $F$ in $K_n$. So the $r$-sets with a union isomorphic to $F$ add at most $b_F \, n^{v_F} p^{e_F} = b_F \, c^{e_F} n^{\varphi(F)}$ to $S''_r$, and this tends to $0$. A union of $r$ copies has at most $rv$ vertices, so finitely many graphs $F$ occur, and $S''_r \to 0$.
:::

A strictly balanced graph is connected, since some component of a disconnected graph is at least as dense as the whole. This proves the statement of @rem:gnp-poisson-copies. For $K_4$, which is strictly balanced by @ex:gnp-balanced-families, $p = c \, n^{-2/3}$ gives the Poisson law with mean $c^6/24$. That is the limit behind the dashed curve of @fig:smm-k4. For triangles, $p = c/n$ gives the mean $c^3/6$, as in @prop:gnp-cycles-poisson. @fig:jsn-poisson compares a sampled law with its Poisson limit.

::: figure fig:jsn-poisson {fig=d4-jsn-poisson width=1}
The number of triangles in $1000$ samples of $G(200, 3/200)$ (seed 7), as bars, and the Poisson law with mean $\mu = \binom{200}{3} p^3 = 4.4327$, as dots. The limit of $\mu$ is $c^3/6 = 4.5$. The sample mean is $4.515$, both laws peak at $4$, and the total variation distance (@def:total-variation) is $0.040$. A fraction $0.012$ of the samples has no triangle, against $e^{-\mu} = 0.0119$.
:::

## Isolated vertices again

::: proposition prop:jsn-isolated (Isolated vertices by the sieve) {lean="none: rests on thm:jsn-brun"}
Let $c$ be a real constant, let $p = (\ln n + c)/n$, and let $X$ be the number of isolated vertices of $G(n, p)$. Then $S_r \to e^{-cr} / r!$ for each $r \ge 1$, and $X$ tends in law to the Poisson law with mean $e^{-c}$.
:::

::: proof
Let $A_u$ be the event that the vertex $u$ is isolated. For an $r$-set $I$ of vertices, all $A_u$ with $u \in I$ occur when none of the $r(n - r) + \binom{r}{2} = rn - r(r+1)/2$ pairs that meet $I$ is an edge. So
$$ S_r = \binom{n}{r} (1 - p)^{rn - r(r+1)/2} , $$ {#eq:jsn-isolated-sums}
which is @eq:gnp-isolated-moment divided by $r!$. Since $\ln(1 - p) = -p + O(p^2)$ and $n p^2 \to 0$, the logarithm of the power of $1 - p$ is $-r \ln n - rc + o(1)$. Also $\binom{n}{r} n^{-r} \to 1/r!$. So $S_r \to e^{-cr}/r!$, and part 2 of @thm:jsn-brun with $\lambda = e^{-c}$ ends the proof.
:::

This is a second proof of @thm:gnp-isolated-poisson. Part 1 of @thm:jsn-brun also gives bounds for a fixed $n$. For $n = 1000$ and $c = 0$, @eq:jsn-isolated-sums gives $S_1 = 0.98311$, $S_2 = 0.48612$, $S_3 = 0.16120$, $S_4 = 0.04033$, $S_5 = 0.00812$, $S_6 = 0.00137$ and $S_7 = 0.00020$. The partial sums up to $j = 4, 5, 6, 7$ are $0.38214$, $0.37402$, $0.37539$ and $0.37519$. So $0.3751 \le \mathbb{P}(X = 0) \le 0.3754$, while the limit is $e^{-1} = 0.3679$.

::: check chk:jsn-poisson
1. Find $S_1$ and $S_2$ for two independent events with probabilities $1/2$, and check @eq:jsn-bonferroni for $t = 0$.
2. For which $c$ does @thm:jsn-balanced-poisson give a mean of $1$ for the copies of $C_4$?
3. Why does the proof of @thm:jsn-balanced-poisson fail for the graph of @fig:gnp-density?
:::
