---
title: Notes
---

## History

A. Tikhonov proposed the penalty on the squared length in 1963 for ill-posed integral equations [@tikhonov1963]. A. Hoerl and R. Kennard brought it to regression in 1970 under the name ridge regression [@hoerl1970]. Their aim was the instability of least squares with correlated columns, and they showed that some $\lambda > 0$ always has a smaller mean squared error than least squares, the result of @thm:ols-ridge-mse.

R. Tibshirani introduced the lasso in 1996, as least squares under a bound on the 1-norm [@tibshirani1996]. The name stands for least absolute shrinkage and selection operator. He solved it as a quadratic program, which was slow for many columns. In 2004 B. Efron, T. Hastie, I. Johnstone and R. Tibshirani gave least angle regression [@efron2004]. With the modification of @alg:rgl-lars it computes the whole path at the cost of about one least squares fit. They also showed that the path is piecewise linear.

P. Tseng proved in 2001 that cyclic coordinate descent converges for objectives whose nonsmooth part is a sum over the coordinates [@tseng2001]. J. Friedman, T. Hastie and R. Tibshirani built on it in 2010 [@friedman2010]. Their method uses warm starts, an active set and screening rules, and it became the standard way to fit the lasso, the elastic net and their versions for generalized linear models.

H. Zou and T. Hastie proposed the elastic net in 2005 for groups of correlated columns [@zou2005]. H. Zou, T. Hastie and R. Tibshirani showed in 2007 that the number of nonzero coefficients is an unbiased estimate of the degrees of freedom of the lasso [@zou2007]. R. J. Tibshirani proved in 2013 that the fit of the lasso is unique, and he gave the conditions under which the coefficients are unique [@tibshirani2013].

The theory of recovery grew in the same years. P. Zhao and B. Yu stated the irrepresentable condition in 2006 [@zhao2006]. M. Wainwright found the sharp threshold for Gaussian designs in 2009 [@wainwright2009]. In the same year P. Bickel, Y. Ritov and A. Tsybakov introduced the restricted eigenvalue condition and proved the fast rate [@bickel2009]. The related work on compressed sensing by E. Candès, J. Romberg, T. Tao and D. Donoho studied the same problem without noise.

## Where it goes

Chapter 5 on classification fits logistic regression. The same penalties apply there, and coordinate descent fits them with a weighted least squares step inside. Chapter 6 on model selection treats cross-validation, which chooses $\lambda$ without a separate test set. It replaces the test set of @sec:rgl-choose, which may be used only once. Chapter 12 on matrix completion uses the nuclear norm of a matrix, the sum of its singular values, in the place of the 1-norm of a vector. Soft thresholding then acts on the singular values, and the same ideas of a sparse truth and of a restricted condition on the design return.

The proximal gradient methods of C4 solve all these problems in one framework, with soft thresholding as the proximal step.

## Other books

T. Hastie, R. Tibshirani and J. Friedman [@hastie2009] treat ridge regression, the lasso, least angle regression and the elastic net in their chapter on shrinkage, with many data examples. M. Wainwright [@wainwright2019] proves the slow and fast rates, the restricted eigenvalue condition and support recovery in a chapter on sparse linear models, with the full constants.
