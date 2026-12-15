---
title: Solutions
---

## Check yourself

::: answer chk:pca-data-matrix
1. The mean is $(4, 2)$, and the rows of $X_c$ are $(-2, -2)$, $(0, -1)$, $(2, 3)$. The columns add up to $-2 + 0 + 2 = 0$ and $-2 - 1 + 3 = 0$.
2. $s_1^2 = (4 + 0 + 4)/2 = 4$ and $s_2^2 = (4 + 1 + 9)/2 = 7$.
3. A length in mm is 10 times the length in cm, so the variance is $100 \cdot 4 = 400\ \text{mm}^2$.
:::

::: answer chk:pca-covariance
1. $X_c^{\mathsf T}X_c = \begin{bmatrix} 8 & 10 \\ 10 & 14 \end{bmatrix}$, so $S = \begin{bmatrix} 4 & 5 \\ 5 & 7 \end{bmatrix}$. The correlation is $5/(2\sqrt7) \approx 0.945$.
2. No. By @thm:covariance-psd it needs $N \ge d + 1 = 4$.
3. The correlation lies between $-1$ and $1$, so $|s_{12}| \le s_1s_2 = 2 \cdot 3 = 6$. The covariance lies between $-6$ and $6$, and both ends occur for points on a line.
:::

::: answer chk:pca-principal
1. $\mathbf{w}_1 = (0, 1)$ with the variance 7, and $\mathbf{w}_2 = (1, 0)$ with the variance 3. The first explains $7/10 = 70\%$.
2. Along $(1, 0)$ the variance is $s_1^2 = 5$. Along $(3, 4)/5$ it is $(5 \cdot 9 + 8 \cdot 12 + 5 \cdot 16)/25 = 221/25 = 8.84$. Both are less than 9, as @thm:pca-variance says.
3. $(5 + 3)/10 = 80\%$.
:::

::: answer chk:pca-svd
1. $N - 1 = 10$, so the variances are $100/10 = 10$, $25/10 = 2.5$ and $0$. The total variance is $12.5$.
2. At most $\min(N - 1, d) = 2$.
3. Row 4 of $6\,\mathbf{u}_1\mathbf{w}_1^{\mathsf T}$ is $6 \cdot \frac{2}{3\sqrt2} \cdot \frac{1}{\sqrt2}(1, 1) = (2, 2)$, and row 4 of $2\,\mathbf{u}_2\mathbf{w}_2^{\mathsf T}$ is $2 \cdot \frac{1}{\sqrt2} \cdot \frac{1}{\sqrt2}(-1, 1) = (-1, 1)$. The sum is $(1, 3)$.
:::

::: answer chk:pca-best-subspace
1. Here $N - 1 = 20$. The best line has the sum $20(2 + 0.5) = 50$, and the best plane $20 \cdot 0.5 = 10$.
2. The scores on $\mathbf{w}_3$ have the variance 0 and the mean 0, so they are all 0. Each centred point is $z_{i1}\mathbf{w}_1 + z_{i2}\mathbf{w}_2$, a point of the plane, and the projection does not move it.
3. The distance to that line is $|y_i - 5|$, so the sum is $9 + 1 + 0 + 9 + 1 = 20$. This is $(N - 1)\,\mathbf{e}_2^{\mathsf T}S\mathbf{e}_2 = 4 \cdot 5$, five times the least sum 4.
:::

::: answer chk:pca-iris
1. $1.7\% + 0.5\% = 2.2\%$, or $(0.0782 + 0.0238)/4.573 \approx 2.2\%$.
2. The sum of the eigenvalues is the trace. Each standardized feature has the variance 1, so the trace of $R$ is $1 + 1 + 1 + 1 = 4$.
3. The mean of the twelve points is $\mathbf{0}$, since the sums of $\cos 30k°$ and of $\sin 30k°$ over a full turn are 0. The sums $\sum\cos^2 30k°$ and $\sum\sin^2 30k°$ are equal, with the total 12, so each is 6. The sum $\sum\cos 30k°\sin 30k° = \frac12\sum\sin 60k°$ is 0. So $X_c^{\mathsf T}X_c = 6I$ and $S = \frac{6}{11}I$.
:::

## Exercises

::: solution exr:pca-covariance-small
1. $\mathbf{m} = (2, 2)$. The rows of $X_c$ are $(-1, -1)$, $(0, 1)$, $(1, 0)$, so $X_c^{\mathsf T}X_c = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and $S = \begin{bmatrix} 1 & 0.5 \\ 0.5 & 1 \end{bmatrix}$.
2. $\mathbf{w}_1 = (1, 1)/\sqrt2$ with the variance $1.5$, and $\mathbf{w}_2 = (-1, 1)/\sqrt2$ with the variance $0.5$. The first explains $1.5/2 = 75\%$.
3. $\mathbf{z}_1 = X_c\mathbf{w}_1 = (-2, 1, 1)/\sqrt2$ and $\mathbf{z}_2 = (0, 1, -1)/\sqrt2$. Their dot product is $(0 + 1 - 1)/2 = 0$.
:::

::: solution exr:pca-centring
1. $\mathbf{m} = (5, 13)$, and the rows of $X_c$ are $(-3, -3)$, $(-1, 1)$, $(1, -1)$, $(3, 3)$. Both columns add up to 0.
2. The centring matrix has $\frac34$ on the diagonal and $-\frac14$ elsewhere. Row 1 of the product with $X$ is $\frac34(2, 10) - \frac14(4 + 6 + 8, 14 + 12 + 16) = (1.5 - 4.5, 7.5 - 10.5) = (-3, -3)$, and the other rows follow in the same way. Applied to $X_c$, it takes the column means, which are 0, so it changes nothing.
3. Both columns of $X_c$ have the squared length 20, so both variances are $20/3$. The covariance is $(9 - 1 - 1 + 9)/3 = 16/3$, and $S = \frac13\begin{bmatrix} 20 & 16 \\ 16 & 20 \end{bmatrix}$.
:::

::: solution exr:pca-two-by-two
1. $\mathbf{w}_1 = (0, 1)$ with the variance 9 and $\mathbf{w}_2 = (1, 0)$ with the variance 4. The share is $9/13 \approx 69\%$. The larger variance comes first, even though it is the second feature.
2. The characteristic polynomial is $\lambda^2 - 7\lambda + 6$, with the roots 6 and 1. Then $\mathbf{w}_1 = (2, 1)/\sqrt5$ and $\mathbf{w}_2 = (-1, 2)/\sqrt5$, and the share is $6/7 \approx 86\%$.
3. Every unit vector is an eigenvector with the eigenvalue 2. Any orthonormal pair serves, and the share of the first is 50%.
:::

::: solution exr:pca-correlation
1. $r_{12} = 4/\sqrt{5 \cdot 5} = 0.8$, so the matrix is $\begin{bmatrix} 1 & 0.8 \\ 0.8 & 1 \end{bmatrix}$.
2. For the first set, the centred columns are $(-1, 0, 1)$ and $(-2, 0, 2)$, and $r = 4/\sqrt{2 \cdot 8} = 1$. For the second, they are $(-1, 0, 1)$ and $(1, 0, -1)$, and $r = -1$. Both sets lie on a line.
3. The covariance $s_{12}$ and the standard deviation $s_1$ both become 10 times larger, and the factors cancel in $s_{12}/(s_1s_2)$.
:::

::: solution exr:pca-units
1. The new centred data is $X_cD$, so the new covariance matrix is $DX_c^{\mathsf T}X_cD/(N - 1) = DSD$. Its entry $(j, k)$ is $c_jc_ks_{jk}$: the variance of feature $j$ is multiplied by $c_j^2$ and the covariance of $j$ and $k$ by $c_jc_k$.
2. $DSD = \begin{bmatrix} 500 & 40 \\ 40 & 5 \end{bmatrix}$, with the eigenvalues $(505 \pm \sqrt{251425})/2$, about $503.2$ and $1.79$. The first direction is about $(0.997, 0.080)$, at an angle of $4.6°$ to the first axis, and it explains $99.6\%$. The unit has turned the first direction from $45°$ almost onto the first axis.
:::

::: solution exr:pca-read-shares
1. The total is $10$, and the shares are 60%, 30%, 6% and 4%.
2. Two directions give 90%. Three give 96%, so three are needed for 95%.
3. An eigenvalue 0 with the eigenvector $\mathbf{w}_4$ means that all the scores on $\mathbf{w}_4$ are 0: every point satisfies $\mathbf{w}_4 \cdot (\mathbf{x}_i - \mathbf{m}) = 0$. The data lie in a hyperplane of $\mathbb{R}^4$, and one combination of the features is constant.
:::

::: solution exr:pca-plane-cloud
1. $\mathbf{m} = (1, 2, 3)$, and the rows of $X_c$ are $(4, 5, 2)$, $(0, 3, 6)$, $(0, -3, -6)$, $(-4, -5, -2)$. For example, the entry $(1, 2)$ of $X_c^{\mathsf T}X_c$ is $20 + 0 + 0 + 20 = 40$.
2. $X_c(2, -2, 1) = (8 - 10 + 2, 0 - 6 + 6, 0 + 6 - 6, -8 + 10 - 2) = \mathbf{0}$. So $2x - 2y + z$ has the same value at all four points, the value $2 - 4 + 3 = 1$ at the mean. The plane is $2x - 2y + z = 1$.
3. $X_c^{\mathsf T}X_c(1, 2, 2) = (144, 288, 288)$ and $X_c^{\mathsf T}X_c(2, 1, -2) = (72, 36, -72)$, so the eigenvalues are 144 and 36, and the third is 0. With $N - 1 = 3$: $\mathbf{w}_1 = (1, 2, 2)/3$ with the variance 48, $\mathbf{w}_2 = (2, 1, -2)/3$ with the variance 12, and $\mathbf{w}_3 = (2, -2, 1)/3$ with the variance 0. The scores are $\mathbf{z}_1 = (6, 6, -6, -6)$, $\mathbf{z}_2 = (3, -3, 3, -3)$ and $\mathbf{z}_3 = \mathbf{0}$.
4. The test `TestPlaneCloud` of the package does this. The program returns the variances 48, 12 and a third number of the size of the rounding errors, and the same directions up to rounding.
:::

::: solution exr:pca-standardized
1. $r = 6/(10 \cdot 1) = 0.6$, and the covariance matrix of the standardized data is $\begin{bmatrix} 1 & 0.6 \\ 0.6 & 1 \end{bmatrix}$.
2. Raw: the eigenvalues are $(101 \pm \sqrt{9945})/2$, about $100.36$ and $0.64$. The first direction is about $(0.998, 0.060)$, nearly only the first feature, with the share $99.4\%$. Standardized: the eigenvalues are $1.6$ and $0.4$, the first direction is $(1, 1)/\sqrt2$, and its share is 80%.
3. For a mass and a length the units are not comparable, and the raw result only says that grams are small units; report the standardized result. For two lengths in cm the raw result is meaningful: the first feature varies 10 times as much, and PCA says so.
:::

::: solution exr:pca-scores-svd
1. $Z = U\Sigma$, so $\mathbf{z}_k = \sigma_k\mathbf{u}_k$. The $\mathbf{u}_k$ are orthonormal, so the $\mathbf{z}_k$ are orthogonal with $\lVert \mathbf{z}_k \rVert = \sigma_k$. The sum of the entries is $\mathbf{1}^{\mathsf T}X_c\mathbf{w}_k = 0$, since $\mathbf{1}^{\mathsf T}X_c = \mathbf{0}^{\mathsf T}$.
2. $\sigma_k^2 = 2\lambda_k$, so $\sigma_1 = \sqrt3$ and $\sigma_2 = 1$. Then $\mathbf{u}_1 = \mathbf{z}_1/\sqrt3 = (-2, 1, 1)/\sqrt6$ and $\mathbf{u}_2 = \mathbf{z}_2 = (0, 1, -1)/\sqrt2$.
:::

::: solution exr:pca-two-points
1. $\mathbf{m} = (\mathbf{p} + \mathbf{q})/2$, so the rows of $X_c$ are $\mathbf{a}^{\mathsf T}$ and $-\mathbf{a}^{\mathsf T}$ with $\mathbf{a} = (\mathbf{p} - \mathbf{q})/2$. Then $X_c^{\mathsf T}X_c = 2\mathbf{a}\mathbf{a}^{\mathsf T}$, and with $N - 1 = 1$, $S = 2\mathbf{a}\mathbf{a}^{\mathsf T} = \frac12(\mathbf{p} - \mathbf{q})(\mathbf{p} - \mathbf{q})^{\mathsf T}$.
2. $S$ has rank one. Its eigenvector with a positive eigenvalue is $\mathbf{w}_1 = (\mathbf{p} - \mathbf{q})/\lVert \mathbf{p} - \mathbf{q} \rVert$, and $S\mathbf{w}_1 = \frac12\lVert \mathbf{p} - \mathbf{q} \rVert^2\mathbf{w}_1$. The variance is $\frac12\lVert \mathbf{p} - \mathbf{q} \rVert^2$.
3. The line $\mathbf{m} + t\mathbf{w}_1$, which is the line through $\mathbf{p}$ and $\mathbf{q}$. Its sum of squared distances is 0.
:::

::: solution exr:pca-best-line-small
1. $\mathbf{m} = (1.5, 1.5)$, and the rows of $X_c$ are $(-1.5, -1.5)$, $(-0.5, 0.5)$, $(0.5, -0.5)$, $(1.5, 1.5)$. So $X_c^{\mathsf T}X_c = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$, with the eigenvalues 9 and 1 and $\mathbf{w}_1 = (1, 1)/\sqrt2$. The variances are 3 and $\frac13$. The best line is $y = x$, and by @eq:pca-best-sum the sum of the squared distances is $(N - 1)\lambda_2 = 3 \cdot \frac13 = 1$.
2. The slope is $4/5 = 0.8$, so the regression line is $y = 1.5 + 0.8(x - 1.5) = 0.3 + 0.8x$. The gaps are $-0.3$, $0.9$, $-0.9$, $0.3$, with the sum of squares $1.8$.
3. The vertical gaps to $y = x$ are $0, 1, -1, 0$, with the sum of squares 2, more than 1.8. The perpendicular distances to the regression line have the sum of squares $1.8/1.64 \approx 1.10$, more than 1.
:::

::: solution exr:pca-reconstruct
1. The products $z_{i1}\mathbf{w}_1$ are $(-3, -3)$, $(-1, -1)$, $(0, 0)$, $(2, 2)$, $(2, 2)$. With the mean added, the new points are $(1, 2)$, $(3, 4)$, $(4, 5)$, $(6, 7)$, $(6, 7)$.
2. The fourth point moves from $(5, 8)$ to $(6, 7)$ and the fifth from $(7, 6)$ to $(6, 7)$, each by the squared distance 2. The sum is 4, which is $(N - 1)\lambda_2 = 4 \cdot 1$.
3. The first three points do not move. Their second scores are 0: they lie on the best line $y = x + 1$.
:::

::: solution exr:pca-covariance-psd
1. See @thm:covariance-psd: $S^{\mathsf T} = S$, and $\mathbf{w}^{\mathsf T}S\mathbf{w} = \lVert X_c\mathbf{w} \rVert^2/(N - 1) \ge 0$.
2. A positive semidefinite matrix is invertible exactly when it is positive definite, since both mean that 0 is not an eigenvalue. By the theorem this holds when the null space of $X_c$ is $\{\mathbf{0}\}$, that is, when $\operatorname{rank} X_c = d$. The rank is at most $N - 1$, because the columns lie in the subspace of vectors with sum 0. If $N \le d$, then $\operatorname{rank} X_c \le N - 1 < d$, and $S$ is singular.
3. If $S\mathbf{w} = \mathbf{0}$, then $\lVert X_c\mathbf{w} \rVert^2 = (N - 1)\mathbf{w}^{\mathsf T}S\mathbf{w} = 0$, so $X_c\mathbf{w} = \mathbf{0}$. Its entries are $(\mathbf{x}_i - \mathbf{m}) \cdot \mathbf{w}$, so every point lies in the hyperplane. Conversely, if all these entries are 0, then $X_c\mathbf{w} = \mathbf{0}$ and $S\mathbf{w} = X_c^{\mathsf T}X_c\mathbf{w}/(N - 1) = \mathbf{0}$.
:::

::: solution exr:pca-trace
1. The diagonal entry $j$ of $X_c^{\mathsf T}X_c$ is the squared length of column $j$ of $X_c$. The sum over $j$ is the sum of the squares of all the entries, $\lVert X_c \rVert_F^2$. The trace is also the sum of the eigenvalues, by Chapter 8.
2. The mean of the rows $Q^{\mathsf T}\mathbf{x}_i$ is $Q^{\mathsf T}\mathbf{m}$, so the centred data is $X_cQ$. Its covariance matrix is $Q^{\mathsf T}X_c^{\mathsf T}X_cQ/(N - 1) = Q^{\mathsf T}SQ$. Then $\operatorname{tr}(Q^{\mathsf T}SQ) = \operatorname{tr}(SQQ^{\mathsf T}) = \operatorname{tr} S$, by $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.
:::

::: solution exr:pca-regression-slopes
1. The direction $(1, \mu)$ is an eigenvector: $a + b\mu = \lambda$ and $b + c\mu = \lambda\mu$. Multiply the first equation by $\mu$ and subtract the second: $a\mu + b\mu^2 - b - c\mu = 0$. The first direction has $\lambda = \lambda_1 > a$, since $\lambda_1 \ge \mathbf{e}_1^{\mathsf T}S\mathbf{e}_1 = a$ with equality only for $b = 0$. So $\mu = (\lambda_1 - a)/b > 0$, the positive root.
2. Let $f(\mu) = b\mu^2 + (a - c)\mu - b$. Then $f(b/a) = b(b^2 - ac)/a^2 \le 0$ and $f(c/b) = (ac - b^2)/b \ge 0$, since $b^2 \le ac$ by the Cauchy-Schwarz inequality. The graph of $f$ is a parabola that opens upward with $f(0) = -b < 0$, so its positive root lies between $b/a$ and $c/b$.
3. All three are equal exactly when $b^2 = ac$, that is, when the correlation is 1 and the points lie on one line.
:::

::: solution exr:pca-uncorrelated
1. The covariance matrix of the new features is $Q^{\mathsf T}SQ$. If they are uncorrelated, it is a diagonal matrix $D$. Then $SQ = QD$, and column $j$ says $S\mathbf{q}_j = d_j\mathbf{q}_j$.
2. If the eigenvalues are distinct, each eigenspace is a line, so each unit eigenvector is $\pm\mathbf{w}_k$ for some $k$. The $\mathbf{q}_j$ are $d$ different unit eigenvectors, so they are the $\pm\mathbf{w}_k$ in some order.
3. The twelve points on the circle of @fig:pca-fails have $S = \frac{6}{11}I$. Every orthonormal pair of axes gives uncorrelated features, for example the axes at $30°$ and $120°$, while a program may return $\mathbf{e}_1$ and $\mathbf{e}_2$.
:::

::: solution exr:pca-eigenfaces
1. $X_c^{\mathsf T}X_c\mathbf{w} = X_c^{\mathsf T}(X_cX_c^{\mathsf T}\mathbf{u})/\sqrt{\mu} = \mu X_c^{\mathsf T}\mathbf{u}/\sqrt{\mu} = \mu\mathbf{w}$, and $\lVert \mathbf{w} \rVert^2 = \mathbf{u}^{\mathsf T}X_cX_c^{\mathsf T}\mathbf{u}/\mu = 1$. The $N \times N$ matrix has $N^2$ entries in place of $d^2$, and $N$ eigenvectors in place of $d$. This is the relation $\mathbf{w}_k = X_c^{\mathsf T}\mathbf{u}_k/\sigma_k$ of the SVD.
2. The centred pictures are close to combinations of the centred $F$ and $G$, so two variances stand out and the others are at the level of the noise. The first two directions, drawn as pictures, are combinations of the disc and the bar, and their span is close to the span of the two.
3. A face is centred and replaced by its scores on the first $k$ directions, a short vector. A new picture is recognized as the person whose stored scores are nearest; if the picture is far from the span of the directions, it is not a face [@turk1991].
:::

::: solution exr:pca-history
1. The ellipsoid is the covariance ellipsoid $\mathbf{x}^{\mathsf T}S^{-1}\mathbf{x} = 1$ of @sec:covariance, or a multiple of it, centred at the mean; its axes are along $\mathbf{w}_1$, $\mathbf{w}_2$, $\mathbf{w}_3$. By @thm:best-subspace with $k = 2$, the best plane through the mean is spanned by $\mathbf{w}_1$ and $\mathbf{w}_2$, so it is perpendicular to the shortest axis $\mathbf{w}_3$.
2. By @eq:pca-distance, for a unit vector $\mathbf{w}$ the sum of the squared distances to the line of $\mathbf{w}$ is $\lVert X_c \rVert_F^2 - \lVert X_c\mathbf{w} \rVert^2$. The first term does not depend on $\mathbf{w}$, so the smallest distance sum and the largest variance $\lVert X_c\mathbf{w} \rVert^2/(N - 1)$ occur at the same $\mathbf{w}$.
3. Correlations are the covariances of the standardized data. The two answers differ when the features have different units or variances of different sizes, as the raw and the standardized iris results show.
:::

## Hints

::: hint exr:pca-covariance-psd
For part 3, $\mathbf{w}^{\mathsf T}S\mathbf{w} = 0$ forces $X_c\mathbf{w} = \mathbf{0}$, and the entries of $X_c\mathbf{w}$ are the numbers $\mathbf{w} \cdot (\mathbf{x}_i - \mathbf{m})$.
:::

::: hint exr:pca-trace
For part 2, centre first: the mean of the new rows is $Q^{\mathsf T}\mathbf{m}$. Then use $\operatorname{tr}(AB) = \operatorname{tr}(BA)$.
:::

::: hint exr:pca-regression-slopes
Write the eigenvector equation $S(1, \mu) = \lambda(1, \mu)$ as two equations, and remove $\lambda$. For part 2, evaluate the quadratic at $b/a$ and at $c/b$.
:::

::: hint exr:pca-uncorrelated
Uncorrelated features mean that $Q^{\mathsf T}SQ$ is diagonal. Multiply by $Q$ on the left.
:::

::: hint exr:pca-eigenfaces
Multiply $X_cX_c^{\mathsf T}\mathbf{u} = \mu\mathbf{u}$ on the left by $X_c^{\mathsf T}$.
:::

::: hint exr:pca-history
Compare the problem of the nearest line with the problem of the largest variance through @eq:pca-distance, summed over the points.
:::
