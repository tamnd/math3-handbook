---
title: The best subspace
---

In 1901 Karl Pearson asked a question of geometry: which line lies nearest to a given cloud of points [@pearson1901]? He measured the nearness by the sum of the squared perpendicular distances from the points to the line. The same question makes sense for a plane, or for a subspace of any dimension $k$. Its answer is the span of the first $k$ principal directions, and the proof is the Eckart-Young theorem of Chapter 13.

Take the centred points $\mathbf{y}_i = \mathbf{x}_i - \mathbf{m}$, the rows of $X_c$, and a subspace $V$ of $\mathbb{R}^d$ of dimension $k$. Let the columns of the $d \times k$ matrix $Q$ be an orthonormal basis of $V$. By @prop:orth-projection-formula the projection of $\mathbf{y}$ onto $V$ is $QQ^{\mathsf T}\mathbf{y}$, and by @thm:best-approximation it is the nearest point of $V$ to $\mathbf{y}$. By Pythagoras,
$$ \operatorname{dist}(\mathbf{y}, V)^2 = \lVert \mathbf{y} - QQ^{\mathsf T}\mathbf{y} \rVert^2 = \lVert \mathbf{y} \rVert^2 - \lVert Q^{\mathsf T}\mathbf{y} \rVert^2 . $$ {#eq:pca-distance}
Row $i$ of the matrix $X_cQQ^{\mathsf T}$ is $(QQ^{\mathsf T}\mathbf{y}_i)^{\mathsf T}$. So the sum of the squared distances of all the points is a Frobenius norm:
$$ \sum_{i=1}^{N} \operatorname{dist}(\mathbf{y}_i, V)^2 = \lVert X_c - X_cQQ^{\mathsf T} \rVert_F^2 . $$ {#eq:pca-distance-sum}

::: theorem thm:best-subspace (The best subspace)
Let $X_c$ be the centred data of an $N \times d$ data matrix, with the principal directions $\mathbf{w}_1, \dots, \mathbf{w}_d$ and the variances $\lambda_1 \ge \dots \ge \lambda_d$. Let $1 \le k \le d$. Among all subspaces $V$ of $\mathbb{R}^d$ of dimension $k$, the sum of the squared distances from the rows of $X_c$ to $V$ is smallest for $V_k = \operatorname{span}(\mathbf{w}_1, \dots, \mathbf{w}_k)$. The smallest sum is
$$ (N - 1)(\lambda_{k+1} + \dots + \lambda_d) = \sigma_{k+1}^2 + \sigma_{k+2}^2 + \dots . $$ {#eq:pca-best-sum}
:::

::: proof
Let $X_c = U\Sigma W^{\mathsf T}$ as in @thm:pca-svd, with the rank $r$. For any $V$ of dimension $k$, the matrix $B = X_cQQ^{\mathsf T}$ has rank at most $k$, since $QQ^{\mathsf T}$ has rank $k$. If $k < r$, the Frobenius part of @thm:eckart-young gives
$$ \lVert X_c - B \rVert_F^2 \ge \sigma_{k+1}^2 + \dots + \sigma_r^2 . $$
For $V = V_k$ take $Q = W_k = [\mathbf{w}_1 \cdots \mathbf{w}_k]$. Then $X_cW_k = [\sigma_1\mathbf{u}_1 \cdots \sigma_k\mathbf{u}_k]$ by part 3 of @thm:pca-svd, so $B = \sigma_1\mathbf{u}_1\mathbf{w}_1^{\mathsf T} + \dots + \sigma_k\mathbf{u}_k\mathbf{w}_k^{\mathsf T}$ is the truncated SVD of $X_c$, and the bound is reached. If $k \ge r$, this $B$ is $X_c$ itself, and the sum is 0, the least possible. By @eq:pca-distance-sum the sum of the squared distances is $\lVert X_c - B \rVert_F^2$, and by part 2 of @thm:pca-svd, $\sigma_j^2 = (N - 1)\lambda_j$.
:::

::: lean thm:best-subspace
:::

The proof shows what the projection does to the data. Replace each centred point by its projection onto $V_k$, written by its $k$ scores. The result is the matrix $X_cW_kW_k^{\mathsf T}$, the best approximation of $X_c$ of rank $k$. It keeps the variance $\lambda_1 + \dots + \lambda_k$, and by @eq:pca-distance it loses exactly the rest. Small distances and large kept variance are the same goal, seen from two sides.

The theorem treats subspaces, which pass through the origin, and the centred data. A line or a plane in general position is an affine subspace $\mathbf{c} + V$. The next result shows that the best one passes through the mean, so centring loses nothing.

::: proposition prop:pca-through-mean (The best flat passes through the mean)
Let $V$ be a subspace of $\mathbb{R}^d$ and let $\mathbf{c}$ be a point. The sum of the squared distances from $\mathbf{x}_1, \dots, \mathbf{x}_N$ to the affine subspace $\mathbf{c} + V$ is at least the sum of the squared distances to $\mathbf{m} + V$, with equality only when $\mathbf{m}$ lies in $\mathbf{c} + V$.
:::

::: proof
Let $P$ be the projection onto $V^{\perp}$. The distance from $\mathbf{x}$ to $\mathbf{c} + V$ is $\lVert P(\mathbf{x} - \mathbf{c}) \rVert$. Write $\mathbf{x}_i - \mathbf{c} = (\mathbf{x}_i - \mathbf{m}) + (\mathbf{m} - \mathbf{c})$. Then
$$ \sum_i \lVert P(\mathbf{x}_i - \mathbf{c}) \rVert^2 = \sum_i \lVert P(\mathbf{x}_i - \mathbf{m}) \rVert^2 + 2\Bigl(P\sum_i (\mathbf{x}_i - \mathbf{m})\Bigr) \cdot P(\mathbf{m} - \mathbf{c}) + N\lVert P(\mathbf{m} - \mathbf{c}) \rVert^2 . $$
The middle term is 0 because $\sum_i (\mathbf{x}_i - \mathbf{m}) = \mathbf{0}$. The last term is at least 0, and it is 0 only when $\mathbf{m} - \mathbf{c}$ lies in $V$, that is, when $\mathbf{m}$ lies in $\mathbf{c} + V$.
:::

::: lean prop:pca-through-mean
:::

So the best affine subspace of dimension $k$ is $\mathbf{m} + V_k$. For $k = 0$ it is the single point $\mathbf{m}$: the mean is the point nearest to the data in the sum of squares, as @ex:lsq-mean found for numbers.

## The best line and the regression line

For the five points, the best line is $\mathbf{m} + t\mathbf{w}_1$, the line $y = x + 1$ through $(4, 5)$ with slope 1. By @eq:pca-best-sum the sum of its squared distances is $(5 - 1)\lambda_2 = 4$. @ex:pca-five-directions confirms this: the second scores are $0, 0, 0, \sqrt2, -\sqrt2$, and their squares add up to 4.

The regression line of Chapter 11 is a different line. By @eq:lsq-regression-line its slope is $s_{12}/s_1^2 = 4/5 = 0.8$, and it also passes through the mean. It makes the sum of the squared vertical gaps least: that sum is 7.2 for the regression line, against 8 for the best line of PCA. Each vertical gap is $\sqrt{1 + 0.8^2}$ times the perpendicular distance, so the perpendicular distances to the regression line have the sum of squares $7.2/1.64 \approx 4.39$, more than 4. Each line wins in its own measure. @fig:best-line shows both, and also the regression line of $x$ on $y$, with slope $5/4$.

::: figure fig:best-line {fig=a1-best-line width=0.95}
(a) The five points and the best line $y = x + 1$ of PCA, with the perpendicular distances; the sum of their squares is 4. (b) The regression line $y = 0.8x + 1.8$ of $y$ on $x$, with the vertical gaps; the sum of their squares is 7.2. The dashed line is the regression line of $x$ on $y$, with slope $1.25$. All three lines pass through the mean $(4, 5)$, and the line of PCA lies between the two regression lines.
:::

The choice between the two lines is a choice about the errors. Regression assumes that $x$ is known exactly and that the errors are in $y$, as @pit:lsq-vertical warns. If you exchange the roles of $x$ and $y$, you get another line. The line of PCA treats both coordinates in the same way, and it does not change when you exchange them. It is the right choice when both coordinates carry errors of the same size, and when neither coordinate is the cause of the other. It is the wrong choice when the units of the coordinates are not comparable, since a change of units turns the line (@pit:pca-units). @exr:pca-regression-slopes shows that the slope of PCA always lies between the slopes of the two regression lines.

::: check chk:pca-best-subspace
1. A data set of 21 samples in $\mathbb{R}^3$ has the variances 6, 2 and 0.5 along its principal directions. Find the sum of the squared distances from the centred points to the best line and to the best plane.
2. Suppose that the third variance in question 1 is 0 in place of 0.5. Show that the projections onto the best plane are the centred points themselves.
3. For the five points, find the sum of the squared distances to the line through the mean in the direction $(1, 0)$, and compare it with 4.
:::
