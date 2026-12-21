---
title: Ridge regression and the lasso
---

Least squares on the red wines of Chapter 1 uses all eleven measurements, and several of its coefficients are not distinguishable from 0 (@fig:rgl-opening). Two estimators accept a small bias for a smaller variance. Ridge regression adds the penalty $\lambda \lVert b \rVert^2$ and shrinks the fit along the principal directions. The lasso adds $\lambda \lVert b \rVert_1$ and sets some coefficients exactly to 0, so it also chooses the measurements.

::: figure fig:rgl-opening {fig=c5-rgl-opening width=0.85}
Least squares on the 1199 standardized training wines of @sec:rgl-opening. Each row is a measurement: the dot is its coefficient, and the bar runs two standard errors to each side. The rows are sorted by the coefficient.
:::

The chapter fits both to the wines and checks every prediction on 400 wines that no fit sees. It computes the lasso by coordinate descent and its whole path by least angle regression. A simulation then shows when the lasso finds the true nonzero coefficients, and the last section proves a bound on its error.

The programs are in `examples/C5/shrink/`.

## Goals

After this chapter you can:

- fit ridge regression through the singular value decomposition, and compute its effective degrees of freedom;
- read ridge regression as a posterior mode and as a least squares problem in a ball;
- state and use the optimality conditions of the lasso, and solve it by coordinate descent with warm starts;
- prove that the lasso path is piecewise linear, and compute it by least angle regression;
- compare ridge regression, the lasso and least squares on held-out data, and say what the comparison does not show;
- prove the slow rate of the lasso, and state when it recovers the true support.

## Prerequisites

From P2 you need the [[multicollinearity|multicollinearity]] of a design, the [[variance-inflation-factor|variance inflation factor]] (@prop:ols-vif), [[ridge-regression|ridge regression]] (@def:ols-ridge, @prop:ols-ridge-svd, @thm:ols-ridge-mse), the [[hat-matrix|hat matrix]], and the [[prior-distribution|prior]] and [[posterior-distribution|posterior]] of a Bayesian model. From A1 you need [[least-squares-solution|least squares]], [[singular-value|singular values]], the [[trace|trace]] and [[positive-definite|positive definite]] matrices. From C3 you need [[tikhonov-regularization|Tikhonov regularization]] as a filter (@thm:svdc-filter). From C4 you need [[subgradient|subgradients]] and the [[subdifferential|subdifferential]] (@def:cvxf-subgradient, @prop:cvxf-optimality-subgradient, @prop:cvxf-subdifferential-rules), [[soft-thresholding|soft thresholding]] (@def:prox-soft-thresholding, @prop:prox-soft-thresholding), the [[lasso|lasso]] and the proximal gradient method (@def:prox-lasso, @alg:prox-ista), and [[coordinate-descent|coordinate descent]] (@alg:gdes-coordinate). From Chapter 1 you need [[standardized-data|standardized data]] (@def:dmx-standardized), and from Chapter 3 the [[principal-direction|principal directions]] (@def:eym-scores).
