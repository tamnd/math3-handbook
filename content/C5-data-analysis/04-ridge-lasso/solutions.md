---
title: Solutions
---

## Check yourself

::: answer chk:rgl-opening
1. After the centring each column of $X$ and the vector $y$ have the mean 0. With a constant column, the normal equations give the intercept $\bar y - \bar x^{\mathsf T} b$, where $\bar x$ is the vector of column means. Both means are 0, so the intercept is 0. The fit needs no constant column, and the prediction adds back $\bar y$.
2. No. The column in milligrams is 1000 times the column in grams, and so is its scale $s_j$. The standardized column is the same, so its coefficient is the same.
3. The fit is a fixed rule for new wines, and it must not use the test data. A test set with its own means and scales would change the rule, and a single new wine has no scale at all.
:::

::: answer chk:rgl-ridge
1. Then $H_\lambda = X (nI + \lambda I)^{-1} X^{\mathsf T} = X X^{\mathsf T} / (n + \lambda)$, and $\operatorname{df}(\lambda) = \operatorname{tr}(X^{\mathsf T} X)/(n + \lambda) = pn/(n + \lambda)$.
2. The last principal direction, with the smallest singular value. Its factor is 0.243.
3. The weight is $\lambda = \sigma^2/\tau^2$, so it doubles. More noise means that the data deserve less trust compared with the prior.
:::

::: answer chk:rgl-lasso
1. The result is $(2, 0, 0)$.
2. It is 0. A nonzero coefficient needs $x_j^{\mathsf T} r / n = \pm 0.1$ by @eq:rgl-kkt.
3. The sum of squares grows with $n$, but the penalty does not. Without the factor $1/n$, the same $\lambda$ gives a weaker penalty for more rows. With the factor, the first term is a mean, and $\lambda$ has the same meaning for each $n$.
:::

::: answer chk:rgl-coordinate
1. Here $a_j = 1$ and $r = y$, so the update is $S_{0.1}(0.3) = 0.2$.
2. The update needs the residual $r_j = r + x_j b_j$ without the column $j$. Then $x_j^{\mathsf T} r_j / n = x_j^{\mathsf T} r / n + a_j b_j$.
3. On a fine grid, the solutions at neighbouring weights are close, so the warm start is close to the new solution and few sweeps are needed. On a coarse grid the start is further away.
:::

::: answer chk:rgl-path
1. Here $x_j^{\mathsf T} y / n$ is the covariance of the measurement $j$ with the quality, with the divisor $n$. The column has the scale 1, so this is the correlation times the scale of $y$. So $\lambda_{\max}$ is the scale of $y$ times the largest absolute correlation.
2. Let $x_1 = x_2$, and let $c$ minimize the lasso with the single column $x_1$. Then $(c, 0)$ and $(0, c)$ give the same fit and the same 1-norm, and both minimize. So does each $(tc, (1-t)c)$ with $0 \le t \le 1$.
3. Seven: alcohol, volatile acidity, sulphates, total sulfur dioxide, chlorides, fixed acidity and pH. Fixed acidity entered at 0.0624 and leaves at 0.0418, so it is in at 0.05.
:::

::: answer chk:rgl-choose
1. The test errors along the path are noisy estimates, and we take the least of many of them. Their minimum tends to lie below the true error of the chosen fit. The test set also chose the weight, so it is no longer independent of the fit.
2. No. The gain is about 0.6 standard errors, and a gain of that size often comes from the noise of the test set.
3. The fit is $\hat y = (\mathbf{1}\mathbf{1}^{\mathsf T}/n) y$, and the trace of $\mathbf{1}\mathbf{1}^{\mathsf T}/n$ is 1. In this chapter $y$ is centred, the mean is not counted, and this fit has 0 degrees of freedom beyond the mean.
:::

::: answer chk:rgl-recovery
1. The bound is 0, so $X\hat\beta_\lambda = 0$. In fact $y = \varepsilon$, and the condition on $\lambda$ gives $\lambda \ge 2\lambda_{\max}$. By @prop:rgl-lambda-max the lasso returns 0.
2. Then $X_S^{\mathsf T} x_j = 0$ for each $j \notin S$, so each vector in the definition is 0. Its 1-norm is $0 = 1 - 1$.
3. $2 \cdot 10 \cdot \ln 190 \approx 105$ rows.
:::

## Exercises

::: solution exr:rgl-one-variable
With one column, @eq:rgl-ridge is $(x^{\mathsf T} x + \lambda) b = x^{\mathsf T} y$. The least squares coefficient is $x^{\mathsf T} y / x^{\mathsf T} x$, so $\hat\beta_\lambda$ is this coefficient times $x^{\mathsf T} x / (x^{\mathsf T} x + \lambda)$. The single singular value is $d = \lVert x \rVert$, and @eq:rgl-df gives $\operatorname{df}(\lambda) = d^2/(d^2 + \lambda)$, the same factor. It is $\frac12$ for $\lambda = x^{\mathsf T} x$.
:::

::: solution exr:rgl-soft-numbers
By @thm:rgl-orthonormal the lasso gives $S_1(z) = (2, 0, 0.2)$. Ridge regression gives $nz/(n + n) = z/2 = (1.5, -0.25, 0.6)$. Hard thresholding at 1 keeps the entries with $\lvert z_j \rvert > 1$ and gives $(3, 0, 1.2)$. The 1-norms are 2.2, 2.35 and 4.2, so the lasso has the smallest. Ridge regression keeps all three entries, and hard thresholding keeps the large entries whole.
:::

::: solution exr:rgl-augmented
Let $\tilde X$ and $\tilde y$ be the stacked matrix and vector. Then $\tilde X^{\mathsf T} \tilde X = X^{\mathsf T} X + \lambda I$ and $\tilde X^{\mathsf T} \tilde y = X^{\mathsf T} y$, so the normal equations of $\tilde X$ are @eq:rgl-ridge. If $\tilde X v = 0$, the last $p$ rows give $\sqrt{\lambda} v = 0$, so $v = 0$. Any least squares solver can thus compute ridge regression.
:::

::: solution exr:rgl-equal-columns
The fit depends on $s = b_1 + b_2$ only. For a fixed $s$, $b_1^2 + b_2^2$ is least at $b_1 = b_2 = s/2$, where it is $s^2/2$. So $s$ minimizes $\lVert y - xs \rVert^2 + \frac{\lambda}{2} s^2$, which gives $s = x^{\mathsf T} y / (x^{\mathsf T} x + \lambda/2)$. Ridge regression splits the weight equally. The lasso has the same fit, but every split of $s$ into two parts of the same sign is a minimizer, so it has no reason to keep both columns.
:::

::: solution exr:rgl-lambda-max
The two columns are orthogonal, and each has the squared length 4, so $X^{\mathsf T} X / n = I$. Also $X^{\mathsf T} y / n = (8, 4)/4 = (2, 1)$, so $\lambda_{\max} = 2$. By @thm:rgl-orthonormal the lasso at $\frac12$ is $(S_{1/2}(2), S_{1/2}(1)) = (1.5, 0.5)$. The residual is $r = y - 1.5 x_1 - 0.5 x_2 = (1, 0, 0, -1)$. Then $x_1^{\mathsf T} r / 4 = \frac12$ and $x_2^{\mathsf T} r / 4 = \frac12$, which are $\lambda$ times the signs of the two positive coefficients, as @eq:rgl-kkt asks.
:::

::: solution exr:rgl-wine-df
The function $\operatorname{df}$ falls from 11 to 0, so bisection on $\log \lambda$ finds a unique weight. It is $\lambda \approx 997$, and its test error is 0.447. The first five measurements on the lasso path are alcohol, volatile acidity, sulphates, total sulfur dioxide and chlorides. Least squares on these five has the test error 0.435. So the five chosen measurements predict better than ridge regression with five degrees of freedom spread over all eleven. At $\lambda = 997$ ridge regression also shrinks the coefficients of the strong measurements hard.
:::

::: solution exr:rgl-df-derivative
Let $X^{\mathsf T} X = W M W^{\mathsf T}$ with $W$ orthogonal and $M = \operatorname{diag}(\mu_1, \dots, \mu_p)$. The trace is invariant under cyclic shifts, so $\operatorname{tr} H_\lambda = \operatorname{tr}\big( (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} X \big)$. The matrix in the trace is $W (M + \lambda I)^{-1} M W^{\mathsf T}$, and its trace is $\sum_j \mu_j / (\mu_j + \lambda)$. This is @eq:rgl-df with $\mu_j = d_j^2$. Each term has the derivative $-\mu_j/(\mu_j + \lambda)^2$, and the second derivative $2\mu_j/(\mu_j + \lambda)^3 \ge 0$. So $\operatorname{df}$ falls and is convex.
:::

::: solution exr:rgl-posterior-cov
Here $V$ is orthogonal, and $X^{\mathsf T} X + \lambda I = V (D^2 + \lambda I) V^{\mathsf T}$. So the posterior covariance is $\sigma^2 \sum_j v_j v_j^{\mathsf T} / (d_j^2 + \lambda)$. For a unit vector $w$, the posterior variance of $w^{\mathsf T} \beta$ is $\sigma^2 \sum_j (v_j^{\mathsf T} w)^2 / (d_j^2 + \lambda)$. Each term is at most $\sigma^2 (v_j^{\mathsf T} w)^2 / d_j^2$, and some $v_j^{\mathsf T} w$ is not 0, so the sum is less than $\sigma^2 w^{\mathsf T} (X^{\mathsf T} X)^{-1} w$. As $\tau \to \infty$, $\lambda = \sigma^2/\tau^2 \to 0$, and the mean $\hat\beta_\lambda = \sum_j d_j (u_j^{\mathsf T} y) v_j / (d_j^2 + \lambda)$ tends to the least squares estimate $\sum_j (u_j^{\mathsf T} y) v_j / d_j$.
:::

::: solution exr:rgl-prior-lasso
The logarithm of the posterior density is, up to a constant,
$$ -\frac{1}{2\sigma^2} \lVert y - Xb \rVert^2 - \frac{1}{\tau} \lVert b \rVert_1 = -\frac{n}{\sigma^2} \Big( \frac{1}{2n} \lVert y - Xb \rVert^2 + \frac{\sigma^2}{n\tau} \lVert b \rVert_1 \Big) . $$
The mode maximizes it, so it minimizes @eq:rgl-lasso with $\lambda = \sigma^2/(n\tau)$. In the model with one coefficient the mode is $S_\lambda(y)$ with $\lambda = \sigma^2/\tau$, and it is 0 for $\lvert y \rvert \le \sigma^2/\tau$. The posterior density $\pi(b)$ is positive everywhere. For $y > 0$ and $b > 0$, $\pi(b)/\pi(-b) = e^{2yb/\sigma^2} > 1$. So the mass on the positive side outweighs the mass on the negative side, and the mean is positive. The case $y < 0$ is the mirror image. The mean averages over the whole posterior and has no reason to be exactly 0.
:::

::: solution exr:rgl-orthonormal-net
With $X^{\mathsf T} X = nI$, the first term is $\frac{1}{2n}\lVert y \rVert^2 - z^{\mathsf T} b + \frac12 \lVert b \rVert^2$. So the elastic net is a constant plus a sum over $j$ of
$$ \frac{1 + \lambda(1 - \alpha)}{2} b_j^2 - z_j b_j + \lambda\alpha \lvert b_j \rvert . $$
Divide by $1 + \lambda(1 - \alpha)$. Each term is then @eq:prox-soft with the threshold $\lambda\alpha / (1 + \lambda(1 - \alpha))$ at the point $z_j / (1 + \lambda(1 - \alpha))$. The result is the formula. A coefficient is 0 exactly when $\lvert z_j \rvert \le \lambda\alpha$, as for the lasso with the weight $\lambda\alpha$. The other coefficients are soft thresholded and then divided by $1 + \lambda(1 - \alpha)$, as in ridge regression.
:::

::: solution exr:rgl-elastic-update
Fix all coefficients but $b_j$. As in the proof of @prop:rgl-coordinate-update, the objective in $b_j$ is, up to a constant,
$$ \frac{1}{2} \Big( \frac{\lVert x_j \rVert^2}{n} + \lambda(1 - \alpha) \Big) b_j^2 - \frac{x_j^{\mathsf T} r_j}{n} b_j + \lambda\alpha \lvert b_j \rvert . $$
The solution of @exr:rgl-orthonormal-net with one coordinate gives the formula. For equal columns $x_j = x_k$, swap $b_j$ and $b_k$ in a minimizer $\hat b$. The fit and both penalties do not change, so the result is also a minimizer. For $\alpha < 1$ the objective is strictly convex, because the term $\lambda(1 - \alpha) \lVert b \rVert^2/2$ is. So the minimizer is unique, and $\hat b_j = \hat b_k$.
:::

::: solution exr:rgl-wine-raw
In raw units $\lambda_{\max} = 4.896$, set by total sulfur dioxide. The first four to enter are total sulfur dioxide, alcohol, free sulfur dioxide and fixed acidity. In @fig:rgl-lasso-path they were alcohol, volatile acidity, sulphates and total sulfur dioxide. A raw column is $s_j$ times the standardized one, so its covariance with $y$ is $s_j$ times as large. The scales of the sulfur dioxides are about 34 and 10 mg per litre, while that of volatile acidity is 0.18 g per litre. So the penalty is cheap for the columns with large scales. This is @pit:ols-ridge-scale for the 1-norm: the choice of units decides which measurements the lasso keeps.
:::

::: solution exr:rgl-wine-seed
With the seed 5 the test set changes, and so do the training means and scales. The lasso has the least test error 0.435 at $\lambda \approx 0.0062$. It keeps ten measurements, all but density. Ridge regression has the least test error 0.430 at $\lambda = 10^{2.45} \approx 282$. Least squares has 0.437, and the mean has 0.617. The first four measurements on the lasso path are alcohol, volatile acidity, sulphates and total sulfur dioxide, as before. The path is stable at its start, but the chosen weight and the number of kept measurements are not.
:::

::: solution exr:rgl-wine-path
The method `Path` of `examples/C5/shrink/cd.go` does this with the tolerance $10^{-12}$. The coefficients leave 0 in the order of the knots of @sec:rgl-path: alcohol, volatile acidity, sulphates, total sulfur dioxide, chlorides, fixed acidity and pH, then free sulfur dioxide, citric acid, residual sugar and density. Fixed acidity returns to 0 near 0.042 and leaves it again near 0.0068. The test errors are the lasso curve of @fig:rgl-test-error, with the least 0.432 at 0.0298. The whole path takes 4938 sweeps. The first weights need 1 or 2 sweeps, and the number grows as more columns enter. The last 19 weights, after density enters, need about 140 each. Density has a large variance inflation factor, and coordinate descent is slow along correlated columns.
:::

::: solution exr:rgl-lean
The Gram matrix is positive semidefinite by `Matrix.posSemidef_conjTranspose_mul_self`, as in @exr:dmx-lean. The matrix $tI$ is positive definite for $t > 0$, by `Matrix.PosDef.one.smul`. The sum of a positive semidefinite and a positive definite matrix is positive definite. The proof passed with the Mathlib of the handbook.

```lean
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real

open Matrix

example {n p : ℕ} (X : Matrix (Fin n) (Fin p) ℝ) {t : ℝ} (ht : 0 < t) :
    (Xᵀ * X + t • (1 : Matrix (Fin p) (Fin p) ℝ)).PosDef := by
  have h : (Xᵀ * X).PosSemidef := by
    simpa using Matrix.posSemidef_conjTranspose_mul_self X
  exact Matrix.PosDef.posSemidef_add h (Matrix.PosDef.one.smul ht)
```
:::

::: solution exr:rgl-kkt-direct
Let $r = y - X\hat b$ and $c_j = x_j^{\mathsf T} r / n$. Then
$$ F(\hat b + t e_j) - F(\hat b) = -t c_j + \frac{t^2}{2n} \lVert x_j \rVert^2 + \lambda \big( \lvert \hat b_j + t \rvert - \lvert \hat b_j \rvert \big) . $$
Let $\hat b$ minimize. If $\hat b_j \ne 0$, for small $t$ the last term is $\lambda t \operatorname{sign} \hat b_j$. Divide by $t > 0$ and by $t < 0$, and let $t \to 0$: this gives $c_j \le \lambda \operatorname{sign} \hat b_j$ and $c_j \ge \lambda \operatorname{sign} \hat b_j$. If $\hat b_j = 0$, the last term is $\lambda \lvert t \rvert$, and the same limits give $c_j \le \lambda$ and $c_j \ge -\lambda$.

For the converse, let $g = c/\lambda$. By @eq:rgl-kkt, $\lvert g_j \rvert \le 1$ for each $j$ and $g^{\mathsf T} \hat b = \lVert \hat b \rVert_1$. So $g^{\mathsf T} b \le \lVert b \rVert_1$ for every $b$. Expand the square:
$$ F(b) - F(\hat b) = \frac{1}{2n} \lVert X(b - \hat b) \rVert^2 - \lambda g^{\mathsf T} (b - \hat b) + \lambda \big( \lVert b \rVert_1 - \lVert \hat b \rVert_1 \big) . $$
The last two terms add to $\lambda( \lVert b \rVert_1 - g^{\mathsf T} b ) \ge 0$. This gives the inequality, and $\hat b$ minimizes.
:::

::: solution exr:rgl-unique
By @prop:rgl-fit-unique all minimizers have the same fit, so the same residual $r$ and the same set $E$. By @eq:rgl-kkt a nonzero coefficient has $\lvert x_j^{\mathsf T} r \rvert / n = \lambda$, so every minimizer is 0 outside $E$. Two minimizers $b$ and $b'$ then satisfy $X_E b_E = X_E b'_E$, and independent columns give $b_E = b'_E$. On $E$, @eq:rgl-kkt reads $X_E^{\mathsf T} (y - X_E b_E) = n\lambda s$ with $s_j = x_j^{\mathsf T} r / (n\lambda)$, and solving gives @eq:rgl-piece with $A = E$. Some entries of $b_E$ may be 0. For the example, let $x_1 = x_2 = x$ with $\lVert x \rVert^2 = n$, and $y = x$. For $0 < \lambda < 1$, $E = \{1, 2\}$, and every $(t, 1 - \lambda - t)$ with $0 \le t \le 1 - \lambda$ minimizes.
:::

::: solution exr:rgl-path-two
The first coefficient enters at $\lambda_1 = c_1$, and on the first piece $b = (c_1 - \lambda, 0)$. The covariance of the second column with the residual is $c_2 - \rho(c_1 - \lambda)$. It reaches $+\lambda$ at $\lambda_2 = (c_2 - \rho c_1)/(1 - \rho)$, which is in $(0, c_1)$ when $c_2 > \rho c_1$. It reaches $-\lambda$ at $\lambda_2 = (\rho c_1 - c_2)/(1 + \rho)$, which is positive when $c_2 < \rho c_1$. For $c_2 = \rho c_1$ the second coefficient stays 0 down to $\lambda = 0$. Below $\lambda_2$, @eq:rgl-piece with the signs $(1, s_2)$ gives
$$ b_1 = \frac{c_1 - \rho c_2 - \lambda(1 - \rho s_2)}{1 - \rho^2} , \qquad b_2 = \frac{c_2 - \rho c_1 - \lambda(s_2 - \rho)}{1 - \rho^2} . $$
At $\lambda_2$ this gives $b_2 = 0$, and $b_2$ has the sign $s_2$ below $\lambda_2$. One checks that $b_1 > 0$ on $[0, \lambda_2]$, so there are no more knots. When $c_2 < \rho c_1$, the first column already explains more than the covariance $c_2$, and the second coefficient corrects it with a negative sign.
:::

::: solution exr:rgl-fast-rate
Write $\Delta = \hat\beta_\lambda - \beta^*$. On $S$, $\lvert \hat\beta_j \rvert \ge \lvert \beta^*_j \rvert - \lvert \Delta_j \rvert$, and off $S$, $\hat\beta_j = \Delta_j$. This gives the inequality of the exercise. By Hölder's inequality and the condition on $\lambda$, @eq:rgl-basic gives
$$ \frac{1}{2n} \lVert X\Delta \rVert^2 \le \frac{\lambda}{2} \lVert \Delta \rVert_1 + \lambda \Big( \sum_{j \in S} \lvert \Delta_j \rvert - \sum_{j \notin S} \lvert \Delta_j \rvert \Big) = \frac{3\lambda}{2} \sum_{j \in S} \lvert \Delta_j \rvert - \frac{\lambda}{2} \sum_{j \notin S} \lvert \Delta_j \rvert . $$
The left side is at least 0, so $\Delta$ lies in the cone. Drop the last term, and use $\sum_{j \in S} \lvert \Delta_j \rvert \le \sqrt{k} \lVert \Delta \rVert$ and the condition:
$$ \kappa \lVert \Delta \rVert^2 \le \frac{1}{n} \lVert X\Delta \rVert^2 \le 3\lambda\sqrt{k} \lVert \Delta \rVert . $$
So $\lVert \Delta \rVert \le 3\sqrt{k}\lambda/\kappa$, and then $\frac1n \lVert X\Delta \rVert^2 \le 3\lambda\sqrt{k} \cdot 3\sqrt{k}\lambda/\kappa = 9k\lambda^2/\kappa$.
:::

::: solution exr:rgl-tibshirani
1. Let $\hat b$ minimize @eq:rgl-lasso, and let $t = \lVert \hat b \rVert_1$. For each $b$ with $\lVert b \rVert_1 \le t$, $F(b) \ge F(\hat b)$ gives $\frac{1}{2n}\lVert y - Xb \rVert^2 \ge \frac{1}{2n}\lVert y - X\hat b \rVert^2 + \lambda(t - \lVert b \rVert_1) \ge \frac{1}{2n}\lVert y - X\hat b \rVert^2$. So $\hat b$ solves the constrained problem. Every solution $b'$ of the constrained problem also minimizes @eq:rgl-lasso: $\lVert y - Xb' \rVert^2 \le \lVert y - X\hat b \rVert^2$ and $\lVert b' \rVert_1 \le t$ give $F(b') \le F(\hat b)$. So the two problems have the same solutions. Conversely, let $0 < t$ be below the least 1-norm of a least squares solution, and let $\hat b$ solve the constrained problem. The constraint is convex and has an interior point, so the KKT conditions give a multiplier $\lambda \ge 0$ for which $\hat b$ minimizes $\frac{1}{2n}\lVert y - Xb \rVert^2 + \lambda \lVert b \rVert_1$. If $\lambda = 0$, $\hat b$ would be a least squares solution with $\lVert \hat b \rVert_1 \le t$, which is impossible. So $\lambda > 0$, and complementary slackness gives $\lVert \hat b \rVert_1 = t$. The first half with this $\lambda$ then shows that the two problems have the same solutions.
2. For each $s$, $s^{\mathsf T} b \le \lVert b \rVert_1$, with equality for $s_j = \operatorname{sign} b_j$. So $\lVert b \rVert_1 = \max_s s^{\mathsf T} b$. The problem minimizes a convex quadratic under $2^p$ linear constraints.
3. By @thm:rgl-orthonormal, $\lVert \hat\beta_\lambda \rVert_1 = \sum_j (\lvert z_j \rvert - \lambda)_+$. This is continuous and piecewise linear in $\lambda$, and it falls strictly until it reaches 0. Given $t$, sort $\lvert z_{(1)} \rvert \ge \dots \ge \lvert z_{(p)} \rvert$, put $z_{(p+1)} = 0$, and take the least $m$ with $\sum_{i \le m} (\lvert z_{(i)} \rvert - \lvert z_{(m+1)} \rvert) \ge t$. Then $\lambda = \big( \sum_{i \le m} \lvert z_{(i)} \rvert - t \big)/m$.
:::

::: solution exr:rgl-lars
1. Let $c = X^{\mathsf T} (y - Xb)/n$. A step $b_A \leftarrow b_A + \gamma d_A$ changes $c_A$ by $-\gamma X_A^{\mathsf T} X_A d_A / n = -\gamma s$. Each active $c_j$ has the sign $s_j$ and the size $C$, so each size becomes $C - \gamma$.
2. An inactive covariance becomes $c_k - \gamma a_k$, and it joins when its size equals $C - \gamma$. The equation $c_k - \gamma a_k = C - \gamma$ gives $\gamma = (C - c_k)/(1 - a_k)$, and $c_k - \gamma a_k = -(C - \gamma)$ gives $\gamma = (C + c_k)/(1 + a_k)$. The variable enters at the first of these that is positive.
3. Without line 9, an active coefficient can pass through 0 on a piece while its covariance keeps the sign $s_j$. Beyond that point $b_j$ has the sign $-s_j$, and $c_j = \lambda s_j$ is not $\lambda \operatorname{sign} b_j$, so @eq:rgl-kkt fails. Before the first such crossing, the LARS path satisfies @eq:rgl-kkt at every $\lambda$, so it is a lasso solution. Where the lasso minimizer is unique, the two paths agree.
:::
