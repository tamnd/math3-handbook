---
title: Classification
---

@fig:clf-opening shows 569 breast tumours on two measurements of their cell nuclei. Each tumour is malignant or benign, and the two kinds overlap. A classifier is a rule that names the class of a new tumour from its measurements. This chapter builds such rules and asks how often they are wrong.

::: figure fig:clf-opening {fig=c5-clf-opening width=0.95}
The 569 tumours of the WDBC data on the mean radius of the nuclei (across) and the mean concave points of their outlines (up). Filled dots are the 212 malignant tumours and hollow dots the 357 benign ones. The dashed line is the rule of @sec:clf-opening: a tumour above 0.04846 is called malignant. It makes 13 errors on the 169 test tumours.
:::

The best possible rule, the Bayes classifier, needs the law of the data, which we do not know. Each method of the chapter estimates it in its own way. Gaussian classes give linear and quadratic boundaries. The logistic model fits the probability of each class directly, by Newton's method. The nearest-neighbour rule asks the training points close to the new one. At the end we compare the four rules on the same test tumours by their errors and by their ROC curves.

The programs are in `examples/C5/classify/`.

## Goals

After this chapter you can:

- prove that the Bayes classifier has the least error rate, and move its threshold for unequal costs;
- fit linear and quadratic discriminant analysis, and find Fisher's discriminant directions as a generalized eigenproblem;
- fit a logistic regression model by iteratively reweighted least squares, and decide when the estimate exists;
- fit the multinomial logistic model by Newton's method with the Hessian of the softmax function;
- classify by the k nearest neighbours, and see the effect of k and of scaling;
- draw a ROC curve, and read its area as the probability that a malignant tumour scores above a benign one.

## Prerequisites

From P1 you need [[conditional-probability|conditional probability]] and Bayes's rule (@def:conditional-probability, @thm:bayes). From P2 you need the [[multivariate-normal-distribution|multivariate normal distribution]] with its density (@def:sdist-mvn, @prop:sdist-mvn-density), the [[maximum-likelihood-estimator|maximum likelihood estimator]] (@def:mle-mle) and [[fisher-scoring|Fisher scoring]] (@alg:mle-newton, @prop:mle-fisher-scoring). From C4 you need [[newton-method-minimization|Newton's method]] with its quadratic convergence (@def:qnwt-newton-step, @thm:qnwt-local-quadratic), the [[logistic-loss|logistic loss]] (@def:sgd-logistic-loss) and the [[hessian-matrix|Hessian]] test for convexity (@prop:cvxf-hessian-test). From A1 you need [[positive-definite|positive definite]] matrices (@def:positive-definite), the [[cholesky-factorization|Cholesky factorization]] (@thm:cholesky) and the theorem of Rayleigh (@thm:rayleigh). From S21 you need [[test-sensitivity|sensitivity]] and [[test-specificity|specificity]], and from S24 the [[logistic-function|logistic function]] (@def:twf-logistic). From this volume you need [[standardized-data|standardized data]] and the [[mahalanobis-distance|Mahalanobis distance]] of Chapter 1 (@def:dmx-standardized, @def:dmx-mahalanobis), its section on the [[curse-of-dimensionality|curse of dimensionality]] (@sec:dmx-dimension), and [[iteratively-reweighted-least-squares|iteratively reweighted least squares]] from Chapter 2 (@def:linm-irls).
