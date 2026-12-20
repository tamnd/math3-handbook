---
title: How many clusters, and how good
---

Every method of this chapter returns clusters for any $k$, even for data with no groups at all. This section asks two questions. How many clusters do the data support? And when known classes exist, how well do the clusters match them?

## The elbow

The least within-cluster sum of squares $W_k$ falls as $k$ grows, down to $W_n = 0$. So the least $W_k$ cannot choose $k$. The elbow method draws $W_k$ against $k$ and looks for the bend, the value of $k$ after which a new cluster gains little. For the standardized penguins, the best of 20 runs of k-means++ gives the values below.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $W_k$ | 1364 | 564.05 | 378.28 | 299.52 | 231.92 | 203.80 | 186.49 | 170.98 |

The second cluster removes 800 of 1364, the third 186 and the fourth 79. The left panel of @fig:kmc-elbow shows a bend at $k = 2$ or $k = 3$. Two readers can see the bend at different places, and often there is no clear bend at all.

## Silhouettes

Rousseeuw proposed to ask each point how well it sits in its cluster [@rousseeuw1987]. Let $e_{il}$ be the distance of $x_i$ and $x_l$, as in @def:kmc-linkage.

::: definition def:kmc-silhouette (Silhouette)
Let $\mathcal{C}$ be a partition with at least two nonempty clusters, and let $x_i$ lie in the cluster $C$. If $|C| = 1$, then $s(i) = 0$. Otherwise let
$$ a(i) = \frac{1}{|C| - 1} \sum_{l \in C, \, l \ne i} e_{il} , \qquad b(i) = \min_{C' \ne C} \frac{1}{|C'|} \sum_{l \in C'} e_{il} , $$
with the minimum over the other nonempty clusters, and
$$ s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))} . $$
The number $s(i)$ is the silhouette of $x_i$. The mean of the silhouettes of all points is the **silhouette coefficient** of $\mathcal{C}$.
:::

So $a(i)$ is the mean distance of $x_i$ to the rest of its cluster, and $b(i)$ the mean distance to the nearest other cluster. Always $-1 \le s(i) \le 1$. A silhouette near 1 means that the point sits deep in its cluster. A value near 0 means that it lies between two clusters, and a negative value means that it lies nearer, on the mean, to another cluster than to its own. The silhouette needs all distances, so it costs $O(n^2 p)$ operations.

::: algorithm alg:kmc-silhouette (Silhouettes)
1. for $i = 1, \dots, n$:
2. | for each cluster $C$: $\sigma_C \leftarrow \sum_{l \in C} e_{il}$
3. | let $C$ be the cluster of $x_i$; if $|C| = 1$: $s(i) \leftarrow 0$, and go on with the next $i$
4. | $a \leftarrow \sigma_C / (|C| - 1)$ and $b \leftarrow \min \{ \sigma_{C'} / |C'| : C' \ne C \text{ nonempty} \}$
5. | $s(i) \leftarrow (b - a) / \max(a, b)$
6. return $s(1), \dots, s(n)$
:::

The function `Silhouette` of the package `cluster` follows the lines. In line 2 the sum $\sigma_C$ includes $e_{ii} = 0$, so line 4 divides by $|C| - 1$.

```go file=examples/C5/cluster/validity.go region=kmc-silhouette
n, k := len(X), count(lab)
s := make([]float64, n)
for i := range n {
    sum := make([]float64, k) // the sum of the distances from point i to each cluster
    cnt := make([]int, k)
    for j := range n {
        sum[lab[j]] += math.Sqrt(SqDist(X[i], X[j]))
        cnt[lab[j]]++
    }
    own := lab[i]
    if cnt[own] == 1 {
        continue
    }
    a, b := sum[own]/float64(cnt[own]-1), math.Inf(1)
    for c := range k {
        if c != own && cnt[c] > 0 {
            b = math.Min(b, sum[c]/float64(cnt[c]))
        }
    }
    s[i] = (b - a) / math.Max(a, b)
}
```

A rule picks the $k$ with the largest silhouette coefficient. For the penguins the coefficients of the k-means partitions for $k = 2, \dots, 8$ are 0.5315, 0.4472, 0.3996, 0.3789, 0.3693, 0.3309 and 0.2855. So the rule picks $k = 2$, with the Gentoo birds in one cluster and the rest in the other. For $k = 3$, five birds have a negative silhouette.

## The gap statistic

Tibshirani, Walther and Hastie compare $\log W_k$ with its value on data without clusters [@tibshirani2001]. They draw $B$ reference sets of $n$ points each, uniform in the box spanned by the least and the largest value of each variable. Let $W^{*b}_k$ be the least within-cluster sum of squares of reference set $b$. The **gap statistic** is
$$ \operatorname{Gap}(k) = \frac{1}{B} \sum_{b=1}^{B} \log W^{*b}_k - \log W_k . $$ {#eq:kmc-gap}
Let $\mathrm{sd}_k$ be the standard deviation of the $B$ values $\log W^{*b}_k$, with the divisor $B$, and let $s_k = \mathrm{sd}_k \sqrt{1 + 1/B}$. The rule picks the least $k$ with $\operatorname{Gap}(k) \ge \operatorname{Gap}(k + 1) - s_{k+1}$.

The gap measures how much faster $W_k$ falls on the data than on uniform points. On uniform points $W_k$ falls steadily, and each real group in the data makes $W_k$ fall faster. For the penguins, with $B = 20$, the gap rises from 0.52 at $k = 1$ to 1.36 at $k = 3$ and 1.58 at $k = 5$, and then it stays flat. The rule picks $k = 5$. The choice is fragile. The values for $k = 5, \dots, 8$ lie within 0.02 of each other, about one standard error. With 10 runs of k-means for each fit in place of 20, the rule picks 6.

::: figure fig:kmc-elbow {fig=c5-kmc-elbow width=0.95}
Three ways to choose $k$ for the 342 standardized penguins. Left: the least within-cluster sum of squares $W_k$, from 1364 at $k = 1$ to 170.98 at $k = 8$. Middle: the silhouette coefficient, largest at $k = 2$ (ringed). Right: the gap statistic with bars of one standard error $s_k$, for $B = 20$ uniform reference sets. The rule of Tibshirani, Walther and Hastie picks $k = 5$ (ringed).
:::

So the three rules say 2 or 3, 2 and 5 for the penguins, and the species say 3. None of these answers is wrong. Each rule measures a different property of the clusters.

## Comparing two partitions

When the points have known classes, we can compare a partition with them. Labels are fixed only up to a permutation, so we compare pairs of points. Two partitions agree on a pair if both put it in one cluster, or both put it in two clusters. The Rand index is the share of the $\binom{n}{2}$ pairs on which they agree. It is near 1 even for random partitions into many clusters, since most pairs are apart in both. Hubert and Arabie corrected it for chance [@hubert1985].

::: definition def:kmc-ari (Adjusted Rand index)
Let $\mathcal{U} = \{U_1, \dots, U_r\}$ and $\mathcal{V} = \{V_1, \dots, V_s\}$ be partitions of the same $n$ points, and let $n_{ab} = |U_a \cap V_b|$, $u_a = |U_a|$ and $v_b = |V_b|$. Let
$$ I = \sum_{a, b} \binom{n_{ab}}{2} , \qquad R = \sum_{a} \binom{u_a}{2} , \qquad K = \sum_{b} \binom{v_b}{2} , \qquad E = \frac{R K}{\binom{n}{2}} . $$
The **adjusted Rand index** is
$$ \operatorname{ARI}(\mathcal{U}, \mathcal{V}) = \frac{I - E}{\frac12 (R + K) - E} , $$ {#eq:kmc-ari}
with $\operatorname{ARI} = 1$ when the denominator is 0.
:::

Here $I$ counts the pairs that are together in both partitions, and $R$ and $K$ count the pairs that are together in each. Let the points of $\mathcal{V}$ be permuted uniformly at random, with the cluster sizes kept. A pair together in $\mathcal{U}$ is then together in $\mathcal{V}$ with the probability $K / \binom{n}{2}$. So $E$ is the expected value of $I$, and the [[expected-value|expected value]] of the adjusted Rand index is 0. Since $I \le \min(R, K) \le \frac12 (R + K)$, the index is at most 1. It is 1 for two equal partitions (@exr:kmc-ari-self), and it can be negative.

::: algorithm alg:kmc-ari (Adjusted Rand index)
1. $n_{ab} \leftarrow |U_a \cap V_b|$ for all $a$ and $b$, by one pass over the points
2. $I \leftarrow \sum_{a, b} \binom{n_{ab}}{2}$, $R \leftarrow \sum_a \binom{u_a}{2}$ and $K \leftarrow \sum_b \binom{v_b}{2}$, with $u_a = \sum_b n_{ab}$ and $v_b = \sum_a n_{ab}$
3. $E \leftarrow R K / \binom{n}{2}$
4. if $\frac12 (R + K) = E$: return 1
5. return $(I - E) / \bigl( \frac12 (R + K) - E \bigr)$
:::

The function `ARI` of the package `cluster` follows the lines in $O(n + rs)$ operations. The test `TestARISelf` checks that the index of a partition with itself is 1, and also with the labels renamed.

```go file=examples/C5/cluster/validity.go region=kmc-ari
n, ku, kv := len(u), count(u), count(v)
T := make([][]float64, ku) // the contingency table
for a := range T {
    T[a] = make([]float64, kv)
}
for i := range n {
    T[u[i]][v[i]]++
}
pairs := func(x float64) float64 { return x * (x - 1) / 2 }
index, rows, cols := 0.0, 0.0, 0.0
for a := range ku {
    r := 0.0
    for b := range kv {
        index += pairs(T[a][b])
        r += T[a][b]
    }
    rows += pairs(r)
}
for b := range kv {
    c := 0.0
    for a := range ku {
        c += T[a][b]
    }
    cols += pairs(c)
}
expected := rows * cols / pairs(float64(n))
if top := (rows+cols)/2 - expected; top != 0 {
    return (index - expected) / top
}
```

## The species found again

With $k = 3$, k-means finds the three species of penguins up to 29 misplaced birds, with $\operatorname{ARI} = 0.7928$. With $k = 2$, the index is 0.6551, since the Adelie and Chinstrap birds share one cluster. For the iris flowers, the cuts at three clusters have the indices 0.5638 for single linkage, 0.6423 for complete, 0.7592 for average and 0.7312 for Ward linkage, and k-means has 0.7302. The test `TestPenguins` checks the numbers of the penguins in this section and in @sec:kmc-opening.

The index measures agreement with one set of classes. A clustering with a low index may still find a real structure that the classes do not record, such as the sex of the birds.

::: check chk:kmc-validity
1. A point has the mean distance 2 to the other points of its cluster and 3 to the nearest other cluster. Find its silhouette.
2. Two partitions of four points are $\{1, 2\}, \{3, 4\}$ and $\{1, 3\}, \{2, 4\}$. Find $I$, $R$, $K$, $E$ and the adjusted Rand index.
3. Why does the gap statistic draw reference sets, in place of comparing $W_k$ with a fixed formula?
:::
