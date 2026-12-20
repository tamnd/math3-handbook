---
title: k-means++
---

A uniform start puts the centres where the points are dense. A good start should also reach the groups that are small and far away. Arthur and Vassilvitskii proposed to choose each new centre with a probability that grows with its distance from the centres chosen so far [@arthur2007].

::: definition def:kmc-plusplus (k-means++ seeding)
Let $M$ be a nonempty set of centres. For a point $x$ let $D(x) = \min_{m \in M} \lVert x - m \rVert$. The seeding **k-means++** chooses $k$ centres from the points. The first centre is a point chosen uniformly. While fewer than $k$ centres are chosen, the next centre is $x_i$ with the probability
$$ \frac{D(x_i)^2}{\sum_{l=1}^{n} D(x_l)^2} , $$ {#eq:kmc-d2}
where $D$ refers to the centres chosen so far. This rule is called $D^2$ sampling.
:::

A point that is already a centre has $D = 0$, so it is never chosen twice. If all $D(x_l)$ are 0, the points are fewer than $k$ distinct ones, and a program stops. Lloyd's algorithm then starts from the $k$ seeds. The name k-means++ often means the whole method, the seeding followed by Lloyd's algorithm.

::: algorithm alg:kmc-plusplus (k-means++ seeding)
1. choose $c$ uniformly from $\{1, \dots, n\}$, and set $M \leftarrow (x_c)$
2. $d_i \leftarrow \lVert x_i - x_c \rVert^2$ for $i = 1, \dots, n$
3. while $M$ has fewer than $k$ centres:
4. | draw $u$ uniformly from $[0, d_1 + \dots + d_n)$
5. | $c \leftarrow$ the least index with $d_1 + \dots + d_c > u$
6. | append $x_c$ to $M$, and set $d_i \leftarrow \min(d_i, \lVert x_i - x_c \rVert^2)$ for each $i$
7. return $M$
:::

Lines 4 and 5 draw $c$ by @eq:kmc-d2, through the cumulative sums of the $d_i$. Line 6 keeps $d_i = D(x_i)^2$ up to date, so the seeding costs $O(nkp)$ operations, as much as one step of Lloyd's algorithm. The function `SeedPlusPlus` of the package `cluster` follows the lines.

```go file=examples/C5/cluster/kmeans.go region=kmc-plusplus
n := len(X)
M := [][]float64{append([]float64(nil), X[r.Intn(n)]...)}
d2 := make([]float64, n)
for i, x := range X {
    d2[i] = SqDist(x, M[0])
}
cum := make([]float64, n)
for len(M) < k {
    total := 0.0
    for i := range d2 {
        total += d2[i]
        cum[i] = total
    }
    u, c := r.Float()*total, 0
    for c < n-1 && cum[c] <= u { // the first point with cum[c] > u
        c++
    }
    M = append(M, append([]float64(nil), X[c]...))
    for i, x := range X {
        d2[i] = math.Min(d2[i], SqDist(x, X[c]))
    }
}
```

## The guarantee

::: theorem thm:kmc-plusplus (Arthur and Vassilvitskii)
Let $M$ be the $k$ centres of k-means++ seeding. Then
$$ E \, \varphi(M) \le 8 (\ln k + 2) \, W_k . $$
:::

We state the theorem without proof, and @exr:kmc-plusplus follows the proof. The bound is for the seeds before Lloyd's algorithm. Lloyd's algorithm can only lower the cost, by part 1 of @thm:kmc-lloyd-terminates, since $\varphi$ of the seeds is the cost of the first partition about the seeds. Arthur and Vassilvitskii also give data on which the factor of order $\log k$ is needed. No such bound holds for uniform seeding. Two close groups and one far point can make the ratio as large as we like (@chk:kmc-plusplus).

The proof rests on two lemmas about one cluster $A$ of an optimal partition. For a set $A$ of indices and centres $M$, write $\varphi_A(M) = \sum_{i \in A} \min_{m \in M} \lVert x_i - m \rVert^2$, the part of $\varphi(M)$ that comes from $A$. The first lemma covers the first centre, which is uniform.

::: lemma lem:kmc-first-centre (The first centre)
Let $A$ be a nonempty set of indices, and let $a$ be chosen uniformly from $A$. Then $E \, \varphi_A(\{x_a\}) = 2 W(A)$.
:::

::: proof
By @eq:kmc-pairs,
$$ E \, \varphi_A(\{x_a\}) = \frac{1}{|A|} \sum_{a \in A} \sum_{i \in A} \lVert x_i - x_a \rVert^2 = 2 W(A) . $$
:::

So a uniform point of a cluster costs twice the optimum for that cluster, in expectation. The second lemma says that a later centre does almost as well, though it is drawn by @eq:kmc-d2 and not uniformly. Given that $D^2$ sampling picks a point of $A$, the point is $x_a$ with the probability $D(x_a)^2 / \sum_{i \in A} D(x_i)^2$.

::: lemma lem:kmc-uncovered-cluster (A cluster without a centre)
Let $M$ be a set of centres and $A$ a set of indices with $\sum_{i \in A} D(x_i)^2 > 0$. Choose $a \in A$ with the probability $D(x_a)^2 / \sum_{i \in A} D(x_i)^2$. Then
$$ E \, \varphi_A(M \cup \{x_a\}) \le 8 W(A) . $$
:::

::: proof
After $x_a$ joins the centres, the point $x_i$ costs $\min \bigl( D(x_i), \lVert x_i - x_a \rVert \bigr)^2$. Fix $a$. For each $l \in A$ the triangle inequality gives $D(x_a) \le D(x_l) + \lVert x_l - x_a \rVert$, and $(s + t)^2 \le 2 s^2 + 2 t^2$ gives $D(x_a)^2 \le 2 D(x_l)^2 + 2 \lVert x_l - x_a \rVert^2$. The mean over $l \in A$ is
$$ D(x_a)^2 \le \frac{2}{|A|} \sum_{l \in A} D(x_l)^2 + \frac{2}{|A|} \sum_{l \in A} \lVert x_l - x_a \rVert^2 . $$
Put $\Sigma = \sum_{l \in A} D(x_l)^2$. Then
$$ E \, \varphi_A(M \cup \{x_a\}) = \sum_{a \in A} \frac{D(x_a)^2}{\Sigma} \sum_{i \in A} \min \bigl( D(x_i), \lVert x_i - x_a \rVert \bigr)^2 . $$
Replace $D(x_a)^2$ by its bound. In the first part bound the minimum by $\lVert x_i - x_a \rVert^2$, and in the second part by $D(x_i)^2$. The first part becomes $\frac{2}{|A|} \sum_{a \in A} \sum_{i \in A} \lVert x_i - x_a \rVert^2$. In the second part the factor $\sum_{i \in A} D(x_i)^2 = \Sigma$ cancels, and it becomes $\frac{2}{|A|} \sum_{a \in A} \sum_{l \in A} \lVert x_l - x_a \rVert^2$. By @eq:kmc-pairs each part is $2 \cdot 2 W(A)$, so the sum is at most $8 W(A)$.
:::

The theorem follows from the lemmas by induction on the number of optimal clusters that have no centre yet. Each $D^2$ draw lands in such a cluster with a probability that grows with the cost of these clusters. When it lands there, @lem:kmc-uncovered-cluster bounds the new cost by $8 W(A)$. When it lands in a cluster that has a centre, the draw is wasted, but this happens with small probability while the cost is high. The wasted draws multiply the factor 8 by $1 + H_{k-1}$, with the harmonic number $H_{k-1} = 1 + \frac12 + \dots + \frac{1}{k-1} \le 1 + \ln k$. This gives $8 (\ln k + 2)$.

## A test with a known optimum

To compare seedings we need data whose optimum we know. The simulated data of @fig:kmc-plusplus have nine groups of 10 to 50 points in steps of 5, 270 in all, uniform in discs of radius 1 around the points $(20 i, 20 j)$ for $i, j = 0, 1, 2$. The groups have $W^* = 130.36$, and two points of different groups are at least $D = 18.13$ apart.

The groups are the optimal partition for $k = 9$. Take a partition into at most nine clusters. If each cluster lies inside one group, then each group needs its own cluster, and the partition is the groups. Otherwise some cluster $C$ holds points of at least two groups. Let $q$ be the largest number of its points from one group. At least $|C|(|C| - q)$ ordered pairs of $C$ come from different groups, each with a squared distance of at least $D^2$. By @eq:kmc-pairs,
$$ W(C) \ge \frac{1}{2 |C|} \, |C| (|C| - q) \, D^2 \ge \frac{D^2}{2} = 164.41 > W^* . $$

@fig:kmc-plusplus runs Lloyd's algorithm 100 times from uniform seeds and 100 times from k-means++ seeds. Uniform seeds reach the optimum in 4 runs. Their mean ratio to $W^*$ is 63.56, and the worst is 176.34. k-means++ seeds reach it in 94 runs, with the mean ratio 2.16 and the worst 22.57. The seeds of k-means++ cost $4.29 W^*$ on the mean before Lloyd's algorithm starts, far below the bound $8 (\ln 9 + 2) = 33.58$ of @thm:kmc-plusplus. Uniform seeds cost $243.65 W^*$ on the mean. Lloyd's algorithm also runs longer from uniform seeds, 4.62 steps on the mean against 1.13. The test `TestKnownOptimum` checks these numbers.

::: figure fig:kmc-plusplus {fig=c5-kmc-plusplus width=0.8}
The ratio $W / W^*$ of the final cost of Lloyd's algorithm to the optimum, for 100 runs from uniform seeds and 100 runs from k-means++ seeds, on a log scale. The data are nine groups of 10 to 50 points in discs of radius 1, 20 apart. Each box spans the middle half of the ratios, with the median as a line and whiskers to the least and the largest ratio. The dots are the 100 ratios. The medians are 57.67 and 1.
:::

A failed run of k-means++ joins two small groups under one centre and splits a large group with another. Such a run costs about 20 times the optimum. A failed uniform run makes several such errors at once.

::: check chk:kmc-plusplus
1. The centres so far are 0 and 10 on the line, and the other points are 1, 4 and 9. Find the probability with which $D^2$ sampling picks each point.
2. Why does the bound of @thm:kmc-plusplus still hold after Lloyd's algorithm runs from the seeds?
3. The data are $m$ points at 0, $m$ points at 1 and one point at $L$, with $k = 2$ and $L$ large. Find $W_2$. Show that two uniform seeds miss the point at $L$ with the probability $(2m - 1)/(2m + 1)$, and that the seeds then cost at least $(L - 1)^2$.
:::
