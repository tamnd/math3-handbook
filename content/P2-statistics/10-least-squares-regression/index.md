---
title: "Least squares regression"
---

Tall fathers tend to have tall sons, but the sons of the tallest fathers are, on average, shorter than their fathers. Francis Galton found this in 1886 with the heights of 928 adult children and their parents, and he called it regression towards mediocrity [@galton1886]. @fig:ols-opening shows the effect in simulated data. The cloud of points is an ellipse. The dashed line follows the long axis of the ellipse. The solid line, the least squares line, is flatter: it gives the average height of the sons for each height of the fathers.

::: figure fig:ols-opening {fig=p2-ols-opening width=1}
The heights of 150 simulated pairs of fathers and sons, in centimetres, with the correlation 0.5. The dashed SD line has the slope $\frac{s_y}{s_x} = 1.12$. The least squares line has the slope $r\frac{s_y}{s_x} = 0.59$, so a son is on average closer to the mean than his father.
:::

A1 found the least squares line as a problem of linear algebra: project the vector of the responses onto the column space of a matrix (@prop:lsq-projection, @def:regression-line). This chapter adds a model for the errors. When the responses are random, the fitted coefficients are estimators. They have a mean and a covariance matrix, and with normal errors their laws are exact. These laws give standard errors, intervals for the coefficients, and intervals for a new response.

A fit is only as good as its data. The middle sections of the chapter show how one point can move the line, how to find such points with hat values and Cook's distance, and why a high $R^2$ proves nothing. Correlated columns make the coefficients unstable, and ridge regression trades a small bias for a large drop in variance. Cross-validation chooses between models of different sizes, and a formula with the hat values makes it cost one fit. The last section explains why a program should solve least squares problems with a QR factorization and not with the normal equations.

## Goals

After this chapter you can:

- write a linear regression model with a design matrix, including polynomial terms, indicator columns and interactions;
- derive the least squares estimator, and use the hat matrix to compute fitted values and residuals;
- compute the mean and the covariance matrix of the estimator, and show that $s^2$ is unbiased;
- prove that the estimator is normal and independent of $s^2$ when the errors are normal, and give $t$ intervals for a coefficient, for the mean response and for a new response;
- find unusual points with residual plots, hat values, standardized residuals and Cook's distance;
- measure collinearity with variance inflation factors, and explain the bias and the variance of ridge regression;
- choose a model by leave-one-out cross-validation, computed from one fit;
- compute a regression in Go with Householder QR, and explain the loss of digits in the normal equations.

## Prerequisites

From A1 you need least squares and the normal equations (@thm:normal-equations, @thm:ata-invertible, @thm:least-squares-unique, @prop:lsq-projection). You also need projection matrices (@def:orthogonal-projection, @prop:orth-projection-matrix), the regression line (@def:regression-line, @prop:regression-line), QR factorization with Householder reflections (@thm:least-squares-qr, @alg:householder-qr), the singular value decomposition (@thm:svd) and the condition number (@def:condition-number). From Chapter 2 you need normal vectors and their projections (@thm:sdist-mvn-affine, @thm:sdist-projection-chi-squared) and the $t$ law (@def:sdist-t). From Chapter 3 you need bias and mean squared error (@def:pest-bias, @def:pest-mse, @thm:pest-bias-variance). From P1 you need the idea of a [[confidence-interval|confidence interval]] and of a [[standard-error|standard error]].
