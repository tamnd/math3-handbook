---
title: Locality-sensitive hashing
---

Now the points are stored, and queries come one by one. Let $(M, \operatorname{dist})$ be a metric space and let $P \subseteq M$ be a set of $n$ points. A full search answers a query $q$ with $n$ distance computations. To do better, we let the answer be approximate and allow a small chance of failure.

::: definition def:dimr-ann (Approximate near neighbour) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $r > 0$ and $c > 1$. The **approximate near neighbour problem** with the parameters $r$ and $c$ is this. Store $P$ so that, for a query $q \in M$:

1. if some $p \in P$ has $\operatorname{dist}(p, q) \le r$, the answer is a point $p' \in P$ with $\operatorname{dist}(p', q) \le cr$;
2. if no point of $P$ lies within $r$ of $q$, the answer is a point $p'$ with $\operatorname{dist}(p', q) \le cr$ or "none".

A randomized structure solves it with the probability $\gamma$ if, for each query, its answer is correct with probability at least $\gamma$.
:::

Our structure never returns a point farther than $cr$; it can fail only by saying "none" when a point within $r$ exists. The tool is a family of hash functions that near points share more often than far points. This definition is due to Indyk and Motwani [@indyk1998]; we follow the journal version by Har-Peled, Indyk and Motwani [@harpeledindykmotwani2012, Definition 3.3].

::: definition def:dimr-lsh (Locality-sensitive family) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $r > 0$, $c > 1$ and $1 \ge p_1 > p_2 > 0$. A family $\mathcal{H}$ of functions from $M$ to a set $U$, with a probability on $\mathcal{H}$, is $(r, cr, p_1, p_2)$-sensitive if for all $p, q \in M$:

1. $\operatorname{dist}(p, q) \le r$ implies $\mathbb{P}_h(h(p) = h(q)) \ge p_1$;
2. $\operatorname{dist}(p, q) > cr$ implies $\mathbb{P}_h(h(p) = h(q)) \le p_2$.

Here $h$ is drawn from $\mathcal{H}$. Hashing with such a family is **locality-sensitive hashing**. Its exponent is $\rho = \ln(1/p_1)/\ln(1/p_2)$, and $0 \le \rho < 1$.
:::

One function separates near and far points only a little: the gap between $p_1$ and $p_2$ is fixed. Two steps widen it. First, glue $k$ functions together: $g(p) = (h_1(p), \dots, h_k(p))$ with independent $h_i$. Then near points collide with probability at least $p_1^k$ and far points with probability at most $p_2^k$, and $p_2^k$ falls much faster. Second, since $p_1^k$ is small too, use $L$ such functions $g_1, \dots, g_L$, drawn independently, and one hash table for each. Table $j$ stores each $p \in P$ in the bucket with the key $g_j(p)$, a $k$-tuple. The set $P$ does not change, so each table can be a perfect hash table of Chapter 3 (@thm:hash-fks) on the distinct keys. For this, write each $k$-tuple as one number by an injective map (@pit:hash-key-map). A lookup then costs $O(1)$ steps in the worst case. Building the tables costs $nkL$ hash evaluations, and they hold $nL$ entries.

::: algorithm alg:dimr-lsh-query (A query with $L$ tables)
1. given a query $q$
2. for $j = 1, \dots, L$ and each point $p$ in the bucket $g_j(q)$ of table $j$, in turn:
3. if $\operatorname{dist}(p, q) \le cr$, return $p$
4. if $4L$ points have failed the test of line 3, return "none"
5. return "none"
:::

@fig:dimr-tables shows a query with three tables.

::: figure fig:dimr-tables {fig=d15-dimr-tables width=0.85}
Three hash tables for the same points. In each table the query $q$ falls into one bucket, drawn shaded, and the query looks only at the points in these three buckets. A point near $q$ shares a bucket with $q$ in some table; far points rarely do. Here the words have $8$ bits, each table reads two bits, $p$ is near $q$ and $a$ to $f$ are far.
:::

::: theorem thm:dimr-lsh (Indyk and Motwani) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $\mathcal{H}$ be $(r, cr, p_1, p_2)$-sensitive with exponent $\rho$, and let $P$ have $n \ge 2$ points. Let $k = \lceil \log_{1/p_2} n \rceil$ and $L = \lceil n^\rho/p_1 \rceil$. Then the tables and @alg:dimr-lsh-query solve the approximate near neighbour problem with probability more than $0.38$. A query costs $kL$ hash evaluations, $L$ bucket lookups and at most $4L$ distance computations, and the tables hold $nL$ entries.
:::

::: proof
The algorithm returns a point only in line 3, so a returned point is within $cr$ of $q$. Hence the answer can be wrong only if some $p^* \in P$ has $\operatorname{dist}(p^*, q) \le r$ and the answer is "none". Fix such $p^*$, and call $p$ far if $\operatorname{dist}(p, q) > cr$.

First, $p^*$ shares a bucket with $q$ in some table, with good probability. For one $j$, the $k$ functions of $g_j$ are independent, so $\mathbb{P}(g_j(p^*) = g_j(q)) \ge p_1^k$. Since $k < \log_{1/p_2} n + 1$ and $p_1^{\log_{1/p_2} n} = e^{-\ln n \ln(1/p_1)/\ln(1/p_2)} = n^{-\rho}$, we get $p_1^k \ge p_1 n^{-\rho}$. The $L$ tables are independent, and $1 - y \le e^{-y}$, so
$$ \mathbb{P}(\text{no table puts } p^* \text{ with } q)
    \le (1 - p_1 n^{-\rho})^L \le e^{-L p_1 n^{-\rho}} \le e^{-1} . $$
Second, few far points share a bucket with $q$. For a far $p$ and one $j$, $\mathbb{P}(g_j(p) = g_j(q)) \le p_2^k \le 1/n$. Let $F$ be the number of pairs $(j, p)$ with $p$ far and $g_j(p) = g_j(q)$. By linearity, $\mathbb{E}[F] \le L n \cdot \frac1n = L$, and by @thm:markov-inequality $\mathbb{P}(F \ge 4L) \le \frac14$.

Suppose that some table puts $p^*$ with $q$ and that $F < 4L$. Each point that fails line 3 is far, so line 4 never stops the scan. So the scan returns a point in line 3 at the latest when it reaches $p^*$. By @thm:union-bound, the answer is wrong with probability at most $e^{-1} + \frac14 < 0.62$.

The costs: line 2 computes $g_1(q), \dots, g_L(q)$, that is, $kL$ hash values, and looks into $L$ buckets. Line 4 allows at most $4L$ distance computations.
:::

Har-Peled, Indyk and Motwani stop after $3L$ points, and they bound the failure probability by $\frac13 + \frac1e$ [@harpeledindykmotwani2012, Theorem 3.4].

With $p_1$ fixed and $p_1 < 1$, $L = O(n^\rho)$ and $k = O(\log n)$, since $p_2 < p_1$ gives $k \le \lceil \log_{1/p_1} n \rceil$. So a query costs $O(n^\rho \log n)$ hash evaluations and $O(n^\rho)$ distance computations, against $n$ distance computations for a full search. This is a Monte Carlo algorithm: it fails with probability less than $0.62$, and a returned point is always correct. By @prop:mcut-amplify, $t$ independent copies of the structure, asked in turn, fail with probability at most $0.62^t$; $10$ copies give less than $0.01$.

::: check chk:dimr-lsh

1. Why does the proof use that $p_2^k \le 1/n$?
2. What goes wrong if line 4 is removed?
:::
