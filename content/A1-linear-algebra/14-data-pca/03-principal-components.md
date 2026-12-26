---
title: Principal components
---

A feature is one direction in $\mathbb{R}^d$, a column of the identity. Any unit vector $\mathbf{w}$ gives a new feature, a combination of the old ones: sample $i$ gets the number $(\mathbf{x}_i - \mathbf{m}) \cdot \mathbf{w}$. This number is the signed length of the projection of the centred point onto the line of $\mathbf{w}$. For the iris data, $\mathbf{w} = (0, 0, 1, 1)/\sqrt2$ combines the petal length and the petal width into one number, a kind of petal size.

The $N$ new numbers form the vector $X_c\mathbf{w}$. Its entries add up to 0, since $\mathbf{1}^{\mathsf T}X_c\mathbf{w} = 0$. So their mean is 0, and by @eq:pca-variance their variance is
$$ \frac{\lVert X_c\mathbf{w} \rVert^2}{N - 1} = \mathbf{w}^{\mathsf T}S\mathbf{w} . $$ {#eq:pca-variance-direction}
This is the number from the proof of @thm:covariance-psd. The quadratic form of $S$ gives the variance of the data along every direction. For the five points and $\mathbf{w} = (\cos\theta, \sin\theta)$,
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = 5\cos^2\theta + 8\cos\theta\sin\theta + 5\sin^2\theta = 5 + 4\sin 2\theta . $$
It is largest, 9, at $\theta = 45°$, and smallest, 1, at $\theta = 135°$. @fig:variance-direction draws it.

::: figure fig:variance-direction {fig=a1-variance-direction width=0.85}
(a) The five centred points, and for each direction $\mathbf{w} = (\cos\theta, \sin\theta)$ a point at the distance $\mathbf{w}^{\mathsf T}S\mathbf{w}/3$ from the origin in the directions $\pm\mathbf{w}$. The curve has the shape of a peanut. It reaches farthest along $(1, 1)$, where the variance is 9, and least far along $(-1, 1)$, where it is 1. (b) The variance $5 + 4\sin 2\theta$ against $\theta$ from $0°$ to $180°$.
:::

The direction of largest variance is the direction along which the points differ most. To find it, maximize $\mathbf{w}^{\mathsf T}S\mathbf{w}$ over unit vectors. This is the Rayleigh problem of Chapter 12, and @thm:rayleigh solves it: the maximum is the largest eigenvalue of $S$, at an eigenvector. The other eigenvectors solve the same problem with side conditions.

::: theorem thm:pca-variance (Variance along a direction)
Let $S$ be the covariance matrix of a data matrix, with the eigenvalues $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d \ge 0$ and orthonormal eigenvectors $\mathbf{w}_1, \dots, \mathbf{w}_d$. The variance of the data along a unit vector $\mathbf{w}$ is $\mathbf{w}^{\mathsf T}S\mathbf{w}$, and

1. its largest value over all unit vectors is $\lambda_1$, reached at $\mathbf{w} = \mathbf{w}_1$;
2. for $k = 2, \dots, d$, its largest value over the unit vectors perpendicular to $\mathbf{w}_1, \dots, \mathbf{w}_{k-1}$ is $\lambda_k$, reached at $\mathbf{w} = \mathbf{w}_k$.
:::

::: proof
The first sentence is @eq:pca-variance-direction. By @thm:covariance-psd and the spectral theorem, the eigenvalues are real and at least 0, and $S = W\Lambda W^{\mathsf T}$ with the orthogonal matrix $W = [\mathbf{w}_1 \cdots \mathbf{w}_d]$. Let $\mathbf{y} = W^{\mathsf T}\mathbf{w}$, so $y_j = \mathbf{w}_j \cdot \mathbf{w}$. By @cor:principal-axes,
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = \lambda_1y_1^2 + \dots + \lambda_dy_d^2 , $$
and $y_1^2 + \dots + y_d^2 = \lVert \mathbf{w} \rVert^2 = 1$ because $W^{\mathsf T}$ keeps lengths. If $\mathbf{w}$ is perpendicular to $\mathbf{w}_1, \dots, \mathbf{w}_{k-1}$, then $y_1 = \dots = y_{k-1} = 0$, and
$$ \mathbf{w}^{\mathsf T}S\mathbf{w} = \lambda_ky_k^2 + \dots + \lambda_dy_d^2 \le \lambda_k(y_k^2 + \dots + y_d^2) = \lambda_k . $$
At $\mathbf{w} = \mathbf{w}_k$ the vector $\mathbf{y}$ is $\mathbf{e}_k$, and the value is $\lambda_k$. For $k = 1$ there is no side condition, and this is part 1.
:::

::: lean thm:pca-variance
:::

::: definition def:principal-direction (Principal directions)
Let $S$ be the covariance matrix of a data matrix, with the eigenvalues $\lambda_1 \ge \dots \ge \lambda_d$ and orthonormal eigenvectors $\mathbf{w}_1, \dots, \mathbf{w}_d$. The vector $\mathbf{w}_k$ is the **principal direction** number $k$ of the data, and $\lambda_k$ is the variance along it.
:::

::: lean def:principal-direction
:::

Many books call $\mathbf{w}_k$ the $k$-th principal component. Others give this name to the new feature of the next definition; we avoid the name for this reason. When the eigenvalues are distinct, each $\mathbf{w}_k$ is unique up to its sign. When two eigenvalues are equal, any orthonormal basis of their eigenspace serves, and the directions are not unique.

::: definition def:principal-score (Scores)
Let $\mathbf{w}_1, \dots, \mathbf{w}_d$ be the principal directions of a data matrix $X$ with the mean $\mathbf{m}$. The **score** of sample $i$ on direction $k$ is $z_{ik} = (\mathbf{x}_i - \mathbf{m}) \cdot \mathbf{w}_k$. The vector of the scores on direction $k$ is $\mathbf{z}_k = X_c\mathbf{w}_k$, and the matrix of all the scores is $Z = X_cW$.
:::

::: lean def:principal-score
:::

The scores are the coordinates of the centred points in the orthonormal basis $\mathbf{w}_1, \dots, \mathbf{w}_d$. Since $W$ is orthogonal, $X_c = ZW^{\mathsf T}$, and each centred point is $\mathbf{x}_i - \mathbf{m} = z_{i1}\mathbf{w}_1 + \dots + z_{id}\mathbf{w}_d$. The new axes have one more property: the scores on two different axes have covariance 0. Indeed, the score columns add up to 0, and their covariance matrix is
$$ \frac{1}{N - 1}Z^{\mathsf T}Z = W^{\mathsf T}\Bigl(\frac{1}{N - 1}X_c^{\mathsf T}X_c\Bigr)W = W^{\mathsf T}SW = \Lambda . $$ {#eq:pca-scores-uncorrelated}
In the old axes, features overlap: the petal length and the sepal length of a flower tell partly the same story. In the new axes, no score carries a linear part of another. @exr:pca-uncorrelated shows that, for distinct eigenvalues, only the principal directions have this property.

::: example ex:pca-five-directions
For the five points, $S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$ has the eigenvalues 9 and 1, with $\mathbf{w}_1 = (1, 1)/\sqrt2$ and $\mathbf{w}_2 = (-1, 1)/\sqrt2$. The rows of $X_c$ are $(-3, -3)$, $(-1, -1)$, $(0, 0)$, $(1, 3)$, $(3, 1)$, so
$$ \mathbf{z}_1 = \tfrac{1}{\sqrt2}(-6, -2, 0, 4, 4), \qquad \mathbf{z}_2 = \tfrac{1}{\sqrt2}(0, 0, 0, 2, -2) . $$
Check: $\lVert \mathbf{z}_1 \rVert^2/4 = 72/8 = 9$ and $\lVert \mathbf{z}_2 \rVert^2/4 = 8/8 = 1$, the two eigenvalues, and $\mathbf{z}_1 \cdot \mathbf{z}_2 = 0$.
:::

@fig:projection-scores shows the scores as lengths. The score $z_{i1}$ is the signed distance from the mean to the foot of the perpendicular from point $i$ to the line of $\mathbf{w}_1$. The second score $z_{i2}$ is the length of that perpendicular, with a sign. By Pythagoras, $z_{i1}^2 + z_{i2}^2 = \lVert \mathbf{x}_i - \mathbf{m} \rVert^2$. This splitting returns in @sec:best-subspace.

::: figure fig:projection-scores {fig=a1-projection-scores width=0.7}
The five centred points and the line of $\mathbf{w}_1 = (1, 1)/\sqrt2$. Each point is joined to its projection on the line. The projections sit at the first scores $-3\sqrt2$, $-\sqrt2$, $0$, $2\sqrt2$, $2\sqrt2$, and the lengths of the joining segments are the sizes $0$, $0$, $0$, $\sqrt2$, $\sqrt2$ of the second scores.
:::

## How much each direction explains

Since $W$ is orthogonal, $\operatorname{tr}\Lambda = \operatorname{tr}(W^{\mathsf T}SW) = \operatorname{tr} S$ (@exr:pca-trace). So the eigenvalues add up to the total variance: the new axes share the same total among themselves, in decreasing parts.

::: definition def:explained-variance (Explained variance)
Let $\lambda_1 \ge \dots \ge \lambda_d$ be the eigenvalues of the covariance matrix $S$, with $\operatorname{tr} S > 0$. The **explained variance** of direction $k$ is $\lambda_k$, and its share of the total is $\lambda_k/(\lambda_1 + \dots + \lambda_d)$. The first $k$ directions explain the share $(\lambda_1 + \dots + \lambda_k)/\operatorname{tr} S$.
:::

::: lean def:explained-variance
:::

For the five points the first direction explains $9/10 = 90\%$ of the total variance. If you replace each point by its projection onto the line of $\mathbf{w}_1$, you keep one number for each point in place of two, and you keep 90% of the variance. Data in many dimensions often behave in the same way: a few directions explain most of the variance, and the scores on these directions are a short summary of each sample. A common rule keeps the smallest $k$ whose share reaches a set level, such as 90% or 95%. Another rule draws the shares against $k$ and stops where the curve becomes flat. @sec:iris applies both.

::: pitfall pit:pca-sign
A program may return $-\mathbf{w}_k$ in place of $\mathbf{w}_k$, and then all the scores on direction $k$ change sign. Both answers are correct. If you compare the output of two programs, or of one program on two versions of the data, fix a rule for the signs first. The Go package of this chapter makes the largest entry of each $\mathbf{w}_k$ positive.
:::

::: check chk:pca-principal
1. A covariance matrix is $\begin{bmatrix} 3 & 0 \\ 0 & 7 \end{bmatrix}$. Give the principal directions, the variances along them, and the share of the first.
2. For the five points, find the variance along $\mathbf{w} = (1, 0)$ and along $\mathbf{w} = (3, 4)/5$, and compare them with 9.
3. A covariance matrix of size $3 \times 3$ has the eigenvalues 5, 3 and 2. What share do the first two directions explain?
:::
