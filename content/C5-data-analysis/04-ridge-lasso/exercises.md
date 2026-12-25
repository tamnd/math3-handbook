---
title: Exercises
---

::: exercise exr:rgl-one-variable {level=1}
Let $X$ have one column $x \ne 0$. Show that ridge regression gives $\hat\beta_\lambda = x^{\mathsf T} y / (x^{\mathsf T} x + \lambda)$, and that this is the least squares coefficient times $\operatorname{df}(\lambda)$. For which $\lambda$ is it half the least squares coefficient?
:::

::: exercise exr:rgl-soft-numbers {level=1}
Let $X^{\mathsf T} X = n I$ with three columns, and let the least squares coefficients be $z = (3, -0.5, 1.2)$. Give the lasso solution for $\lambda = 1$, the ridge solution for $\lambda = n$, and the hard thresholding solution at 1. Which solution has the smallest 1-norm?
:::

::: exercise exr:rgl-augmented {level=1}
Show that the ridge estimator @eq:rgl-ridge is the least squares estimator for the matrix $X$ with the $p$ rows of $\sqrt{\lambda} I$ added below it, and the vector $y$ with $p$ zeros added. Why does this matrix have independent columns for every $X$ when $\lambda > 0$?
:::

::: exercise exr:rgl-equal-columns {level=1}
Let $X$ have two equal columns $x_1 = x_2 = x$. Show that ridge regression gives them equal coefficients, each $\frac12 x^{\mathsf T} y / (x^{\mathsf T} x + \lambda/2)$. Compare with the lasso, which may split the weight in many ways (@exr:rgl-unique).
:::

::: exercise exr:rgl-lambda-max {level=1}
Let $n = 4$, let $X$ have the columns $(1, 1, -1, -1)$ and $(1, -1, 1, -1)$, and let $y = (3, 1, -1, -3)$. Compute $\lambda_{\max}$, and the lasso solution for $\lambda = \frac12$. Check @eq:rgl-kkt at your solution.
:::

::: exercise exr:rgl-wine-df {level=1 compute=true}
Find the ridge weight $\lambda$ with $\operatorname{df}(\lambda) = 5$ on the training wines, by bisection on @eq:rgl-df. What is its test error? Compare it with the least squares fit on the five measurements that enter the lasso path first.
:::

::: exercise exr:rgl-df-derivative {level=2}
Prove @thm:rgl-effective-df again without the SVD of $X$: use the eigenvalues $\mu_j$ of $X^{\mathsf T} X$ and the identity $\operatorname{tr} H_\lambda = \operatorname{tr}\big( (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T} X \big)$. Then show that $\operatorname{df}'(\lambda) = -\sum_j \mu_j / (\mu_j + \lambda)^2$ and that $\operatorname{df}$ is convex on $[0, \infty)$.
:::

::: exercise exr:rgl-posterior-cov {level=2}
Let $X$ have rank $p$ and the thin SVD $X = UDV^{\mathsf T}$. In part 2 of @prop:rgl-ridge-prior, write the posterior covariance $\sigma^2 (X^{\mathsf T} X + \lambda I)^{-1}$ in terms of $V$ and the $d_j$. Show that for each unit vector $w$ the posterior variance of $w^{\mathsf T} \beta$ is less than $\sigma^2 w^{\mathsf T} (X^{\mathsf T} X)^{-1} w$. What is the limit of the posterior mean as $\tau \to \infty$?
:::

::: exercise exr:rgl-prior-lasso {level=2}
In part 2 of @prop:rgl-ridge-prior, give each $\beta_j$ the independent Laplace prior with the density $\frac{1}{2\tau} e^{-\lvert b \rvert / \tau}$. Show that the posterior mode solves @eq:rgl-lasso with $\lambda = \sigma^2 / (n\tau)$. In the model with one coefficient, $X = \mathbf{1}$ and $n = 1$, explain why the posterior mean is not 0 when $y \ne 0$, while the mode is 0 for small $\lvert y \rvert$.
:::

::: exercise exr:rgl-orthonormal-net {level=2}
Let $X^{\mathsf T} X = nI$ and $z = X^{\mathsf T} y / n$. Show that the elastic net @eq:rgl-elastic-net has the solution
$$ \hat b_j = \frac{S_{\lambda\alpha}(z_j)}{1 + \lambda(1 - \alpha)} . $$
Compare it with @thm:rgl-orthonormal: which coefficients are 0, and how are the others shrunk?
:::

::: exercise exr:rgl-elastic-update {level=2}
Prove that the coordinate update of the elastic net is
$$ b_j = \frac{S_{\lambda\alpha}\big( x_j^{\mathsf T} r_j / n \big)}{\lVert x_j \rVert^2 / n + \lambda(1 - \alpha)} , $$
in the notation of @prop:rgl-coordinate-update. Show that two equal columns get equal coefficients at the minimizer when $\alpha < 1$.
:::

::: exercise exr:rgl-wine-raw {level=2 compute=true}
Fit the lasso path of the wines by LARS with the centred measurements in their own units, without the division by $s_j$. Which four measurements enter first, and what is $\lambda_{\max}$? Compare with @fig:rgl-lasso-path and explain the difference with @pit:ols-ridge-scale.
:::

::: exercise exr:rgl-wine-seed {level=2 compute=true}
Repeat @fig:rgl-test-error with the test set drawn by the same rule with the seed 5. Which weights have the least test error, and which measurements does the chosen lasso keep? Do the first four measurements of the lasso path change?
:::

::: exercise exr:rgl-wine-path {level=2 compute=true}
Write coordinate descent with warm starts for the 100 weights of @sec:rgl-coordinate. Record the order in which the coefficients leave 0 and the test error at each weight, and check the order against the knots of @sec:rgl-path. How many sweeps does each weight need?
:::

::: exercise exr:rgl-lean {level=2 lean=true}
Prove in Lean, with Mathlib, that $X^{\mathsf T} X + t I$ is positive definite for every real matrix $X$ and every $t > 0$. So the ridge estimator @eq:rgl-ridge exists. Use `Matrix.posSemidef_conjTranspose_mul_self` and `Matrix.PosDef.posSemidef_add`.

```lean
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Algebra.Order.Star.Real

open Matrix

example {n p : ℕ} (X : Matrix (Fin n) (Fin p) ℝ) {t : ℝ} (ht : 0 < t) :
    (Xᵀ * X + t • (1 : Matrix (Fin p) (Fin p) ℝ)).PosDef := by
  sorry
```
:::

::: lean exr:rgl-lean
:::

::: exercise exr:rgl-kkt-direct {level=3}
Prove @thm:rgl-lasso-kkt without subdifferentials. For the direction "only if", compare $F(\hat b + t e_j)$ with $F(\hat b)$ for small $t$ of both signs. For the direction "if", show from @eq:rgl-kkt that $F(b) - F(\hat b) \ge \frac{1}{2n} \lVert X(b - \hat b) \rVert^2$ for every $b$.
:::

::: exercise exr:rgl-unique {level=3}
Let $E$ be the set of @prop:rgl-fit-unique, and suppose that the columns of $X_E$ are linearly independent. Show that the lasso has a unique minimizer, and that it is the vector of @eq:rgl-piece with $A = E$ and the signs $s_j = x_j^{\mathsf T} r / (n\lambda)$. Give an example with two columns where $X_E$ has dependent columns and the minimizer is not unique.
:::

::: exercise exr:rgl-path-two {level=3}
Let $X^{\mathsf T} X / n = \begin{bmatrix} 1 & \rho \\ \rho & 1 \end{bmatrix}$ with $0 < \rho < 1$, and $X^{\mathsf T} y / n = (c_1, c_2)$ with $c_1 > c_2 > 0$. Compute the whole lasso path by @eq:rgl-piece: the knot where the second coefficient enters, and the two pieces. Show that the second coefficient enters with a positive sign if $c_2 > \rho c_1$ and with a negative sign if $c_2 < \rho c_1$, although its column has a positive covariance with $y$.
:::

::: exercise exr:rgl-fast-rate {level=3}
Prove @prop:rgl-fast-rate. From @eq:rgl-basic and $\lVert \beta^* \rVert_1 - \lVert \hat\beta_\lambda \rVert_1 \le \sum_{j \in S} \lvert \Delta_j \rvert - \sum_{j \notin S} \lvert \Delta_j \rvert$, show that $\Delta$ lies in the cone of @def:rgl-restricted-eigenvalue. Then use $\sum_{j \in S} \lvert \Delta_j \rvert \le \sqrt{k} \lVert \Delta \rVert$.
:::

::: exercise exr:rgl-tibshirani {level=4 source=tibshirani1996}
R. Tibshirani defined the lasso as least squares under the constraint $\lVert b \rVert_1 \le t$.

1. Show that for each $\lambda > 0$ there is a $t$ with the same solutions, and that for each $t > 0$ below the least 1-norm of a least squares solution there is such a $\lambda$. Use @thm:rgl-lasso-kkt and the [[karush-kuhn-tucker-conditions|KKT conditions]].
2. Show that $\lVert b \rVert_1 \le t$ holds if and only if $s^{\mathsf T} b \le t$ for all $2^p$ sign vectors $s$, so that the problem is a quadratic program.
3. For orthonormal columns, find $\lambda$ as a function of $t$.
:::

::: exercise exr:rgl-lars {level=4 source=efron2004}
Least angle regression without the lasso modification never removes a variable.

1. Show that along the direction $d_A$ of @alg:rgl-lars all active covariances fall at the same rate, so that they stay equal in absolute value.
2. Derive the step of line 4: with $C = \lambda$, the next variable enters at $\gamma = \min^+ \{ (C - c_k)/(1 - a_k), (C + c_k)/(1 + a_k) \}$ over $k \notin A$, where $\min^+$ takes the least positive value.
3. Show that without line 9 a coefficient can change sign on a piece, and that the result then violates @eq:rgl-kkt. Conclude that the two paths agree until the first such sign change.
:::

## Talk about it

- On the wines the lasso and ridge regression predict no better than least squares, within the noise of 400 test wines. Is a simpler model with six measurements worth reporting when it predicts as well, and why?
- The lasso chose six measurements with one split and ten with another. What does this say about reading the chosen measurements as the causes of quality?
- The theorems of @sec:rgl-recovery assume a true sparse $\beta^*$. Is that a reasonable belief about the chemistry of wine?
