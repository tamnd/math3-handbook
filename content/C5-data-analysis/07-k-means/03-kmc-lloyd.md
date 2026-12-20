---
title: Lloyd's algorithm
---

@sec:kmc-problem split the k-means problem into two easy halves. The oldest method for the whole problem takes the two halves in turn.

::: definition def:kmc-lloyd (Lloyd's algorithm)
**Lloyd's algorithm** starts from centres $M = (m_1, \dots, m_k)$ and repeats two steps. The assignment step puts each point in the cluster of a nearest centre. A point keeps its old label when its old centre is among the nearest ones, and otherwise it takes the least index of a nearest centre. The update step moves each centre to the mean of its cluster, and the centre of an empty cluster stays where it is. The algorithm stops when an assignment step changes no label.
:::

The first assignment gives the Voronoi partition of the starting centres. The rule for ties matters for the proof below: a point changes its cluster only when another centre is strictly nearer. The centre of an empty cluster stays, so it can win points back at a later step. Some programs move it to a far point in place of this.

::: algorithm alg:kmc-lloyd (Lloyd's algorithm)
1. $\ell \leftarrow$ the labels of the Voronoi partition of the points for $M$ (@def:kmc-voronoi)
2. repeat:
3. | for $j = 1, \dots, k$: if $C_j = \{ i : \ell_i = j \}$ is not empty, $m_j \leftarrow \bar x_{C_j}$
4. | $\ell'_i \leftarrow$ the label of a nearest centre of $x_i$, with $\ell'_i = \ell_i$ when $m_{\ell_i}$ is among the nearest
5. | if $\ell' = \ell$: return $\ell$ and $M$
6. | $\ell \leftarrow \ell'$
:::

Each step costs $O(nkp)$ operations, for the $nk$ distances in the assignment step. The function `Lloyd` of the package `cluster` does lines 1 to 6. It records the objective after each update step, and it stops after a given number of steps if the labels still move.

```go file=examples/C5/cluster/kmeans.go region=kmc-lloyd
M = M0
lab = Assign(X, M, nil)
for t := 1; t <= iters; t++ {
    M = Means(X, lab, M) // the update step
    trace = append(trace, WCSS(X, lab, M))
    next := Assign(X, M, lab) // the assignment step, which keeps a label on a tie
    same := true
    for i := range lab {
        if next[i] != lab[i] {
            same = false
        }
    }
    if same {
        return lab, M, trace, t
    }
    lab = next
}
```

@fig:kmc-lloyd runs the algorithm on 90 simulated points in three round groups, from a poor start with all three centres at the left. After the first update the centres lie far apart, and after the fourth one no label changes.

::: figure fig:kmc-lloyd {fig=c5-kmc-lloyd width=0.95}
Four steps of Lloyd's algorithm on 90 points, 30 around each of $(0, 0)$, $(4, 0)$ and $(2, 3.4)$, from the centres $(-1, -1)$, $(-1, 0)$ and $(-1, 1)$. Panel $t$ shows the clusters after assignment step $t$, and an arrow from each centre before the update step (hollow) to the mean of its cluster after it (filled). The objective after the update falls from 294.04 to 89.22, 65.93 and 64.14. The fourth assignment changes no label, and the final clusters are the three groups.
:::

## The algorithm stops

::: theorem thm:kmc-lloyd-terminates (Lloyd's algorithm stops at a local minimum)
Run @alg:kmc-lloyd from any centres, and let $W^t = W(\mathcal{C}^t, M^t)$ be the objective after update step $t$.

1. $W^{t+1} \le W^t$ for every $t$, and $W^{t+1} < W^t$ when the assignment step between them changes a label.
2. The algorithm stops after at most $k^n$ steps, at a partition that no step changes.
3. Let $M$ be the final centres. If no point has two nearest centres in $M$, then $M$ is a local minimum of $\varphi$ of @eq:kmc-phi. If moreover no cluster is empty, then $\varphi(M') > \varphi(M)$ for all $M' \ne M$ near $M$.
:::

::: proof
Let $\ell^t$ be the labels used by update step $t$, and $\mathcal{C}^t$ their partition. The update step puts the mean of each nonempty cluster of $\mathcal{C}^t$ into $M^t$, so $W^t = W(\mathcal{C}^t)$. The centres of empty clusters add nothing to $W(\mathcal{C}^t, M^t)$.

The next assignment step compares the terms of each point. A point that keeps its label keeps its term. A point that changes its label moves to a centre that is strictly nearer, by the rule for ties. So $W(\mathcal{C}^{t+1}, M^t) \le W^t$, with strict inequality if a label changes. The next update step replaces the centres by the means, and @prop:kmc-mean, applied to each cluster, gives $W^{t+1} = W(\mathcal{C}^{t+1}) \le W(\mathcal{C}^{t+1}, M^t)$. Together these prove part 1.

For part 2, suppose the labels change at each of the steps $1, \dots, t$. By part 1 the values $W(\mathcal{C}^1) > W(\mathcal{C}^2) > \dots$ are strictly decreasing, so no labelling occurs twice. There are $k^n$ labellings, so $t \le k^n$, and the algorithm stops. At the stop the assignment step gives the labels back, and an update step with these labels gives the same means. So no step changes the partition.

For part 3, let $\mathcal{C}$ be the final partition. Each point lies in the cluster of a nearest centre, and by assumption this centre is the only nearest one. Let $\delta > 0$ be the least gap, over all points, between the distance to the second nearest centre and the distance to the nearest. Let $M'$ have $\lVert m'_j - m_j \rVert < \delta / 2$ for each $j$. By the triangle inequality each distance changes by less than $\delta / 2$, so each point still has $m'_{\ell_i}$ as its only nearest centre in $M'$. So $\varphi(M') = W(\mathcal{C}, M')$. Each nonempty cluster has its mean in $M$, and @prop:kmc-mean gives
$$ \varphi(M') = W(\mathcal{C}) + \sum_{j : C_j \ne \emptyset} |C_j| \, \lVert m'_j - m_j \rVert^2 \ge W(\mathcal{C}) = \varphi(M) . $$
If no cluster is empty, the sum is positive for $M' \ne M$.
:::

The bound $k^n$ is far too large. In practice the algorithm stops after a few dozen steps, and on @fig:kmc-lloyd after four. The test `TestLloydNeverIncreases` checks part 1 on the penguins and on simulated data, for $k = 2, \dots, 6$ and ten random starts each.

The theorem says nothing about the quality of the stop. The final partition is a fixed point of the two steps: each cluster lies in the Voronoi cell of its own mean. Many partitions have this property. Part 3 needs its assumption. A point at the same distance from two centres can be moved to the other one at no cost, and a small move of that centre then lowers $\varphi$ (@exr:kmc-lloyd-ties).

## Bad local minima and restarts

@fig:kmc-local-min shows a fixed point that is far from the best partition. The data have four round groups at the corners of a rectangle. Two centres start in the lower left group, and one starts between the two right groups. After one step the two right groups form one cluster, with its mean in the empty space between them. Each point of the right groups is nearer to this mean than to any other centre, so no assignment step moves it. The two centres in the lower left group share it, and no step pulls either of them away.

::: figure fig:kmc-local-min {fig=c5-kmc-local-min width=0.95}
Lloyd's algorithm on 100 points, 25 around each corner of the rectangle with the corners $(0, 0)$ and $(6, 5)$. Left: from the start $(0, -0.5)$, $(0, 0.5)$, $(0, 5)$, $(6, 2.5)$ the algorithm stops after one step at $W = 377.35$. Two centres split the lower left group, and one cluster holds both right groups (grey squares). Right: one cluster for each group, with $W = 76.67$, the least value that any run finds. Large dots are the final centres.
:::

The cure is to start again. From 200 starts at $k$ distinct points chosen uniformly from the data, 133 runs reach the four groups, with $W = 76.67$. The other 67 stop between 364.21 and 529.88. The function `KMeans` runs the algorithm from several starts and keeps the run with the least $W$. If each run fails with the probability $67/200$, independently, then ten runs all fail with the probability $(67/200)^{10} \approx 1.8 \cdot 10^{-5}$. The test `TestLloydRuns` checks these counts and the numbers of @fig:kmc-lloyd.

Restarts work when a good run is common. With many clusters of different sizes, a uniform start often puts two centres in one large group and none in a small one, and then most runs fail. @sec:kmc-plusplus chooses the start with more care.

::: check chk:kmc-lloyd
1. Run one assignment step and one update step by hand for the points 0, 1, 4 and 6 on the line, from the centres 0 and 1.
2. Why does the proof of @thm:kmc-lloyd-terminates need the rule that a point keeps its label on a tie?
3. A run of Lloyd's algorithm stops with an empty cluster. Can its final centres be a strict local minimum of $\varphi$?
:::
