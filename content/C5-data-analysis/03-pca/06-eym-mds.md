---
title: Classical multidimensional scaling
---

Sometimes the data are not points but distances: the travel times between cities, or the dissimilarities that people report between pairs of colours. The task is then to place $n$ points $y_1, \dots, y_n$ in $\mathbb{R}^k$ so that their distances match the given ones. Chapter 1 of this volume showed that the squared distances of points fix the Gram matrix of the centred points. This section turns that remark into a method and proves that it is optimal.

Let $D$ be a symmetric $n \times n$ matrix with zero diagonal and entries $d_{ij} \ge 0$, which we read as squared dissimilarities. $D$ is a Euclidean distance matrix if there are points $y_1, \dots, y_n$ in some $\mathbb{R}^k$ with $d_{ij} = \lVert y_i - y_j \rVert^2$ for all $i, j$. Let $J = I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$ be the centring matrix, so $J \mathbf{1} = 0$ and $J y$ is $y$ minus its mean.

## Double centring

::: definition def:eym-double-centring (Double centring)
The **double centring** of a symmetric $n \times n$ matrix $D$ is the matrix $B = -\frac12 J D J$.
:::

::: lean def:eym-double-centring
:::

Let $r_i = \frac1n \sum_l d_{il}$ be the row means of $D$ and $m = \frac{1}{n^2} \sum_{i, l} d_{il}$ its mean. Multiplying out $J D J$ gives
$$ b_{ij} = -\tfrac12 \bigl( d_{ij} - r_i - r_j + m \bigr) . $$ {#eq:eym-double-centre}
So double centring takes away the row and column means, and adds back the mean. Each row and column of $B$ sums to 0, since $B \mathbf{1} = -\frac12 J D J \mathbf{1} = 0$. Thus $B$ always has the eigenvalue 0 with the eigenvector $\mathbf{1}$.

::: theorem thm:eym-torgerson (Torgerson and Schoenberg)
Let $D$ be a symmetric $n \times n$ matrix with zero diagonal, and $B = -\frac12 J D J$. Then $D$ is a Euclidean distance matrix if and only if $B$ is positive semidefinite. In that case the least $k$ for which points in $\mathbb{R}^k$ exist is $\operatorname{rank} B$. Points are the rows of $Y = Q_r \Lambda_r^{1/2}$, where $B = Q \Lambda Q^{\mathsf T}$ with the eigenvalues in decreasing order and $r = \operatorname{rank} B$.
:::

::: proof
Let $d_{ij} = \lVert y_i - y_j \rVert^2$ for the rows $y_i^{\mathsf T}$ of an $n \times k$ matrix $Y$, and let $c_i = \lVert y_i \rVert^2$. Then $d_{ij} = c_i + c_j - 2 y_i^{\mathsf T} y_j$, so $D = c \mathbf{1}^{\mathsf T} + \mathbf{1} c^{\mathsf T} - 2 Y Y^{\mathsf T}$. Since $J \mathbf{1} = 0$, we get $J D J = -2 J Y Y^{\mathsf T} J$, and $B = (JY)(JY)^{\mathsf T}$ is positive semidefinite. Its rank is at most $k$, so $k \ge \operatorname{rank} B$.

Conversely, let $B$ be positive semidefinite, and $Y = Q_r \Lambda_r^{1/2}$. Then $Y Y^{\mathsf T} = Q_r \Lambda_r Q_r^{\mathsf T} = B$, so $y_i^{\mathsf T} y_j = b_{ij}$. By @eq:eym-double-centre with $d_{ii} = d_{jj} = 0$,
$$ \lVert y_i - y_j \rVert^2 = b_{ii} + b_{jj} - 2 b_{ij} = -\tfrac12 \bigl( (-2 r_i + m) + (-2 r_j + m) - 2 (d_{ij} - r_i - r_j + m) \bigr) = d_{ij} . $$
So the rows of $Y$ are points in $\mathbb{R}^r$ with the squared distances $D$.
:::

::: lean thm:eym-torgerson
:::

W. Torgerson gave the method in 1952 [@torgerson1952]. The criterion is older: I. Schoenberg proved it in 1935 [@schoenberg1935], and G. Young and A. Householder stated it with $B$ in 1938 [@younghouseholder1938]. The theorem gives a test that is easy to run. Compute the eigenvalues of $B$, and look for negative ones.

## The best embedding

When $D$ is not Euclidean, or when we want few dimensions, we keep the largest eigenvalues.

::: definition def:eym-classical-mds (Classical multidimensional scaling)
Let $D$ be a symmetric $n \times n$ matrix with zero diagonal and $B = -\frac12 J D J = Q \Lambda Q^{\mathsf T}$, with $\lambda_1 \ge \dots \ge \lambda_n$ and $\lambda_k > 0$. **Classical multidimensional scaling** in dimension $k$ places object $i$ at row $i$ of
$$ Y_k = Q_k \Lambda_k^{1/2} \in \mathbb{R}^{n \times k} . $$ {#eq:eym-mds}
:::

::: lean def:eym-classical-mds
:::

The method is also called classical scaling or classical MDS. Its optimality is a case of @thm:eym-mirsky-approximation for the matrix $B$.

::: theorem thm:eym-mds-optimal (Classical scaling is optimal) {lean="none: Mathlib has no Eckart-Young theorem for the best approximation of low rank in the Frobenius norm, on which classical scaling rests"}
In the setting of @def:eym-classical-mds, among all symmetric positive semidefinite $n \times n$ matrices $G$ of rank at most $k$, the matrix $G = Y_k Y_k^{\mathsf T}$ makes $\lVert B - G \rVert_F$ least, and
$$ \min_G \lVert B - G \rVert_F^2 = \sum_{j > k} \lambda_j^2 . $$ {#eq:eym-mds-optimal}
If $D$ holds the squared distances of the rows of a data matrix $X$, then $B = X_c X_c^{\mathsf T}$, and $Y_k$ gives the principal scores $U_k \Sigma_k = X_c V_k$. If $\sigma_1 > \dots > \sigma_k > \sigma_{k+1}$, the two agree up to the signs of the columns.
:::

::: proof
Split $B = B_+ - B_-$ with $B_+ = \sum_{\lambda_j > 0} \lambda_j q_j q_j^{\mathsf T}$ and $B_- = \sum_{\lambda_j < 0} (-\lambda_j) q_j q_j^{\mathsf T}$. Both are positive semidefinite, and $\operatorname{tr}(B_+ B_-) = 0$. For $G$ positive semidefinite of rank at most $k$,
$$ \lVert B - G \rVert_F^2 = \lVert B_+ - G \rVert_F^2 + \lVert B_- \rVert_F^2 + 2 \operatorname{tr}(G B_-) \ge \lVert B_+ - G \rVert_F^2 + \lVert B_- \rVert_F^2 , $$
since $\operatorname{tr}(G B_-) = \operatorname{tr}(B_-^{1/2} G B_-^{1/2}) \ge 0$. The singular values of $B_+$ are its positive eigenvalues. By @thm:eym-mirsky-approximation in the Frobenius norm, $\lVert B_+ - G \rVert_F^2 \ge \sum_{j > k, \, \lambda_j > 0} \lambda_j^2$. Since $\lambda_k > 0$, all negative $\lambda_j$ have $j > k$, so the two bounds add up to $\sum_{j > k} \lambda_j^2$. For $G = Y_k Y_k^{\mathsf T} = Q_k \Lambda_k Q_k^{\mathsf T}$ we have $B - G = \sum_{j > k} \lambda_j q_j q_j^{\mathsf T}$, which attains the bound.

If $D$ comes from the rows of $X$, the first part of the proof of @thm:eym-torgerson gives $B = (JX)(JX)^{\mathsf T} = X_c X_c^{\mathsf T} = U \Sigma^2 U^{\mathsf T}$. So $\lambda_j = \sigma_j^2$. If $\sigma_1 > \dots > \sigma_k > \sigma_{k+1}$, each eigenvalue $\lambda_j$ with $j \le k$ is simple, so $q_j = \pm u_j$. Then $Y_k = U_k \Sigma_k$ up to these signs, which is $X_c V_k$ by @eq:eym-scores.
:::

So principal components and classical scaling are one method seen from two sides. Principal components start from the $p \times p$ matrix $X_c^{\mathsf T} X_c$, and classical scaling from the $n \times n$ matrix $X_c X_c^{\mathsf T}$, as in @prop:eym-gram-trick. J. Gower made this link in 1966 and called the result principal coordinates [@gower1966].

## The algorithm

::: algorithm alg:eym-mds (Classical scaling)
1. $r_i \leftarrow \frac1n \sum_l d_{il}$ for each $i$, and $m \leftarrow \frac1n \sum_i r_i$
2. $b_{ij} \leftarrow -\frac12 (d_{ij} - r_i - r_j + m)$ for all $i, j$
3. compute $B = Q \Lambda Q^{\mathsf T}$ by the cyclic Jacobi method (@alg:jacobi-eigen)
4. sort the eigenvalues in decreasing order, with their eigenvectors
5. if $\lambda_k \le 0$: stop with an error
6. return the $\lambda_j$ and $Y_k$, whose column $j$ is $\sqrt{\lambda_j} \, q_j$
:::

Lines 1 and 2 cost $O(n^2)$ operations, and each sweep of the Jacobi method costs $O(n^3)$. The function `MDS` of the package `pca` calls `JacobiEig` of the package `examples/C1/eigen`.

```go file=examples/C5/pca/pca.go region=eym-mds
B := DoubleCentre(D)
l, V, _ := eigen.JacobiEig(B, 1e-15)
idx := make([]int, len(l))
for i := range idx {
    idx[i] = i
}
sort.Slice(idx, func(a, b int) bool { return l[idx[a]] > l[idx[b]] })
lam = make([]float64, len(l))
for i, j := range idx {
    lam[i] = l[j]
}
if k > 0 && lam[k-1] <= 0 {
    return lam, nil, ErrNegative
}
Y = make([][]float64, len(B))
for i := range Y {
    Y[i] = make([]float64, k)
    for j := 0; j < k; j++ {
        Y[i][j] = math.Sqrt(lam[j]) * V[i][idx[j]]
    }
}
```

The test `TestMDSRecovers` places 12 random points of $\mathbb{R}^3$ from their squared distances. It finds $\lambda_4 = 0$ to $10^{-10} \lambda_1$, and the new points have the old distances to $10^{-10}$.

## Twenty cities

The file `cities.csv` lists 20 large cities on six continents with their latitudes and longitudes from GeoNames [@geonames]. On a sphere of radius 6371 km we compute the great-circle distances, the lengths of the shortest paths on the surface, and square them to get $D$. Is $D$ a Euclidean distance matrix?

It is not. The matrix $B$ has 10 positive eigenvalues, 9 negative ones and the zero eigenvalue for $\mathbf{1}$. By @thm:eym-torgerson no points in any $\mathbb{R}^k$ have these distances. The two largest eigenvalues hold 75.07 percent of the sum of the positive ones, and the three largest hold 95.42 percent. The test `TestCities` checks the signs and the share 75.07 percent.

@fig:eym-cities draws the configuration $Y_2$. The continents appear in their places, but the map distorts. The plane cannot hold a sphere, so the method squeezes some pairs and stretches others. London and Lagos lie 5020 km apart on the Earth and only 668 km apart on the map. Sydney and Auckland, 2156 km apart, land 3575 km apart. In the right panel most pairs lie near the line of equality, and the squeezed ones fall far below it.

::: figure fig:eym-cities {fig=c5-eym-cities width=0.95}
Classical scaling of the 20 cities from their squared great-circle distances on a sphere of radius 6371 km. Left: the configuration $Y_2$ in the plane, with the names. Right: the 190 distances in the plane against the great-circle distances, with the line of equality. London and Lagos, 5020 km apart, land 668 km apart. Sydney and Auckland, 2156 km apart, land 3575 km apart.
:::

The chord distances, the straight lines through the Earth between the cities, behave differently. They are distances of points in $\mathbb{R}^3$. So $B$ has rank 3, and classical scaling in dimension 3 gives back the distances to $10^{-9}$ km.

::: check chk:eym-mds
1. Find the double centring $B$ of $D = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, and the two points that classical scaling gives in dimension 1.
2. Why does $B$ always have the eigenvalue 0?
3. $D$ holds the squared distances of 100 points of $\mathbb{R}^5$. What is the largest possible rank of $B$?
:::
