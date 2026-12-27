---
title: The covariance matrix
---

The variance of @eq:pca-variance describes one feature. Two features can also vary together: in the iris data, a flower with a long petal tends to have a long sepal, as @fig:pca-opening shows. The [covariance]{.idx} of the features $j$ and $k$ measures this. It is
$$ s_{jk} = \frac{1}{N - 1}\sum_{i=1}^{N} (x_{ij} - m_j)(x_{ik} - m_k) , $$ {#eq:pca-covariance-entry}
the dot product of the columns $j$ and $k$ of $X_c$, divided by $N - 1$. A term of the sum is positive when the sample lies on the same side of both means, and negative when it lies on opposite sides. So $s_{jk} > 0$ when the two features tend to be large together, and $s_{jk} < 0$ when one tends to be large where the other is small. For $j = k$ the covariance is the variance $s_j^2$.

All the dot products of the columns of $X_c$ are the entries of one matrix product, $X_c^{\mathsf T}X_c$.

::: definition def:sample-covariance (Sample covariance matrix)
Let $X$ be an $N \times d$ data matrix with $N \ge 2$, and let $X_c$ be its centred data. The **sample covariance matrix** of $X$ is the $d \times d$ matrix
$$ S = \frac{1}{N - 1}X_c^{\mathsf T}X_c . $$ {#eq:pca-covariance}
Its entry $(j, k)$ is the covariance $s_{jk}$, and its diagonal entries are the variances $s_1^2, \dots, s_d^2$.
:::

::: lean def:sample-covariance
:::

::: example ex:pca-five-covariance
For the five points of @ex:pca-five-points,
$$ X_c^{\mathsf T}X_c = \begin{bmatrix} -3 & -1 & 0 & 1 & 3 \\ -3 & -1 & 0 & 3 & 1 \end{bmatrix}\begin{bmatrix} -3 & -3 \\ -1 & -1 \\ 0 & 0 \\ 1 & 3 \\ 3 & 1 \end{bmatrix} = \begin{bmatrix} 20 & 16 \\ 16 & 20 \end{bmatrix} , \qquad S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix} . $$
The covariance $4$ is positive: the points rise from left to right.
:::

For the iris data, with the features in the order sepal length, sepal width, petal length, petal width,
$$ S = \begin{bmatrix} 0.686 & -0.042 & 1.274 & 0.516 \\ -0.042 & 0.190 & -0.330 & -0.122 \\ 1.274 & -0.330 & 3.116 & 1.296 \\ 0.516 & -0.122 & 1.296 & 0.581 \end{bmatrix} . $$ {#eq:pca-iris-covariance}
The sepal length, the petal length and the petal width have positive covariances with one another. The sepal width has small negative covariances with these three.

The function `Covariance` computes $S$ from $X_c$ entry by entry, as in @eq:pca-covariance-entry:

```go file=examples/A1/pca/pca.go region=covariance
n, d := len(xc), len(xc[0])
s := make(Matrix, d)
for j := range s {
    s[j] = make([]float64, d)
    for k := range s[j] {
        for i := 0; i < n; i++ {
            s[j][k] += xc[i][j] * xc[i][k]
        }
        s[j][k] /= float64(n - 1)
    }
}
return s
```

It costs about $Nd^2$ multiplications. Half of them are not needed, since $s_{kj} = s_{jk}$; a faster program computes only the entries with $j \le k$.

## Correlation

The size of a covariance depends on the units, as a variance does. Divide by the two standard deviations to remove the units. The result is the [correlation]{.idx}
$$ r_{jk} = \frac{s_{jk}}{s_js_k} = \frac{\mathbf{c}_j \cdot \mathbf{c}_k}{\lVert \mathbf{c}_j \rVert\,\lVert \mathbf{c}_k \rVert} , $$
where $\mathbf{c}_j$ and $\mathbf{c}_k$ are the columns of $X_c$. It is the cosine of the angle between the two centred columns in $\mathbb{R}^N$. By the Cauchy-Schwarz inequality (@thm:orth-cauchy-schwarz) it lies between $-1$ and $1$. It equals $\pm1$ only when one centred column is a multiple of the other, that is, when the points $(x_{ij}, x_{ik})$ lie on one line. The five points have $r_{12} = 4/(\sqrt5\sqrt5) = 0.8$. The correlations of the iris data appear in @sec:iris.

The covariance matrix of the standardized data is the matrix of all the correlations. It has 1 on the diagonal.

## Positive semidefinite

The covariance matrix is symmetric, since $(X_c^{\mathsf T}X_c)^{\mathsf T} = X_c^{\mathsf T}X_c$. It has one more property, and the rest of the chapter depends on it.

::: theorem thm:covariance-psd (The covariance matrix is positive semidefinite)
The sample covariance matrix $S$ of an $N \times d$ data matrix is symmetric and positive semidefinite. It is positive definite if and only if the columns of $X_c$ are linearly independent, and this needs $N \ge d + 1$.
:::

::: proof
For every $\mathbf{w}$ in $\mathbb{R}^d$,
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = \frac{1}{N - 1}(X_c\mathbf{w})^{\mathsf T}(X_c\mathbf{w}) = \frac{\lVert X_c\mathbf{w} \rVert^2}{N - 1} \ge 0 . $$
So $S$ is positive semidefinite. The value is 0 exactly when $X_c\mathbf{w} = \mathbf{0}$. So $\mathbf{w}^{\mathsf T}S\mathbf{w} > 0$ for all $\mathbf{w} \ne \mathbf{0}$ if and only if the null space of $X_c$ is $\{\mathbf{0}\}$, that is, if and only if the columns of $X_c$ are independent. The columns lie in the subspace of $\mathbb{R}^N$ of vectors with sum 0, which has dimension $N - 1$. So $d$ independent columns need $d \le N - 1$.
:::

::: lean thm:covariance-psd
:::

The theorem is @exr:sym-ata of Chapter 12 for the matrix $X_c/\sqrt{N - 1}$. The proof gives more: the number $\lVert X_c\mathbf{w} \rVert^2/(N - 1)$ has a meaning of its own, which @sec:principal-components uses.

A positive definite $S$ has a picture. By @cor:principal-axes, the set of the $\mathbf{x}$ with $\mathbf{x}^{\mathsf T}S^{-1}\mathbf{x} = 1$ is an ellipse (in more dimensions, an ellipsoid). Its axes point along the eigenvectors of $S$, and their half-lengths are the square roots of the eigenvalues of $S$. We call it the [covariance ellipse]{.idx}. @fig:covariance-ellipse draws it for the five points. @sec:principal-components shows why its axes describe the spread of the cloud.

::: figure fig:covariance-ellipse {fig=a1-covariance-ellipse width=0.6}
The centred five points and the ellipse $\mathbf{x}^{\mathsf T}S^{-1}\mathbf{x} = 1$ for $S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. Its long axis lies along $(1, 1)$ and has the half-length $\sqrt9 = 3$; its short axis lies along $(-1, 1)$ and has the half-length $\sqrt1 = 1$.
:::

The sum of the variances of all the features is the **total variance**. It is the trace of $S$:
$$ \operatorname{tr} S = s_1^2 + \dots + s_d^2 = \frac{1}{N - 1}\sum_{i,j} (x_{ij} - m_j)^2 = \frac{\lVert X_c \rVert_F^2}{N - 1} . $$ {#eq:pca-total-variance}
It is the mean squared distance of the points from their mean, with $N - 1$ in place of $N$. The five points have $\operatorname{tr} S = 10$, and the iris data $\operatorname{tr} S = 4.573$.

::: pitfall pit:pca-n-or-n-minus-one
Programs do not agree on the factor. The function `numpy.cov` divides by $N - 1$ by default, but `numpy.var` divides by $N$, and many texts on machine learning use $N$ for the covariance matrix. The directions of PCA do not change. The variances change by the factor $N/(N - 1)$, which matters for small $N$. Check the factor before you compare numbers from two programs.
:::

::: check chk:pca-covariance
1. Find the covariance matrix of the three points $(2, 0)$, $(4, 1)$, $(6, 5)$ of @chk:pca-data-matrix, and their correlation.
2. A data set has $N = 3$ samples and $d = 3$ features. Can its covariance matrix be positive definite?
3. Two features have the variances 4 and 9. What are the largest and the smallest possible values of their covariance?
:::
