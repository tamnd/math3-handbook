---
title: Model selection and cross-validation
---

Which polynomial in the horsepower predicts the fuel economy of a car best? Chapter 2 fitted polynomials to all 392 cars. Here we fit them to 50 cars and measure each fit on the other 342 (@fig:msel-opening). The error on the 50 cars falls with every degree. The error on the new cars is least at degree 2 and then grows without bound.

::: figure fig:msel-opening {fig=c5-msel-opening width=0.85}
The training error and the test error of the polynomial fits of degree 1 to 12 of the fuel economy on the horsepower, on a scale of powers of ten. The fits use 50 training cars and are measured on the other 342 cars. The training error falls from 25.4 to 17.2. The test error is least at degree 2, 19.1, and reaches 5268 at degree 8 and $6.6 \cdot 10^{8}$ at degree 12.
:::

So the fit that is best on the data at hand is not the best model. This chapter splits the test error into noise, bias and variance, and estimates it from the training data in three ways: by a penalty added to the training error, by cross-validation, and by the bootstrap. It also shows how an honest estimate becomes dishonest when the model is chosen before the estimate.

The programs are in `examples/C5/selection/`.

## Goals

After this chapter you can:

- tell the training error from the test error, and see overfitting in a plot of both against the complexity;
- prove the bias-variance decomposition of the test error at a point, and compute its terms for linear smoothers and for nearest neighbours;
- prove that the optimism of the training error is a sum of covariances, and use Mallows's $C_p$, AIC and BIC;
- compute k-fold cross-validation, the leave-one-out shortcut for penalized least squares, and generalized cross-validation;
- choose a weight by cross-validation with the one standard error rule, and keep every choice inside the folds;
- estimate a prediction error by the bootstrap, and say why the plain bootstrap estimate is too small.

## Prerequisites

From P2 you need the [[mean-squared-error|mean squared error]] and its split into variance and squared bias (@thm:pest-bias-variance). You also need the [[maximum-likelihood-estimator|maximum likelihood estimator]] (@def:mle-mle), its asymptotic law (@thm:mle-asymptotic-normal) and the [[kullback-leibler-divergence|Kullback-Leibler divergence]] (@def:mle-kl). P2 also gives the [[hat-matrix|hat matrix]], leave-one-out [[cross-validation|cross-validation]] and its shortcut (@def:ols-loocv, @thm:ols-loocv-shortcut), [[ridge-regression|ridge regression]] (@def:ols-ridge), and the [[bootstrap-sample|bootstrap sample]] (@def:boot-bootstrap-law). From A1 you need the [[trace|trace]]. From Chapter 2 you need the cars and the polynomial [[basis-expansion|basis expansion]] (@def:linm-basis-expansion, @sec:linm-basis). From Chapter 4 you need the wines, the [[effective-degrees-of-freedom|effective degrees of freedom]] (@def:rgl-effective-df, @thm:rgl-effective-df) and the [[lasso|lasso]] path (@alg:rgl-lasso-cd).
