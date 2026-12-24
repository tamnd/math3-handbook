---
title: The lasso
---

Ridge regression never sets a coefficient to 0, because every shrink factor is positive. To drop measurements, the [[lasso|lasso]] of C4 replaces the squared length of $b$ by its 1-norm. This section states when a vector solves the lasso, and shows why the 1-norm gives zeros.

## The problem

Let $\lambda > 0$. In this chapter the lasso minimizes
$$ F(b) = \frac{1}{2n} \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert_1 . $$ {#eq:rgl-lasso}
This is @eq:prox-lasso with the matrix $X/\sqrt{n}$ and the vector $y/\sqrt{n}$. The factor $1/n$ makes the scale of $\lambda$ independent of the number of rows. So the weight of the lasso and the weight of ridge regression in @eq:rgl-ridge live on different scales.

The function $F$ is convex and continuous, and $F(b) \ge \lambda \lVert b \rVert_1$. So the set where $F(b) \le F(0)$ is closed and bounded, and $F$ has a minimizer. If $X$ has rank $p$, the quadratic part is strictly convex, and the minimizer is unique. The wines have rank 11. From now on $\hat\beta_\lambda$ denotes a minimizer of @eq:rgl-lasso, and $\hat\beta$ without $\lambda$ is still least squares.

## Optimality conditions

::: theorem thm:rgl-lasso-kkt (Optimality conditions of the lasso)
A vector $\hat b$ minimizes @eq:rgl-lasso if and only if, with the residual $r = y - X \hat b$, for each $j$
$$ \frac{1}{n} x_j^{\mathsf T} r = \lambda \operatorname{sign}(\hat b_j) \ \text{ if } \hat b_j \ne 0 , \qquad \Big\lvert \frac{1}{n} x_j^{\mathsf T} r \Big\rvert \le \lambda \ \text{ if } \hat b_j = 0 . $$ {#eq:rgl-kkt}
:::

::: proof
The function $F$ is convex, so by @prop:cvxf-optimality-subgradient the point $\hat b$ minimizes it if and only if $0 \in \partial F(\hat b)$. The quadratic part is differentiable with the gradient $-X^{\mathsf T}(y - Xb)/n$, and its subdifferential is this gradient. By the rules 1 and 2 of @prop:cvxf-subdifferential-rules,
$$ \partial F(\hat b) = -\frac{1}{n} X^{\mathsf T} r + \lambda \, \partial \lVert \cdot \rVert_1 (\hat b) . $$
By @eq:cvxf-l1-subdifferential, $\partial \lVert \cdot \rVert_1(\hat b)$ is the set of vectors $g$ with $g_j = \operatorname{sign}(\hat b_j)$ where $\hat b_j \ne 0$ and $g_j \in [-1, 1]$ where $\hat b_j = 0$. So $0 \in \partial F(\hat b)$ means $X^{\mathsf T} r / n = \lambda g$ for such a $g$. Entry by entry, this is @eq:rgl-kkt.
:::

::: lean thm:rgl-lasso-kkt
:::

The number $x_j^{\mathsf T} r / n$ is the covariance of the column $j$ with the residual. At a solution, every column in the model has the covariance $\pm\lambda$ with the residual, with the sign of its coefficient. No column outside the model has a larger covariance in absolute value. Least squares makes all these covariances 0. The lasso stops each coefficient at the point where the gain in fit no longer pays the price $\lambda$ per unit of 1-norm.

## Corners of the ball

As for ridge regression, the penalty can be replaced by a ball. Let $t = \lVert \hat\beta_\lambda \rVert_1$. Then $\hat\beta_\lambda$ minimizes $\lVert y - Xb \rVert^2$ over the ball $\lVert b \rVert_1 \le t$, by the argument of part 1 of @prop:rgl-ridge-prior. The 1-norm ball has corners on the axes, and @fig:rgl-balls shows what this does.

::: figure fig:rgl-balls {fig=c5-rgl-balls width=0.9}
The level sets of a quadratic $\lVert y - Xb \rVert^2$ in two variables, ellipses around the least squares point $(1.6, 0.4)$, and the smallest one that touches a ball of radius 1. Left: the 2-norm ball, touched at about $(0.92, 0.39)$. Right: the 1-norm ball, touched at the corner $(1, 0)$.
:::

The ellipses grow from the least squares point until they touch the ball. A round ball is touched at a point where in general no coordinate is 0. The 1-norm ball is touched at a corner for a whole range of positions of the ellipses, and at a corner one coordinate is 0. In $p$ dimensions the 1-norm ball has corners and edges and faces on which many coordinates vanish, so many coefficients of the lasso are 0.

## Orthonormal columns

The three estimators are easy to compare when the columns are orthogonal. Then each coefficient is a function of one least squares coefficient.

::: theorem thm:rgl-orthonormal (Orthonormal columns)
Let $X^{\mathsf T} X = n I$, and let $z = X^{\mathsf T} y / n$ be the least squares coefficients. For each $j$:

1. the lasso @eq:rgl-lasso has the unique solution $\hat\beta_{\lambda, j} = S_\lambda(z_j)$, soft thresholding at $\lambda$ (@def:prox-soft-thresholding);
2. ridge regression @eq:rgl-ridge with the weight $\lambda$ gives $n z_j / (n + \lambda)$;
3. the minimizer of $\frac{1}{2n} \lVert y - Xb \rVert^2$ plus $\frac{\lambda^2}{2}$ times the number of nonzero entries of $b$ has the entry $z_j$ if $\lvert z_j \rvert > \lambda$ and 0 if $\lvert z_j \rvert < \lambda$, hard thresholding.
:::

::: proof
Expand the square with $X^{\mathsf T} X = n I$ and $X^{\mathsf T} y = n z$:
$$ \frac{1}{2n} \lVert y - Xb \rVert^2 = \frac{1}{2n} \lVert y \rVert^2 - z^{\mathsf T} b + \frac12 \lVert b \rVert^2 = \frac12 \lVert b - z \rVert^2 + \frac{1}{2n} \lVert y \rVert^2 - \frac12 \lVert z \rVert^2 . $$ {#eq:rgl-orthonormal}
The last two terms do not depend on $b$. So each of the three problems is a sum of problems in one variable.

1. The lasso minimizes $\frac12 (b_j - z_j)^2 + \lambda \lvert b_j \rvert$ for each $j$. Its unique minimizer is $\operatorname{prox}_{\lambda \lvert \cdot \rvert}(z_j) = S_\lambda(z_j)$, by @prop:prox-soft-thresholding.
2. Multiply @eq:rgl-orthonormal by $2n$: ridge regression minimizes $n (b_j - z_j)^2 + \lambda b_j^2$ for each $j$. The derivative $2n(b_j - z_j) + 2\lambda b_j$ vanishes at $b_j = n z_j / (n + \lambda)$.
3. For each $j$ the choice $b_j \ne 0$ costs at least $\frac{\lambda^2}{2}$, with the least cost at $b_j = z_j$. The choice $b_j = 0$ costs $\frac12 z_j^2$. The first is smaller exactly when $\lvert z_j \rvert > \lambda$.
:::

::: lean thm:rgl-orthonormal
:::

@fig:rgl-soft draws the three maps with $\lambda = 1$ for the lasso and hard thresholding and $\lambda = n$ for ridge regression. Soft thresholding is continuous, but it moves every large coefficient towards 0 by $\lambda$, a bias that does not fade. Hard thresholding keeps large coefficients as they are, but it jumps at $\pm\lambda$, so a small change in the data can add or drop a variable. Ridge regression never gives 0. The penalty of part 3 counts the variables, and for general $X$ its minimizer is the best subset of a size that the weight chooses, a search over $2^p$ subsets. The lasso is its convex relative.

::: figure fig:rgl-soft {fig=c5-rgl-soft width=0.6}
The coefficient of three estimators against the least squares coefficient $z$, for orthonormal columns: soft thresholding $S_1(z)$ of the lasso (solid), hard thresholding at 1 (dashed), and ridge regression $z/2$ with $\lambda = n$ (dotted). The light line is $z$ itself.
:::

::: check chk:rgl-lasso
1. Apply soft thresholding at 1 to the least squares coefficients $(3, -0.5, 1)$.
2. At a solution of the lasso with $\lambda = 0.1$, a column has $x_j^{\mathsf T} r / n = 0.07$. What is its coefficient?
3. Why is @eq:rgl-lasso without the factor $1/n$ a problem when we compare fits with different numbers of rows at the same $\lambda$?
:::
