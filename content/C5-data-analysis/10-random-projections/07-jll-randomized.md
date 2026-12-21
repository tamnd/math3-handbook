---
title: Randomized SVD and nearest neighbours
---

Random projections are inside two methods of this volume: the randomized SVD of C3, and fast searches for nearest neighbours. A Link section on martingales ends the section.

## The range finder as a random projection

In this section $A$ is an $m \times n$ matrix, as in C3. Lines 1 and 2 of @alg:svdc-randomized draw an $n \times \ell$ matrix $\Omega$ with independent standard normal entries, where $\ell = k + p$, and take an orthonormal basis $Q$ of the columns of $A \Omega$. Row $i$ of $A\Omega$ is $a_i^{\mathsf T} \Omega = (\Omega^{\mathsf T} a_i)^{\mathsf T}$, where $a_i^{\mathsf T}$ is row $i$ of $A$. So the rows of $A \Omega$ are the rows of $A$ after a Gaussian random projection to $\mathbb{R}^\ell$, without the factor $1/\sqrt{\ell}$.

Why do the projected data keep the leading part of $A$? Let $A = U \Sigma V^{\mathsf T}$ be an SVD, and let $V_1$ hold the first $k$ right singular vectors and $V_2$ the others. Then
$$ A \Omega = U_1 \Sigma_1 \Omega_1 + U_2 \Sigma_2 \Omega_2 , \qquad \Omega_1 = V_1^{\mathsf T} \Omega , \quad \Omega_2 = V_2^{\mathsf T} \Omega . $$
The columns of $V_1$ are orthonormal, so the $k \times \ell$ matrix $\Omega_1$ has independent standard normal entries, as $GU$ in @sec:jll-subspace. When $\Omega_1$ has rank $k$, the first term spans the $k$ leading left singular vectors, and the second term disturbs it little if the least singular value of $\Omega_1$ is not small. For $p = 0$ the matrix $\Omega_1$ is square and often nearly singular. With $p$ more columns, by the theorem of Gordon, the least singular value of $\Omega_1 / \sqrt{\ell}$ is near $1 - \sqrt{k/\ell}$ or larger on average. N. Halko, P. Martinsson and J. Tropp turn this into the bound @eq:svdc-hmt of @prop:svdc-randomized [@halko2011].

@fig:jll-randomized tests the bound on the centred bitmaps, a $1797 \times 1024$ matrix, with $k = 10$. The least error of rank 10 is $343.4$ by @thm:eym-mirsky-approximation, against $\lVert A \rVert_F = 497.4$.

::: figure fig:jll-randomized {fig=c5-jll-randomized width=1}
The randomized range finder of C3 on the centred matrix $A$ of the bitmaps, for $k = 10$ and the oversampling $p$ from 0 to 20. For each of 20 Gaussian matrices $\Omega$ with 30 columns (seed 15) and each $p$, $Q$ is an orthonormal basis of the first $10 + p$ columns of $A\Omega$. A dot is the error $\lVert A - QQ^{\mathsf T} A \rVert_F$ over the least error 343.4 of rank 10, and the solid line is the mean of the 20 ratios. The dashed curve is the bound $(1 + k/(p - 1))^{1/2}$ of @prop:svdc-randomized, drawn from $p = 9$.
:::

The mean ratio is 1.235 at $p = 0$, 1.164 at $p = 5$, 1.109 at $p = 10$ and 1.030 at $p = 20$. The bound is 1.871 at $p = 5$, 1.453 at $p = 10$ and 1.235 at $p = 20$. So the bound holds with much room, and the dots of the 20 draws lie close to their mean.

## Nearest neighbours

Classification by nearest neighbours, in Chapter 5, compares a point with all the stored points. A random projection makes each comparison cost $k$ in place of $d$, and the neighbour that it finds is nearly the nearest one. Let $x_j$ be the nearest point to $x_i$, and let $x_{j'}$ be the point whose image is nearest to $f(x_i)$. Then
$$ (1 - \varepsilon) \lVert x_i - x_{j'} \rVert^2 \le \lVert f(x_i) - f(x_{j'}) \rVert^2 \le \lVert f(x_i) - f(x_j) \rVert^2 \le (1 + \varepsilon) \lVert x_i - x_j \rVert^2 . $$
So $\lVert x_i - x_{j'} \rVert^2 \le \frac{1 + \varepsilon}{1 - \varepsilon} \lVert x_i - x_j \rVert^2$. This is the chain of @thm:jll-sketch again. P. Indyk and R. Motwani built their search for approximate nearest neighbours on this idea [@indyk1998].

The bound is about distances, not about ranks. @alg:jll-knn-recall measures which share of the 10 nearest neighbours in the projected space are among the 10 nearest in the original space. Many squared distances of the bitmaps are equal, so a hit is a projected neighbour whose true squared distance is at most the 10th smallest one.

::: algorithm alg:jll-knn-recall (Recall of the nearest neighbours)
1. for $i = 1, \dots, n$: $\tau_i \leftarrow$ the 10th smallest of $\lVert x_i - x_j \rVert^2$ over $j \ne i$
2. project the points to $z_1, \dots, z_n$
3. $h \leftarrow 0$
4. for $i = 1, \dots, n$:
5. | $N_i \leftarrow$ the 10 indices $j \ne i$ with the smallest $\lVert z_i - z_j \rVert^2$
6. | $h \leftarrow h +$ the number of $j \in N_i$ with $\lVert x_i - x_j \rVert^2 \le \tau_i$
7. return the recall $h / (10 n)$
:::

The function `Recall` computes the recall for several $k$ from one matrix of projected coordinates, and adds the new coordinates to running sums.

```go file=examples/C5/sketch/pairs.go region=jll-knn-recall
// Recall returns, for each checkpoint ks[c], the mean over the points of the share of the m nearest neighbours in
// the first ks[c] columns of Z that are true neighbours. A point j counts as a true neighbour of i when D2[i][j] is
// at most the m-th smallest true squared distance from i, so ties in D2 do no harm.
func Recall(Z, D2 [][]float64, ks []int, m int) []float64 {
    n := len(Z)
    thr := make([]float64, n)
    for i := range n {
        thr[i] = D2[i][nearest(D2[i], i, m)[m-1]]
    }
    P := make([][]float64, n)
    for i := range P {
        P[i] = make([]float64, n)
    }
    out := make([]float64, len(ks))
    r := 0
    for c, k := range ks {
        for i := range n {
            for j := i + 1; j < n; j++ {
                s := 0.0
                for l := r; l < k; l++ {
                    t := Z[i][l] - Z[j][l]
                    s += t * t
                }
                P[i][j] += s
                P[j][i] = P[i][j]
            }
        }
        r = k
        hit := 0
        for i := range n {
            for _, j := range nearest(P[i], i, m) {
                if D2[i][j] <= thr[i] {
                    hit++
                }
            }
        }
        out[c] = float64(hit) / float64(n*m)
    }
    return out
}
```

@fig:jll-neighbours shows the recall on the bitmaps.

::: figure fig:jll-neighbours {fig=c5-jll-neighbours width=1}
The recall of the 10 nearest neighbours of the bitmaps against $k$. The solid line uses the scores on the first $k$ principal directions, and the dashed line the first $k$ rows of the Gaussian matrix of @fig:jll-distortion.
:::

On the bitmaps, the Gaussian map recovers the shares 0.504, 0.732 and 0.827 of the neighbours at $k = 40$, 160 and 400. The principal scores recover 0.859, 0.941 and 0.988. Even at $k = 400$ the distortion is 0.347, which is often larger than the relative gaps between the distances of the 10 nearest neighbours. So the random map changes their order while it keeps their distances. The principal components win again, as in @sec:jll-opening.

## Link: martingales with bounded steps {#sec:jll-link-p3 link=P3}

Every tail bound of this chapter rests on independence. P3 Probability Theory proves a bound in which the terms need not be independent. The later sections of this volume do not depend on this one.

Let $M_0, M_1, \dots, M_n$ be a martingale: each step $D_i = M_i - M_{i-1}$ has the conditional mean 0 given $M_0, \dots, M_{i-1}$. Let $\lvert D_i \rvert \le c_i$. The inequality of Azuma and Hoeffding says that
$$ P(\lvert M_n - M_0 \rvert \ge s) \le 2 \exp\Big( -\frac{s^2}{2 \sum_i c_i^2} \Big) . $$
The proof is the proof of @thm:jll-subgaussian-sum, one step at a time. Given the past, Hoeffding's lemma bounds the conditional moment generating function of $D_i$ by $e^{c_i^2 t^2/2}$, and conditional expectations take the place of the product rule.

For a function of independent variables, let $M_i$ be its conditional mean given the first $i$ of them. If changing variable $i$ changes the function by at most $c_i$, the steps are bounded by $c_i$. This is the inequality of McDiarmid, which bounds quantities that are not sums, such as the count of empty boxes when balls fall into boxes at random.

::: check chk:jll-randomized
1. Why are the rows of $A\Omega$ a random projection of the rows of $A$?
2. In the bound for nearest neighbours, which step uses that $x_{j'}$ is the nearest point in the projected space?
3. Why does @alg:jll-knn-recall count a neighbour by its true squared distance and not by its index?
:::
