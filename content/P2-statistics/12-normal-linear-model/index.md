---
title: "The normal linear model: Gauss-Markov and Cochran"
---

Chapter 10 tested one coefficient at a time with a $t$ statistic. Many questions in science ask about several coefficients together. Is a curve needed, or does a line fit? Do four fertilizers give the same mean yield? Does a model with ten regressors explain more than a model with three? Each question compares a small model with a larger one that contains it. @fig:nlm-opening shows the comparison in $\mathbb{R}^3$. The data vector $\mathbf{y}$ is projected onto the plane of the larger model and onto the line of the smaller model. The two residuals and the difference of the two fits form a right triangle.

::: figure fig:nlm-opening {fig=p2-nlm-opening width=1}
The data $\mathbf{y} = (1, 3, 2)$ in $\mathbb{R}^3$, the plane $L$ spanned by $\mathbf{1}$ and $\mathbf{x} = (1, 2, 3)$, and the line $L_0$ of $\mathbf{1}$. The fit in the plane is $\hat{\mathbf{y}} = (1.5, 2, 2.5)$ and the fit on the line is $\hat{\mathbf{y}}_0 = (2, 2, 2)$. The residuals have the squared lengths $\operatorname{RSS} = 1.5$ and $\operatorname{RSS}_0 = 2$, and the leg $\hat{\mathbf{y}} - \hat{\mathbf{y}}_0$ has the squared length $0.5 = 2 - 1.5$.
:::

The $F$ statistic compares the two squared lengths, each divided by its number of free directions. When the errors are normal and the smaller model is true, the law of this ratio is exact, for every sample size. The proof rests on two theorems. The theorem of Gauss and Markov says that least squares gives the best linear unbiased estimators, with no normality at all. Cochran's theorem splits a sum of squares of normal variables into independent chi-squared pieces, and the $F$ law follows at once.

## Goals

After this chapter you can:

- write the normal linear model, find its maximum likelihood estimators, and explain why the estimator $\frac{\operatorname{RSS}}{n}$ of $\sigma^2$ is biased;
- decide whether a linear function of the coefficients is estimable, and find all linear unbiased estimators of it;
- prove the Gauss-Markov theorem in the scalar form and in the matrix form, and explain why ridge regression does not contradict it;
- fit a model with correlated or unequal errors by generalized or weighted least squares, and prove Aitken's theorem by whitening;
- find the law of a quadratic form in a normal vector, prove Cochran's theorem, and use the noncentral chi-squared law;
- derive the exact $F$ test of a linear hypothesis, compute its power, and show that it is the likelihood ratio test;
- draw a confidence ellipse for two coefficients, and use Scheffé intervals and the Working-Hotelling band;
- say which results need normality, and use sandwich standard errors when the variances are unequal;
- compute $F$ tests, generalized least squares fits and confidence ellipses in Go.

## Prerequisites

From A1 you need projection matrices (@def:orthogonal-projection, @prop:orth-projection-matrix), rank and trace (@def:rank, @def:trace) and quadratic forms (@def:quadratic-form). You also need the spectral theorem (@thm:spectral-real), positive definite and semidefinite matrices (@def:positive-definite, @def:positive-semidefinite), the Cholesky factorization (@thm:cholesky) and the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz). From A2 you need direct sums (@thm:inv-direct-sum-many) and the square root of a positive operator (@thm:spec-square-root). From P1 you need moment generating functions (@thm:mgf-uniqueness). From Chapter 2 you need normal vectors and their projections (@thm:sdist-mvn-affine, @thm:sdist-mvn-independence, @prop:sdist-orthogonal-invariance, @cor:sdist-independent-projections, @thm:sdist-projection-chi-squared) and the $F$ law (@def:sdist-f). From Chapters 4 and 6 you need maximum likelihood (@def:mle-mle) and the likelihood ratio test (@def:hyt-lrt). From Chapter 10 you need the linear model, the least squares estimator and its moments (@def:ols-linear-model, @thm:ols-estimator-formula, @thm:ols-moments, @thm:ols-normal-inference).
