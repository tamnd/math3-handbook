---
title: Linear models in practice
---

How many miles per gallon does a car lose for each extra 1000 pounds of weight? @fig:linm-opening plots the fuel economy of 392 cars against their weight, with the least-squares line. The line says 7.6 miles per gallon. But the points bend, the cars come from three regions, a few cars lie far from the line, and the spread changes with the weight. This chapter fits linear models that take each of these facts into account.

::: figure fig:linm-opening {fig=c5-linm-opening width=0.85}
The fuel economy of the 392 complete cars of Auto MPG against their weight. The least squares line $\hat y = 46.22 - 7.65\, x$, with $x$ the weight in 1000 pounds, falls from about 34.0 miles per gallon at 1600 pounds to about 7.2 at 5100 pounds. The cloud bends: it is steep for light cars and flatter for heavy cars.
:::

P2 Chapter 10 gave the theory of the linear model: the estimator, the hat matrix, the tests. This chapter is about the practice, on one real table. We compute the fit stably by QR and see how centring changes the condition number of the design. Polynomials and splines turn curves into linear models, and indicators and their products bring in the region of a car. Plots of the residuals find the curve and the cars that pull on the fit. Robust regression with the Huber loss resists outliers, and quantile regression fits the low and the high cars of each weight by a linear program. The programs are in `examples/C5/linmodel`.

## Goals

After this chapter you can:

- fit a linear model by Householder QR, explain why the normal equations lose more digits, and prove how centring changes the condition number of a design with one variable;
- fit polynomials and regression splines as linear models, bound the condition number of a Vandermonde design, and compute the B-spline basis;
- encode a categorical predictor by indicators, build interaction terms, and explain why a model with an interaction keeps its main effects;
- read residual plots, hat values and Cook's distances on real data, and choose a transformation of the response;
- prove that one bad point can move the least squares fit without bound, fit a Huber M-estimator by iteratively reweighted least squares, and prove that each step lowers the objective;
- prove that a sample quantile minimizes the check loss, write quantile regression as a linear program, and solve it by the simplex method.

## Prerequisites

From P2 Chapter 10: the [[linear-regression-model|linear regression model]], the [[design-matrix|design matrix]] and [[indicator-regressor|indicator regressors]] (@def:ols-design-matrix), the [[least-squares-estimator|least squares estimator]] (@thm:ols-estimator-formula), the [[hat-matrix|hat matrix]] (@prop:ols-hat-properties), [[hat-value|hat values]] and [[cooks-distance|Cook's distance]] (@def:ols-hat-value, @def:ols-cooks-distance). From P2 Chapter 12: the F test (@thm:nlm-f-test) and [[weighted-least-squares|weighted least squares]] (@def:nlm-gls). From P2 Chapter 1: the [[median]], the [[sample-quantile|sample quantile]] and the [[median-absolute-deviation|median absolute deviation]] (@def:desc-sample-quantile, @def:desc-mad). From A1: the [[normal-equations|normal equations]], least squares by QR and the [[condition-number|condition number]] (@thm:normal-equations, @thm:least-squares-qr, @def:condition-number). From C3 Chapter 4: Householder QR and its backward stability (@thm:qrl-ls-backward-stable). From C1 Chapter 3: the [[vandermonde-matrix|Vandermonde matrix]] and [[cubic-spline|cubic splines]] (@def:itp-vandermonde, @def:itp-spline). From C4: [[convex-function|convex functions]] and [[subgradient|subgradients]] (Chapter 2), and the [[linear-program|linear program]], its dual and the [[simplex-method|simplex method]] (Chapter 5, @def:lpsx-dual, @thm:lpsx-duality, @alg:lpsx-revised). From Chapter 1: the Auto MPG data and the rank of a one-hot encoding (@prop:dmx-one-hot-rank).
