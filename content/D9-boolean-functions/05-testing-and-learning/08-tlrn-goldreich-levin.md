---
title: Find the large coefficients with queries
---

By @prop:tlrn-large-coefficients, a Boolean function has at most $1/\theta^2$ coefficients of absolute value at least $\theta$. The low-degree algorithm finds them only if we know in advance a small family that contains them. In this section we may ask for $f(x)$ at points of our choice. With such queries we can find all the large coefficients, wherever they are, with a count of queries that is polynomial in $n$ and $1/\theta$. The method is due to Goldreich and Levin [@goldreichlevin1989]; we follow the form in [@odonnell2014, Section 3.5], with our own constants.

## Weights of prefixes

Fix $k$ with $0 \le k \le n$. Write a point as $(y, z)$, where $y \in \{-1, 1\}^k$ holds the coordinates $1, \dots, k$ and $z$ holds the coordinates $k + 1, \dots, n$. For a set $S \subseteq [k]$, put

$$ W_{S \mid k}[f] = \sum_{T \subseteq \{k+1, \dots, n\}} \hat{f}(S \cup T)^2 . $$

This is the weight of all the sets whose part in $[k]$ is $S$. We call $S$ a *prefix* at level $k$.

::: lemma lem:tlrn-prefix (Weights of prefixes) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$, $0 \le k \le n$ and $S \subseteq [k]$.

1. $W_{S \mid k}[f] = \mathbb{E}\big[ f(y, z) \chi_S(y) f(y', z) \chi_S(y') \big]$, where $y, y'$ are uniform on $\{-1, 1\}^k$, $z$ is uniform on $\{-1, 1\}^{n-k}$, and the three are independent.
2. $W_{\emptyset \mid 0}[f] = 1$, and $W_{S \mid n}[f] = \hat{f}(S)^2$.
3. For $k < n$, $W_{S \mid k}[f] = W_{S \mid k+1}[f] + W_{S \cup \{k+1\} \mid k+1}[f]$.
4. $\sum_{S \subseteq [k]} W_{S \mid k}[f] = 1$.
:::

::: proof
Part 1. Fix $z$, and let $g_z(y) = f(y, z)$, a function on $k$ bits. Its coefficient at $S$ is $\hat{g}_z(S) = \mathbb{E}_y[f(y, z) \chi_S(y)]$. Since $y$ and $y'$ are independent, the mean over $y$ and $y'$ of the product in part 1 is $\hat{g}_z(S)^2$. By @prop:wcub-restriction with $J = [k]$, the mean of $\hat{g}_z(S)^2$ over $z$ is $\sum_{T} \hat{f}(S \cup T)^2$ over $T \subseteq \{k+1, \dots, n\}$.

Part 2. For $k = 0$ the sum runs over all sets, and Parseval's identity gives $1$. For $k = n$ the only $T$ is $\emptyset$.

Part 3. Split the sets $T \subseteq \{k+1, \dots, n\}$ by whether they contain $k + 1$. Those without $k + 1$ give $W_{S \mid k+1}$, and those with it give $W_{S \cup \{k+1\} \mid k+1}$.

Part 4. Each set $U \subseteq [n]$ is $S \cup T$ for exactly one $S \subseteq [k]$, namely $S = U \cap [k]$. So the sum is $\sum_U \hat{f}(U)^2 = 1$.
:::

By part 1, one sample of $W_{S \mid k}[f]$ costs two queries, at $(y, z)$ and $(y', z)$, and the product of the two values with $\chi_S(y) \chi_S(y')$ is $1$ or $-1$. If $\lvert \hat{f}(U) \rvert \ge \theta$, then each prefix $U \cap [k]$ has $W_{U \cap [k] \mid k}[f] \ge \hat{f}(U)^2 \ge \theta^2$. By part 4, fewer than $4/\theta^2$ prefixes at one level have a weight above $\frac{\theta^2}{4}$.

## The search

The **Goldreich-Levin algorithm**, which we call the search, walks down a binary tree. A vertex at level $k$ is a prefix $S \subseteq [k]$, and its two children are $S$ and $S \cup \{k + 1\}$ at level $k + 1$. The search keeps the prefixes whose estimated weight is large.

::: theorem thm:tlrn-goldreich-levin (Goldreich and Levin) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Let $n \ge 1$, $0 < \theta \le 1$, $0 < \eta < 1$ and

$$ m = \Big\lceil \frac{32}{\theta^4} \ln \frac{16 n}{\theta^2 \eta} \Big\rceil . $$

Run this search with queries to $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Keep $\emptyset$ at level $0$. For $k = 1, \dots, n$, take each child $S'$ at level $k$ of a prefix kept at level $k - 1$. Estimate $W_{S' \mid k}[f]$ by the mean of $m$ independent samples as in @lem:tlrn-prefix, and keep $S'$ if the estimate is at least $\frac{\theta^2}{2}$. If more than $4/\theta^2$ prefixes are kept at a level, stop and report failure. At the end, output the list $L$ of the sets kept at level $n$. Then with probability at least $1 - \eta$:

1. there is no failure, and every $U$ with $\lvert \hat{f}(U) \rvert \ge \theta$ is in $L$;
2. every $U \in L$ has $\lvert \hat{f}(U) \rvert > \frac{\theta}{2}$, and $\lvert L \rvert < 4/\theta^2$.

The search makes at most $8n/\theta^2$ estimates and at most $(16 n / \theta^2) \, m$ queries. It runs in $O(n)$ steps for each query.
:::

::: proof
Plan: on the event that every estimate is within $\frac{\theta^2}{4}$ of its weight, the claims follow from @lem:tlrn-prefix. The cap on the kept prefixes bounds the number of estimates. The union bound over these estimates bounds the probability of the bad event.

*Counts.* Each level has at most $4/\theta^2$ kept prefixes before the search stops, so each level makes at most $8/\theta^2$ estimates, and the $n$ levels make at most $8n/\theta^2$. Each estimate uses $2m$ queries.

*One estimate.* An estimate is the mean of $m$ independent values $\pm 1$ with the mean $W_{S' \mid k}[f]$. Conditioned on all the earlier random choices, the samples of the $j$-th estimate are fresh. So by @thm:hoeffding with $\gamma = \frac{\theta^2}{4}$, the $j$-th estimate is bad, that is, off by at least $\frac{\theta^2}{4}$, with probability at most

$$ 2 \exp\Big( -\frac{m \theta^4}{32} \Big) \le 2 \cdot \frac{\theta^2 \eta}{16 n} = \frac{\theta^2 \eta}{8 n} , $$

by the choice of $m$. Let $B_j$ be the event that a $j$-th estimate is made and is bad. Then $\Pr[B_j] \le \theta^2 \eta / (8n)$. There are at most $8n/\theta^2$ estimates, so by the union bound, the event $G$ that no estimate is bad has probability at least $1 - \eta$.

*On $G$.* A kept prefix has an estimate at least $\frac{\theta^2}{2}$, so its true weight is more than $\frac{\theta^2}{4}$. By @lem:tlrn-prefix, part 4, fewer than $4/\theta^2$ prefixes at a level have such a weight, so the search never fails. Now let $\lvert \hat{f}(U) \rvert \ge \theta$. We show by induction on $k$ that $U \cap [k]$ is kept. For $k = 0$ it is $\emptyset$. If $U \cap [k-1]$ is kept, its child $U \cap [k]$ is estimated, its weight is at least $\theta^2$, and its estimate is more than $\frac{3\theta^2}{4} \ge \frac{\theta^2}{2}$. So it is kept. At level $n$, a kept $U$ has $\hat{f}(U)^2 = W_{U \mid n}[f] > \frac{\theta^2}{4}$, by part 2 of the lemma.

*Time.* A sample draws $2k + (n - k) \le 2n$ fair bits, makes two queries, and computes two characters, in $O(n)$ steps.
:::

The search does not know $f$. It only uses the values that it asks for, and the bound on the queries holds for every $f$. The list gives the sets but not the signs of their coefficients. For $U \in L$, one more estimate of $\hat{f}(U)$ from random examples gives the sign (@lem:tlrn-one-coefficient).

```go file=examples/D9/learn/learn.go region=search
for k := 1; k <= n; k++ {
    low := 1<<k - 1
    var next []int
    est := map[int]float64{}
    for _, s := range live {
        for _, child := range []int{s, s | 1<<(k-1)} {
            var t int64
            for j := 0; j < m; j++ {
                z := rng.IntN(1<<n) &^ low
                y, y2 := rng.IntN(1<<k), rng.IntN(1<<k)
                t += query(y|z) * walsh.Chi(child, y) * query(y2|z) * walsh.Chi(child, y2)
            }
            res.Queries += 2 * m
            res.Estimates++
            e := float64(t) / float64(m)
            est[child] = e
            if e >= theta*theta/2 {
                next = append(next, child)
            }
        }
    }
    res.Levels = append(res.Levels, next)
    res.Weights = append(res.Weights, est)
    if len(next) > limit {
        res.Failed = true
        return res
    }
    live = next
}
```

## An example on three bits

::: example ex:tlrn-search (A search on three bits)
Let $f$ be $\mathrm{Maj}_3$ with the value at $(1, 1, -1)$ changed to $-1$. Its coefficients are

| Set | $\emptyset$ | $\{1\}$ | $\{2\}$ | $\{1, 2\}$ | $\{3\}$ | $\{1, 3\}$ | $\{2, 3\}$ | $\{1, 2, 3\}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\hat{f}$ | $-\frac{1}{4}$ | $\frac{1}{4}$ | $\frac{1}{4}$ | $-\frac{1}{4}$ | $\frac{3}{4}$ | $\frac{1}{4}$ | $\frac{1}{4}$ | $-\frac{1}{4}$ |

At level $1$ the weights are $W_{\emptyset \mid 1} = \frac{3}{4}$ and $W_{\{1\} \mid 1} = \frac{1}{4}$. At level $2$, $W_{\emptyset \mid 2} = \frac{5}{8}$, and the other three prefixes have $\frac{1}{8}$ each. At level $3$ the weight of $\{3\}$ is $\frac{9}{16}$, and the other sets have $\frac{1}{16}$ each. Take $\theta = 0.6$ and $\eta = 0.1$. Then $\frac{\theta^2}{2} = 0.18$, $m = 1777$, and the bound on the queries is $236{,}933$. A run with the seed $(3, 6)$ keeps $\emptyset$ and $\{1\}$ at level $1$, only $\emptyset$ at level $2$, and only $\{3\}$ at level $3$. It returns $L = [\{3\}]$ after $8$ estimates and $28{,}432$ queries.
:::

@fig:tlrn-search shows the tree of this search. The example has $n = 3$, so the table has $8$ values, and the search asks for far more. The search is of use when $n$ is large. For $\mathrm{Maj}_3(x_1, x_5, x_9)$ on $12$ bits with $\theta = 0.5$ and $\eta = 0.1$, the run with the seed $(12, 12)$ returns the four sets $\{1\}$, $\{5\}$, $\{9\}$ and $\{1, 5, 9\}$, each with $\lvert \hat{f} \rvert = \frac{1}{2}$. It makes $74$ estimates, against the bound $384$, with $m = 4581$ and $677{,}988$ queries. The table has only $4096$ values, but the bound grows like $n \log n$, and the table like $2^n$.

::: figure fig:tlrn-search {fig=d9-tlrn-search width=0.8}
The tree of prefixes for @ex:tlrn-search. Each vertex is a prefix with its exact weight $W_{S \mid k}$. The search estimates the weights of the vertices in black and keeps those in the shaded boxes, whose estimates reached $\frac{\theta^2}{2} = 0.18$. The search starts at the root, which has the weight $1$. The gray vertices are never estimated. The search ends with the single set $\{3\}$.
:::

::: check chk:tlrn-goldreich-levin

1. Compute $W_{\{1\} \mid 1}$ for the dictator $x_1$ on $n$ bits.
2. Why can the search never keep more than $4/\theta^2$ prefixes on the event $G$?
3. Give the number $m$ of the theorem for $n = 10$, $\theta = 1$ and $\eta = 0.1$.
:::
