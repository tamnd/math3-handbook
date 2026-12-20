---
title: Linear models in practice
---

How many miles per gallon does a car lose for each extra 1000 pounds of weight? @fig:linm-opening plots the fuel economy of 392 cars against their weight, with the least-squares line. The line says 7.6 miles per gallon. But the points bend, the cars come from three regions, a few cars lie far from the line, and the spread changes with the weight. This chapter fits linear models that take each of these facts into account.

::: figure fig:linm-opening {fig=c5-linm-opening width=0.85}
The fuel economy of the 392 complete cars of Auto MPG against their weight. The least squares line $\hat y = 46.22 - 7.65\, x$, with $x$ the weight in 1000 pounds, falls from about 34.0 miles per gallon at 1600 pounds to about 7.2 at 5100 pounds. The cloud bends: it is steep for light cars and flatter for heavy cars.
:::

P2 Chapter 10 gave the theory of the linear model. This chapter is about the practice, on one real table: stable computation, curves and categories, diagnostics, and fits that resist outliers or follow a quantile. The programs are in `examples/C5/linmodel`.

## Goals

After this chapter you can:

- fit a linear model by Householder QR, and prove how centring changes the condition number;
- fit polynomials and regression splines, bound the condition of a Vandermonde design, and compute B-splines;
- encode a categorical predictor and its interactions, and explain why an interaction model keeps its main effects;
- read residual plots, hat values and Cook's distances, and transform the response;
- prove that one bad point can break least squares, and fit a Huber M-estimator by IRLS with a proof that each step lowers the objective;
- prove that a sample quantile minimizes the check loss, and fit quantile regression by the simplex method.

## Prerequisites

From P2 Chapter 10: the [[linear-regression-model|linear regression model]], the [[design-matrix|design matrix]] and [[indicator-regressor|indicator regressors]] (@def:ols-design-matrix), the [[least-squares-estimator|least squares estimator]] (@thm:ols-estimator-formula), the [[hat-matrix|hat matrix]] (@prop:ols-hat-properties), [[hat-value|hat values]] and [[cooks-distance|Cook's distance]] (@def:ols-hat-value, @def:ols-cooks-distance). From P2 Chapter 12: the F test (@thm:nlm-f-test) and [[weighted-least-squares|weighted least squares]] (@def:nlm-gls). From P2 Chapter 1: the [[median]], the [[sample-quantile|sample quantile]] and the [[median-absolute-deviation|median absolute deviation]] (@def:desc-sample-quantile, @def:desc-mad). From A1: the [[normal-equations|normal equations]], least squares by QR and the [[condition-number|condition number]] (@thm:normal-equations, @thm:least-squares-qr, @def:condition-number). From C3 Chapter 4: Householder QR and its backward stability (@thm:qrl-ls-backward-stable). From C1 Chapter 3: the [[vandermonde-matrix|Vandermonde matrix]] and [[cubic-spline|cubic splines]] (@def:itp-vandermonde, @def:itp-spline). From C4: [[convex-function|convex functions]] and [[subgradient|subgradients]] (Chapter 2), and the [[linear-program|linear program]], its dual and the [[simplex-method|simplex method]] (Chapter 5, @def:lpsx-dual, @thm:lpsx-duality, @alg:lpsx-revised). From Chapter 1: the Auto MPG data and the rank of a one-hot encoding (@prop:dmx-one-hot-rank).
