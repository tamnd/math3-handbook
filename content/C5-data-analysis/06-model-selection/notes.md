---
title: Notes
---

## History

Holding back data to judge a prediction is old, but M. Stone made cross-validation a method in 1974, both to choose a predictor and to assess it [@stone1974]. C. Mallows had used his statistic $C_p$ since the 1960s to compare subsets of regressors, and he published his account of it in 1973 [@mallows1973].

H. Akaike derived his criterion from the Kullback-Leibler divergence in 1974, as an estimate of the expected log-likelihood of a fitted model on new data [@akaike1974]. G. Schwarz derived BIC in 1978 as the leading terms of a Bayes solution for large samples, with a penalty that grows with $\log n$ [@schwarz1978].

P. Craven and G. Wahba introduced generalized cross-validation in 1979 to choose the weight of a smoothing spline, and proved that it is close to the best weight for large samples [@craven1979]. In the same year G. Golub, M. Heath and G. Wahba used it for ridge regression and showed that it is the leave-one-out error after a rotation of the data [@golub1979].

B. Efron introduced the bootstrap in 1979 [@efron1979]. In 1983 he applied it to the error rate of a prediction rule, studied the optimism of the apparent error, and proposed the .632 estimator [@efron1983]. In 2004 he wrote the optimism as a sum of covariances and compared these covariance penalties with cross-validation [@efron2004b].

C. Ambroise and G. McLachlan showed in 2002 that published error rates of classifiers on gene expression data were too small, because the genes had been selected on all tissues before cross-validation [@ambroise2002].

## Where it goes

Chapter 8 on mixture models chooses the number of components by BIC. A mixture with too many components lies on the boundary of the larger model, where the regularity conditions of @thm:msel-bic-consistent fail, so the theorem does not cover that use. Chapter 11 on kernel methods chooses the width of a kernel and the weight of the penalty with held-out data, and kernel ridge regression is a linear smoother, so @thm:msel-smoother-loocv and GCV apply to it. Chapter 12 holds back observed entries of a matrix to choose the weight of the nuclear norm.

The classification of Chapter 5 uses the error rate. The ideas of this chapter carry over: the training error rate is optimistic, cross-validation estimates the test error rate, and the selection must stay inside the folds.

## Other books

T. Hastie, R. Tibshirani and J. Friedman [@hastie2009] treat the bias-variance decomposition, the optimism, Cp, AIC, BIC, cross-validation and the bootstrap estimates in their chapter on model assessment and selection, with an example of selection on noise like that of @sec:msel-pitfalls.
