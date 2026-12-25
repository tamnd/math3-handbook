---
title: Principal components by the SVD
---

Let $X \in \mathbb{R}^{n \times p}$ have mean $\bar x$ and centred data $X_c = X - \mathbf{1} \bar x^{\mathsf T}$ of rank $r$. Write the thin SVD as $X_c = U \Sigma V^{\mathsf T}$, with $U \in \mathbb{R}^{n \times r}$ and $V \in \mathbb{R}^{p \times r}$ with orthonormal columns and $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_r)$, $\sigma_1 \ge \dots \ge \sigma_r > 0$. Then
$$ S = \frac{1}{n - 1} X_c^{\mathsf T} X_c = V \, \frac{\Sigma^2}{n - 1} \, V^{\mathsf T} , \qquad \lambda_j = \frac{\sigma_j^2}{n - 1} , $$ {#eq:eym-s-from-svd}
and the eigenvalues $\lambda_{r+1}, \dots, \lambda_p$ are 0. This is @thm:pca-svd. We write $U_k$ and $V_k$ for the first $k$ columns of $U$ and $V$, and $\Sigma_k = \operatorname{diag}(\sigma_1, \dots, \sigma_k)$.

## Scores, loadings and reconstruction

::: definition def:eym-scores (Loadings and scores)
Let $X_c = U \Sigma V^{\mathsf T}$ be the thin SVD of the centred data. The column $v_j$ of $V$ is the **loading** vector of component $j$, and its entry $v_{lj}$ is the loading of variable $l$ on component $j$. The score of row $i$ on component $j$ is $z_{ij} = (x_i - \bar x)^{\mathsf T} v_j$. The scores on the first $k$ components form the $n \times k$ matrix
$$ X_c V_k = U_k \Sigma_k . $$ {#eq:eym-scores}
The reconstruction of row $i$ from $k$ components is $\hat x_i = \bar x + V_k V_k^{\mathsf T} (x_i - \bar x)$.
:::

::: lean def:eym-scores
:::

The loading vectors are the principal directions of A1. The word loading stresses that $v_{lj}$ says how much variable $l$ weighs in component $j$. Some books scale the loadings by $\sqrt{\lambda_j}$, and @sec:eym-beyond meets that scaling in the biplot. Each $v_j$ is fixed only up to its sign when the $\sigma_j$ are distinct. A program fixes the sign, for example by making the entry of largest modulus positive, and then turns $u_j$ with it.

@fig:eym-mean-loadings draws the loadings of the digits as images. The first loading is dark at the left of the lower middle, and light at the top and bottom of the centre columns and at the upper right. An image with a high first score has ink where a four or a six has its stroke. The fours have the mean first score 22.3 and the sixes 16.2, against 5.4 for the ones. The second loading is a dark vertical bar in the two middle columns, light at the lower right. A high second score belongs to the sevens (mean 15.8) and the ones (12.7), whose strokes run down the middle. The later loadings show finer patterns, and they hold less variance.

::: figure fig:eym-mean-loadings {fig=c5-eym-mean-loadings width=0.95}
The mean digit $\bar x$ (left) and the first six loadings $v_1, \dots, v_6$ of the digits, each drawn as an image of 8 by 8 pixels. The mean runs from white (0) to black (16), and a loading from white ($-0.4$) through grey (0) to black ($0.4$). The variances of the six components are 179.01, 163.72, 141.79, 101.10, 69.51 and 59.11.
:::

::: proposition prop:eym-reconstruction-error (Error of the reconstruction)
Let $1 \le k < r$, and let $A_k$ be the truncated SVD of rank $k$ of $A = X_c$ (@eq:svdc-ak). Then $X_c V_k V_k^{\mathsf T} = A_k$, and
$$ \sum_{i=1}^{n} \lVert x_i - \hat x_i \rVert^2 = \lVert X_c - A_k \rVert_F^2 = \sum_{j > k} \sigma_j^2 = (n - 1) \sum_{j > k} \lambda_j . $$ {#eq:eym-reconstruction-error}
:::

::: proof
Since $V^{\mathsf T} V_k$ is the $r \times k$ matrix with the identity on top and zeros below, $X_c V_k = U \Sigma V^{\mathsf T} V_k = U_k \Sigma_k$. So $X_c V_k V_k^{\mathsf T} = U_k \Sigma_k V_k^{\mathsf T} = A_k$. Row $i$ of $X_c - X_c V_k V_k^{\mathsf T}$ is $\bigl( (x_i - \bar x) - V_k V_k^{\mathsf T} (x_i - \bar x) \bigr)^{\mathsf T} = (x_i - \hat x_i)^{\mathsf T}$. So the sum on the left is $\lVert X_c - A_k \rVert_F^2$. Now $X_c - A_k = \sum_{j > k} \sigma_j u_j v_j^{\mathsf T}$ is an SVD with the singular values $\sigma_{k+1}, \dots, \sigma_r$, and @thm:norm-sigma gives $\sum_{j > k} \sigma_j^2$. The last form is @eq:eym-s-from-svd.
:::

::: lean prop:eym-reconstruction-error
:::

This is @thm:best-subspace again, with the reconstruction in place of the projection. The relative error of the whole data is $\lVert X_c - A_k \rVert_F / \lVert X_c \rVert_F$. Its square is the share of the variance that the first $k$ components do not hold.

@fig:eym-reconstruction rebuilds one zero. Its first score is $-1.26$, small against its second score $-21.27$. So one component gives back almost the mean digit, and two components already draw the ring. With 20 components the error is a quarter of the distance from the mean.

::: figure fig:eym-reconstruction {fig=c5-eym-reconstruction width=0.95}
The first image of the digits, a zero (left), and its reconstructions $\hat x$ from $k = 1, 2, 5, 10$ and 20 components. The relative errors $\lVert x - \hat x \rVert / \lVert x - \bar x \rVert$ are 1.00, 0.74, 0.48, 0.38 and 0.26. The first two scores of the image are $-1.26$ and $-21.27$.
:::

## Why the program uses the SVD

The eigenvalues of $S$ and the SVD of $X_c$ give the same components in exact arithmetic. In floating point they differ. A backward stable SVD finds each $\sigma_j$ with an absolute error of about $u \sigma_1$, where $u$ is the unit roundoff (@thm:svdc-perturbation). So $\lambda_j$ comes out with the relative error $u \sigma_1 / \sigma_j$. To form $S$ we round its entries, with errors of about $u \lVert S \rVert_2 = u \lambda_1$. Then even a perfect eigenvalue program finds $\lambda_j$ only with the relative error $u \lambda_1 / \lambda_j = u (\sigma_1 / \sigma_j)^2$.

Forming $S$ squares the ratio. With $\sigma_1 / \sigma_j = 10^6$ and $u \approx 10^{-16}$, the SVD gives $\lambda_j$ to about 10 digits and the route through $S$ to about 4. The thin SVD costs $O(np \min(n, p))$ operations, the same order as forming $S$ when $n \ge p$. So the program never forms $S$.

::: algorithm alg:eym-pca (Principal components by the thin SVD)
1. $\bar x \leftarrow$ the column means of $X$
2. $X_c \leftarrow X - \mathbf{1} \bar x^{\mathsf T}$
3. compute the thin SVD $X_c = U \Sigma V^{\mathsf T}$ by bidiagonalization and the Golub-Reinsch algorithm (@alg:svdc-bidiagonalize, @alg:svdc-golub-reinsch)
4. for $j = 1, \dots, r$:
5. | if the entry of largest modulus of $v_j$ is negative: $v_j \leftarrow -v_j$ and $u_j \leftarrow -u_j$
6. $\lambda_j \leftarrow \sigma_j^2 / (n - 1)$ for each $j$
7. return $\bar x$, $V$, the $\lambda_j$ and the scores $U_k \Sigma_k$
:::

The function `PCA` of the package `pca` does lines 1 to 6. It calls `svd.SVD` of the package `examples/C3/svd`, the program of C3 Chapter 5.

```go file=examples/C5/pca/pca.go region=eym-pca
Xc, m := Centre(X)
U, sigma, V, _, err := svd.SVD(Xc)
if err != nil {
    return nil, err
}
for j := range sigma {
    big := 0
    for i := 1; i < V.Rows; i++ {
        if math.Abs(V.At(i, j)) > math.Abs(V.At(big, j)) {
            big = i
        }
    }
    if V.At(big, j) < 0 {
        for i := 0; i < V.Rows; i++ {
            V.Set(i, j, -V.At(i, j))
        }
        for i := 0; i < U.Rows; i++ {
            U.Set(i, j, -U.At(i, j))
        }
    }
}
lam := make([]float64, len(sigma))
for j, s := range sigma {
    lam[j] = s * s / float64(X.Rows-1)
}
```

The test `TestIrisEigenvalues` runs it on the 150 iris flowers of `bezdekIris.data` [@fisher1936; @anderson1935; @bezdek1999]. It finds the eigenvalues 4.2282, 0.2427, 0.0782 and 0.0238. The first component holds 92.46 percent of the variance, and @exr:eym-iris-share asks you to check this.

## More variables than rows

A gene expression study may have $n = 100$ samples and $p = 20000$ genes. Then $S$ has order 20000, while the data has rank at most 99. The rows give a small matrix with the same information, the Gram matrix of the centred rows from Chapter 1 of this volume.

::: proposition prop:eym-gram-trick (The Gram matrix of the centred rows)
Let $G = X_c X_c^{\mathsf T} \in \mathbb{R}^{n \times n}$. Then $G = U \Sigma^2 U^{\mathsf T}$, so the nonzero eigenvalues of $G$ are $\sigma_1^2, \dots, \sigma_r^2$, with the eigenvectors $u_1, \dots, u_r$. For $j \le r$ the loadings and scores are
$$ v_j = \frac{1}{\sigma_j} X_c^{\mathsf T} u_j , \qquad X_c v_j = \sigma_j u_j . $$ {#eq:eym-gram-trick}
Forming $G$ and its eigenvalues costs $O(n^2 p + n^3)$ operations, against $O(n p^2 + p^3)$ for $S$.
:::

::: lean prop:eym-gram-trick
:::

The proof multiplies out the thin SVD (@exr:eym-gram-trick). For the genes the eigenvalue problem has order 100 in place of 20000. The proposition matters more than its cost suggests. The scores depend on the data only through the inner products of the centred rows. @sec:eym-mds uses this to place points when only their distances are known.

## The variational form

A1 found the principal directions one at a time. Two results of A2 and C3 give all $k$ of them at once. The Rayleigh quotient $R_S(v) = v^{\mathsf T} S v / v^{\mathsf T} v$ is the variance along the line of $v \ne 0$. The theorem of Courant and Fischer (@thm:man-courant-fischer) says
$$ \lambda_k = \max_{\dim \mathcal{V} = k} \; \min_{v \in \mathcal{V}, \, v \ne 0} R_S(v) . $$ {#eq:eym-courant-fischer}
So $\lambda_k$ is the largest variance that every line of some subspace of dimension $k$ can be sure to have. The subspace that attains it is the span of $V_k$.

The sum of the variances has a maximum form as well. Ky Fan proved [@fan1951] that for a symmetric $S$ and $1 \le k \le p$,
$$ \max \bigl\{ \operatorname{tr}(W^{\mathsf T} S W) : W \in \mathbb{R}^{p \times k}, \; W^{\mathsf T} W = I_k \bigr\} = \lambda_1 + \dots + \lambda_k , $$ {#eq:eym-trace-max}
with the maximum at $W = V_k$. The trace $\operatorname{tr}(W^{\mathsf T} S W) = \lVert X_c W \rVert_F^2 / (n - 1)$ is the variance of the projections onto the span of $W$. By Pythagoras, $\lVert X_c \rVert_F^2$ is this projected part plus the squared distances to the span. So @eq:eym-trace-max is @thm:best-subspace in another form.

::: check chk:eym-svd
1. A centred data matrix with $n = 10$ rows has the singular values 6, 3 and 0. Find the eigenvalues of $S$ and the share of the first component.
2. A program changes the sign of $v_j$. Why must it change the sign of $u_j$ as well?
3. Data has $n = 50$ rows and $p = 10000$ columns. Which matrix of which order does the route of @prop:eym-gram-trick diagonalize?
:::
