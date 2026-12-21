---
title: Summary
---

- The chapter fits the quality of 1599 red wines from eleven standardized measurements, with 1199 wines for training and 400 for the test (@eq:rgl-test-error). Least squares has the test error 0.436, and the two collinear columns, fixed acidity and density, have the widest intervals.
- Ridge regression minimizes $\lVert y - Xb \rVert^2 + \lambda \lVert b \rVert^2$ (@eq:rgl-ridge). In the SVD $X = UDV^{\mathsf T}$ it multiplies the component of $y$ along the principal score $j$ by $d_j^2/(d_j^2 + \lambda)$ (@eq:rgl-ridge-svd), so it shrinks most where the data vary least. @alg:rgl-ridge computes a whole path from one SVD.
- The effective degrees of freedom of a linear fit $Hy$ are $\operatorname{tr} H$ (@def:rgl-effective-df). For ridge regression they are $\sum_j d_j^2/(d_j^2 + \lambda)$, which falls from $p$ to 0 (@thm:rgl-effective-df). Ridge regression is also least squares in a ball, and the posterior mean under a normal prior with $\lambda = \sigma^2/\tau^2$ (@prop:rgl-ridge-prior).
- The lasso minimizes $\frac{1}{2n} \lVert y - Xb \rVert^2 + \lambda \lVert b \rVert_1$ (@eq:rgl-lasso). A vector is a solution exactly when each covariance $x_j^{\mathsf T} r / n$ equals $\lambda \operatorname{sign} b_j$ on the nonzero coefficients and lies in $[-\lambda, \lambda]$ on the others (@thm:rgl-lasso-kkt). For orthonormal columns the lasso soft thresholds, ridge regression scales, and best subset selection hard thresholds the least squares coefficients (@thm:rgl-orthonormal).
- Coordinate descent updates one coefficient at a time by soft thresholding (@prop:rgl-coordinate-update, @alg:rgl-lasso-cd). With warm starts it computes 100 weights in a few thousand cheap sweeps, and it beats the proximal gradient method of C4 on the wines.
- The lasso path starts at $\lambda_{\max} = \lVert X^{\mathsf T} y \rVert_\infty / n$ (@prop:rgl-lambda-max), has a unique fit (@prop:rgl-fit-unique), and is piecewise linear (@thm:rgl-path-linear). Least angle regression with the lasso modification follows it from knot to knot (@alg:rgl-lars). On the wines a coefficient leaves the path and returns.
- On the test wines, ridge regression reaches 0.430 and the lasso 0.432 with six measurements. Both gains over least squares are within one standard error. The least test error along a path is optimistic, and an honest choice of $\lambda$ needs data not used for the test.
- If $\lambda \ge 2 \lVert X^{\mathsf T} \varepsilon \rVert_\infty / n$, the error of the fit is at most $3\lambda \lVert \beta^* \rVert_1$ for any design (@thm:rgl-slow-rate). Under the restricted eigenvalue condition it is of the order $k\lambda^2/\kappa$ (@def:rgl-restricted-eigenvalue, @prop:rgl-fast-rate). Under the irrepresentable condition and with large enough coefficients, the lasso finds the support (@def:rgl-irrepresentable, @thm:rgl-support).
- The elastic net adds a ridge penalty to the lasso (@def:rgl-elastic-net). It keeps groups of correlated columns together and has a unique solution.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda$ | the weight of the penalty | @sec:rgl-ridge |
| $\hat\beta_\lambda$ | the ridge or lasso estimate at the weight $\lambda$ | @sec:rgl-ridge |
| $H_\lambda$ | the hat matrix $X (X^{\mathsf T} X + \lambda I)^{-1} X^{\mathsf T}$ of ridge regression | @sec:rgl-ridge |
| $\operatorname{df}(\lambda)$ | the effective degrees of freedom of a fit | @sec:rgl-ridge |
| $F(b)$ | the objective of the lasso | @sec:rgl-lasso |
| $S_\lambda$ | soft thresholding at $\lambda$ | @sec:rgl-lasso |
| $\lambda_{\max}$ | the least weight with the lasso solution 0 | @sec:rgl-path |
| $\beta^*$, $S$, $k$ | the true coefficients, their support and its size | @sec:rgl-recovery |
| $\kappa$ | the constant of the restricted eigenvalue condition | @sec:rgl-recovery |
| $\gamma$ | the constant of the irrepresentable condition | @sec:rgl-recovery |
| $\alpha$ | the share of the 1-norm in the penalty of the elastic net | @sec:rgl-recovery |
