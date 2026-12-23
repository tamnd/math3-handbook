---
title: The regularity lemma
---

## The proof by growing energy

::: theorem thm:szrl-regularity (Szemerédi's regularity lemma)
Let $0 < \varepsilon \le 1$, and let $m_0 \ge 1$ be an integer. There is an integer $M = M(\varepsilon, m_0)$ with the following property. Let $G$ be a graph with $n \ge 1$ vertices, and let $\mathcal{P}_0$ be a partition of its vertex set with at most $m_0$ parts. Then there is an $\varepsilon$-regular partition that refines $\mathcal{P}_0$ and has at most $M$ parts.

In particular, for $m_0 = 1$: every graph has an $\varepsilon$-regular partition with at most $M(\varepsilon, 1)$ parts.
:::

::: lean thm:szrl-regularity
:::

::: proof
Plan: we apply @lem:szrl-energy-boost as long as the partition is not regular. The bound for the energy gives a bound for the number of steps, and this gives a bound for the number of parts.

If $\mathcal{P}_s$ is defined and not $\varepsilon$-regular, let $\mathcal{P}_{s+1}$ be the refinement of $\mathcal{P}_s$ from @lem:szrl-energy-boost. Then $q(\mathcal{P}_{s+1}) > q(\mathcal{P}_s) + \varepsilon^5$. By @eq:szrl-energy-range $s \, \varepsilon^5 \le q(\mathcal{P}_s) - q(\mathcal{P}_0) \le 1$ for each $s$ for which $\mathcal{P}_s$ is defined. So $s \le \varepsilon^{-5}$, and the process stops with an $\varepsilon$-regular partition after at most $S = \lfloor \varepsilon^{-5} \rfloor$ steps.

Define $k_0 = m_0$ and $k_{s+1} = k_s \, 2^{k_s + 1}$. The function $k \, 2^{k+1}$ grows with $k$, so by induction $\mathcal{P}_s$ has at most $k_s$ parts. The numbers $k_s$ grow with $s$, so $M = k_S$ is a bound that depends only on $\varepsilon$ and $m_0$.
:::

This theorem is **Szemerédi's regularity lemma**. The form with a given partition $\mathcal{P}_0$ is often needed. For example, if $G$ is bipartite with the sides $A$ and $B$, then we take $\mathcal{P}_0 = \{A, B\}$, and each part of the result lies in one side.

@fig:szrl-iteration shows the energy in a run of a program that cuts one pair in each step. It is always far from the ceiling 1.

::: figure fig:szrl-iteration {fig=d7-szrl-iteration width=0.8}
The energy after each step of the program of @sec:szrl-computing. The graph is random, with 240 vertices and three hidden groups of 80 vertices, as in @fig:szrl-opening. The partitions have 1, 4, 6, 8, 10, 12 and 14 parts. The dashed line at 0.311 is the energy of the hidden groups. The line at 0.470 is the density $d(V, V)$, a bound for the energy of every partition. The line at 1 is the ceiling of the proof.
:::

The parts found by the lemma can have different sizes. For many applications this is not convenient, so we now make the parts equal.

## Equal parts

::: definition def:szrl-equitable (Equitable partition)
An **equitable partition** of a finite set is a partition in which the sizes of any two parts differ by at most 1.
:::

If an equitable partition of $n$ elements has $k$ parts, then each part has $\lfloor n/k \rfloor$ or $\lceil n/k \rceil$ elements. For equitable partitions we can count pairs in place of weights.

::: theorem thm:szrl-equitable (Regularity lemma with equal parts)
Let $0 < \varepsilon \le 1$, and let $m_0 \ge 1$ be an integer. There is an integer $M = M(\varepsilon, m_0)$ with the following property. Every graph with $n \ge m_0$ vertices has an equitable partition $\{V_1, \dots, V_k\}$ of its vertex set with $m_0 \le k \le M$, and at most $\varepsilon k^2$ of the $k^2$ ordered pairs $(V_i, V_j)$, with $i = j$ allowed, are not $\varepsilon$-regular.
:::

::: lean thm:szrl-equitable
:::

::: lemma lem:szrl-equalize (Making the parts equal)
Let $\mathcal{Q}$ be a partition of the vertex set of a graph with $n$ vertices, and let $\mathcal{Q}$ have at most $\ell$ parts. Let $1 \le K \le n$ be an integer. Then there is an equitable partition $\mathcal{R}$ with exactly $K$ parts and $q(\mathcal{R}) \ge q(\mathcal{Q}) - \frac{4 \ell}{K}$.
:::

::: proof
Plan: we put the vertices in a row, part after part, and cut the row into $K$ blocks of almost equal length. Only few blocks meet two parts of $\mathcal{Q}$.

Let $n = K s + r$ with $0 \le r < K$ and $s \ge 1$. Write the vertices in a row, part after part. Cut the row into $r$ blocks with $s + 1$ vertices and $K - r$ blocks with $s$ vertices. This is $\mathcal{R}$. A block that is not contained in a part of $\mathcal{Q}$ contains a place where one part ends and the next one starts. So there are at most $\ell - 1$ such blocks. Let $U$ be the union of these blocks. Then $\lvert U \rvert \le \ell (s + 1) \le 2 \ell s \le \frac{2 \ell n}{K}$.

Let $\mathcal{S}$ be the common refinement of $\mathcal{Q}$ and $\mathcal{R}$. By @lem:szrl-energy-pair $q(\mathcal{S}) \ge q(\mathcal{Q})$. Now compare $\mathcal{S}$ with $\mathcal{R}$. Two parts $R$ and $R'$ of $\mathcal{R}$ outside $U$ are parts of $\mathcal{S}$ too and contribute the same to both energies. For every other pair $(R, R')$ the contribution to $q(\mathcal{S})$ is at most $\lvert R \rvert \, \lvert R' \rvert / n^2$, and the contribution to $q(\mathcal{R})$ is at least 0. The pairs with $R \subseteq U$ or $R' \subseteq U$ have a total weight of at most $2 \lvert U \rvert n / n^2$. So $q(\mathcal{S}) - q(\mathcal{R}) \le \frac{2 \lvert U \rvert}{n} \le \frac{4 \ell}{K}$.
:::

::: proof (Proof of @thm:szrl-equitable)
Plan: in each step we refine with @lem:szrl-energy-boost and gain more than $\frac{\varepsilon^5}{4}$. Then we make the parts equal with @lem:szrl-equalize and lose at most half of this gain. If the graph is too small for a step, we take single vertices.

Let $c = \lceil 32 \, \varepsilon^{-5} \rceil$. Define $k_0 = m_0$ and $k_{s+1} = c \, k_s \, 2^{k_s + 1}$, and let $S = \lfloor 8 \varepsilon^{-5} \rfloor$ and $M = k_S$. These numbers depend only on $\varepsilon$ and $m_0$, and $k_0 < k_1 < \dots$

If $n \le M$, take the partition into single vertices. It has $k = n \ge m_0$ parts, and all pairs are $\varepsilon$-regular.

Let $n > M$. Start with an equitable partition $\mathcal{P}_0$ with $k_0 = m_0$ parts. Suppose that $\mathcal{P}_s$ is an equitable partition with exactly $k = k_s$ parts, where $s \le S$. If at most $\varepsilon k^2$ of its ordered pairs are not $\varepsilon$-regular, we stop. Otherwise each part has at least $\lfloor n/k \rfloor \ge \frac{n}{2k}$ vertices, because $n \ge k$. So the irregular pairs have a total weight of more than $\varepsilon k^2 \cdot \frac{1}{4k^2} = \frac{\varepsilon}{4}$. By @eq:szrl-boost there is a refinement $\mathcal{Q}$ of $\mathcal{P}_s$ with at most $\ell = k \, 2^{k+1}$ parts and $q(\mathcal{Q}) > q(\mathcal{P}_s) + \frac{\varepsilon^5}{4}$. If $s < S$, we apply @lem:szrl-equalize with $K = k_{s+1} = c \ell \le M < n$ and get an equitable partition $\mathcal{P}_{s+1}$ with $k_{s+1}$ parts and
$$ q(\mathcal{P}_{s+1}) \ge q(\mathcal{Q}) - \frac{4}{c} > q(\mathcal{P}_s) + \frac{\varepsilon^5}{4} - \frac{\varepsilon^5}{8} = q(\mathcal{P}_s) + \frac{\varepsilon^5}{8} . $$

Suppose that the process does not stop for any $s \le S$. Then $\mathcal{P}_S$ has a refinement with an energy of more than $S \frac{\varepsilon^5}{8} + \frac{\varepsilon^5}{4} > (S + 1) \frac{\varepsilon^5}{8} > 1$. This contradicts @eq:szrl-energy-range. So the process stops at some $s \le S$, and the partition has $k_s$ parts with $m_0 \le k_s \le M$.
:::

The lower bound $m_0$ is useful: the $k$ pairs $(V_i, V_i)$ are a share of at most $\frac{1}{m_0}$ of all pairs, so for large $m_0$ the edges inside the parts do not matter. The next form is the one that we use with @prop:szrl-cleaning.

::: corollary cor:szrl-equitable-weights (Equal parts and weights)
Let $0 < \varepsilon \le 1$, and let $m_0 \ge 1$ be an integer. There is an integer $M$ such that every graph with $n \ge m_0$ vertices has an equitable partition into $k$ parts with $m_0 \le k \le M$ that is $\varepsilon$-regular in the sense of @def:szrl-regular-partition. Each part has at least $\frac{n}{2M}$ and at most $\frac{2n}{m_0}$ vertices.
:::

::: proof
Take the partition of @thm:szrl-equitable for $\frac{\varepsilon}{4}$ and $m_0$. A pair that is not $\varepsilon$-regular is not $\frac{\varepsilon}{4}$-regular, so there are at most $\frac{\varepsilon}{4} k^2$ such pairs. As $k \le n$, each part has at least $\lfloor n/k \rfloor \ge \frac{n}{2k}$ and at most $\lceil n/k \rceil \le \frac{2n}{k}$ vertices. So each pair has a weight of at most $\frac{4}{k^2}$, and the irregular pairs have a total weight of at most $\varepsilon$.
:::

## The reduced graph

::: definition def:szrl-reduced-graph (Reduced graph)
Let $\{V_1, \dots, V_k\}$ be a partition of the vertex set of a graph, and let $\varepsilon > 0$ and $\delta > 0$. The **reduced graph** $R$ with the parameters $\varepsilon$ and $\delta$ has the vertices $1, \dots, k$. Two different vertices $i$ and $j$ are adjacent in $R$ if the pair $(V_i, V_j)$ is $\varepsilon$-regular and $d(V_i, V_j) \ge \delta$.
:::

The edges of $G$ that do not belong to an edge of $R$ are of three types, shown in @fig:szrl-reduced. There are few of them.

::: figure fig:szrl-reduced {fig=d7-szrl-reduced width=1}
A partition with 6 parts and its reduced graph, as a scheme. (a) A band between two parts stands for all edges between them, and it is darker for a larger density. The three types of edges that the reduced graph ignores are the edges inside a part (loops), an irregular pair (dashed) and pairs of small density (thin lines). (b) The reduced graph has one vertex for each part and one edge for each dense regular pair.
:::

::: proposition prop:szrl-cleaning (The edges outside the reduced graph)
Let $\{V_1, \dots, V_k\}$ be an $\varepsilon$-regular partition of the vertex set of a graph $G$ with $n$ vertices, and let $\lvert V_i \rvert \le \beta n$ for each $i$. Let $R$ be the reduced graph with the parameters $\varepsilon$ and $\delta$. Then at most $\frac{\beta + \varepsilon + \delta}{2} \, n^2$ edges of $G$ do not lie between two parts $V_i$ and $V_j$ with $ij$ an edge of $R$.
:::

::: proof
Inside the parts there are at most $\frac{1}{2} \sum_i \lvert V_i \rvert^2 \le \frac{1}{2} \beta n \sum_i \lvert V_i \rvert = \frac{\beta}{2} n^2$ edges. Each irregular pair $\{V_i, V_j\}$ with $i \ne j$ has at most $\lvert V_i \rvert \, \lvert V_j \rvert$ edges and occurs in both orders in the sum of @def:szrl-regular-partition. So these pairs have at most $\frac{\varepsilon}{2} n^2$ edges. The pairs with a density below $\delta$ have at most $\delta \sum_{i < j} \lvert V_i \rvert \, \lvert V_j \rvert \le \frac{\delta}{2} n^2$ edges.
:::

So a proof by regularity has three steps. Take a regular partition of $G$. Delete the few edges of @prop:szrl-cleaning. Then work with $R$: each edge of $R$ stands for a pair that behaves like a random bipartite graph of density at least $\delta$. This is the plan of the removal lemma in Chapter 5.

::: check chk:szrl-regularity
1. How many steps can the proof of @thm:szrl-regularity need for $\varepsilon = 0.1$?
2. Let $d(V, V) = \frac{1}{2}$ and $m_0 = 1$. Use $d^2 \le d$ to show that the proof needs at most $\frac{1}{4} \varepsilon^{-5}$ steps.
3. A partition satisfies @thm:szrl-equitable with $\varepsilon = 0.01$ and $k = 200$ parts, and $n$ is divisible by 200. Take $\delta = 0.05$. How large a share of $\frac{n^2}{2}$ can the edges outside the reduced graph be?
:::
