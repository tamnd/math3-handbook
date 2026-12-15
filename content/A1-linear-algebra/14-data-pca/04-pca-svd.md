---
title: PCA by the SVD
---

The covariance matrix is $S = X_c^{\mathsf T}X_c/(N - 1)$, and Chapter 13 found the eigenvectors of a matrix $A^{\mathsf T}A$ in the SVD of $A$. So the principal directions come from the SVD of the centred data, and $S$ is not needed.

::: theorem thm:pca-svd (PCA from the SVD)
Let $X_c$ be the centred data of an $N \times d$ data matrix, with the singular value decomposition $X_c = U\Sigma W^{\mathsf T}$ and the singular values $\sigma_1 \ge \sigma_2 \ge \dots$. Then:

1. the columns $\mathbf{w}_1, \dots, \mathbf{w}_d$ of $W$ are principal directions of the data;
2. the variance along $\mathbf{w}_k$ is $\lambda_k = \sigma_k^2/(N - 1)$, with $\sigma_k = 0$ for $k > \min(N, d)$;
3. the matrix of the scores is $Z = X_cW = U\Sigma$, so the scores on direction $k$ are $\mathbf{z}_k = \sigma_k\mathbf{u}_k$.
:::

::: proof
Since $U^{\mathsf T}U = I$,
$$ S = \frac{1}{N - 1}W\Sigma^{\mathsf T}U^{\mathsf T}U\Sigma W^{\mathsf T} = W\Bigl(\frac{1}{N - 1}\Sigma^{\mathsf T}\Sigma\Bigr)W^{\mathsf T} . $$
The matrix in brackets is diagonal, with the entries $\sigma_k^2/(N - 1)$ in decreasing order, and $W$ is orthogonal. So this is a spectral decomposition of $S$, and parts 1 and 2 follow. For part 3, $X_cW = U\Sigma W^{\mathsf T}W = U\Sigma$, and column $k$ of $U\Sigma$ is $\sigma_k\mathbf{u}_k$.
:::

::: lean thm:pca-svd
:::

The theorem also bounds the number of directions with a positive variance. The rank of $X_c$ is at most $d$, and at most $N - 1$, because its $d$ columns lie in the subspace of $\mathbb{R}^N$ of vectors with sum 0. So at most $\min(N - 1, d)$ of the $\lambda_k$ are positive. Two points have one direction of positive variance, the direction from one point to the other.

::: example ex:pca-five-svd
For the five points, @ex:pca-five-directions gives $\lambda_1 = 9$ and $\lambda_2 = 1$. So $\sigma_1 = \sqrt{4 \cdot 9} = 6$ and $\sigma_2 = \sqrt{4 \cdot 1} = 2$. The left singular vectors are the scores divided by the singular values:
$$ \mathbf{u}_1 = \frac{\mathbf{z}_1}{6} = \frac{1}{3\sqrt2}(-3, -1, 0, 2, 2), \qquad \mathbf{u}_2 = \frac{\mathbf{z}_2}{2} = \frac{1}{\sqrt2}(0, 0, 0, 1, -1) . $$
Both have length 1, and $X_c = 6\,\mathbf{u}_1\mathbf{w}_1^{\mathsf T} + 2\,\mathbf{u}_2\mathbf{w}_2^{\mathsf T}$.
:::

## The algorithm

::: algorithm alg:pca (Principal component analysis)
Input: an $N \times d$ data matrix $X$ with $N \ge 2$.

1. $\mathbf{m} \leftarrow$ the mean of the rows of $X$; $X_c \leftarrow X - \mathbf{1}\mathbf{m}^{\mathsf T}$
2. compute the thin SVD $X_c = U\Sigma W^{\mathsf T}$
3. $\lambda_k \leftarrow \sigma_k^2/(N - 1)$ for each $k$
4. $Z \leftarrow U\Sigma$, the scores
5. return $\mathbf{m}$, the directions $W$, the variances $\lambda_k$ and the scores $Z$
:::

In Go, the function `PCA` follows the algorithm. It calls `Centre` and the function `SVD` of the package `examples/A1/svd` of Chapter 13, which computes the thin SVD by the one-sided Jacobi method of @alg:svd-jacobi:

```go file=examples/A1/pca/pca.go region=svd
mean, xc := Centre(x)
u, sigma, w, _ := svd.SVD(xc) // xc = U Σ W^T
n := float64(len(x))
variances := make([]float64, len(sigma))
for k, s := range sigma {
    variances[k] = s * s / (n - 1)
}
```

Then it fixes the signs, as @pit:pca-sign describes, and computes the scores:

```go file=examples/A1/pca/pca.go region=scores
scores := make(Matrix, len(u))
for i := range u {
    scores[i] = make([]float64, len(sigma))
    for k, s := range sigma {
        scores[i][k] = u[i][k] * s // the row i of U Σ
    }
}
```

The tests of the package run `PCA` on the five points and check the mean $(4, 5)$, the variances 9 and 1, the direction $(1, 1)/\sqrt2$ and the scores of @ex:pca-five-directions.

## Why not the covariance matrix

You could also compute $S$ with `Covariance` and give it to an eigenvalue program, such as the Jacobi method of Chapter 12. For data of moderate size, with variances of similar sizes, both routes give the same numbers. The SVD route is better in two cases.

The first case is accuracy. The ratio $\lambda_1/\lambda_d$ of the eigenvalues of $S$ is the square of the ratio $\sigma_1/\sigma_d$ of the singular values of $X_c$, as @sec:conditioning found for the normal equations. A variance about $10^{-16}$ times the largest one is at the level of the rounding errors in the entries of $S$, so an eigenvalue program applied to $S$ returns no correct digit of it. @ex:svd-lauchli shows this for a small matrix. The SVD of $X_c$ works with the square roots, the $\sigma_k$, and it finds the same small variance with several correct digits. Small variances matter when you look for features that depend on one another: a variance near 0 says that a combination of the features is almost constant.

The second case is shape. A set of $N = 100$ pictures of $64 \times 64$ pixels has $d = 4096$ features. Then $S$ has about $1.7 \cdot 10^7$ entries, and it takes about $Nd^2 \approx 1.7 \cdot 10^9$ multiplications to form it. The thin SVD of $X_c$ needs only 100 singular vectors, and the Jacobi method works on 100 columns of length 4096. @exr:pca-eigenfaces uses this.

::: check chk:pca-svd
1. The centred data of 11 samples has the singular values 10, 5 and 0. Find the variances along the principal directions and the total variance.
2. A data matrix has $N = 3$ and $d = 5$. At most how many principal directions have a positive variance?
3. In @ex:pca-five-svd, check that $6\,\mathbf{u}_1\mathbf{w}_1^{\mathsf T} + 2\,\mathbf{u}_2\mathbf{w}_2^{\mathsf T}$ has the row $(1, 3)$ in position 4.
:::
