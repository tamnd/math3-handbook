---
title: "Unbiased estimation and the Cramér-Rao bound"
---

A detector counted $36$ particles in ten seconds, and at least one in each second. How large is the chance that the next second has no particle? The share of silent seconds so far is $0$. A Poisson law with the rate $3.6$ gives $e^{-3.6} = 0.0273$. A third estimate, $0.9^{36} = 0.0225$, has no bias. @fig:unbi-silent-second shows how the three estimates vary if the experiment is repeated.

::: figure fig:unbi-silent-second {fig=p7-unbi-silent-second width=1.0 panels=2}
The laws of three estimates of the chance $e^{-3.6} = 0.0273$ (dashed line) of a silent second, for ten Poisson counts with the rate $3.6$. (a) The share of silent seconds. It is $0$ with the chance $0.758$. (b) The estimates $e^{-S/10}$ (gray, open dots) and $0.9^S$ (black dots) for the sum $S$ of the counts, each with the chances of the values of $S$.
:::

This chapter finds the best estimates without bias. Then it asks how small a variance can be at all. The answer comes from the score, the derivative of the log-density in the parameter. The same tool gives a bound for estimates with a bias, if we average the error over the parameter.

## Goals

After this chapter you can:

- decide with estimators of zero if an unbiased estimator has the least variance;
- find a best unbiased estimator with a complete sufficient statistic, in three ways;
- compute the information matrix of a model, and how much of it a statistic keeps;
- prove the Cramér-Rao bound for several parameters, and compute the cost of an unknown nuisance parameter;
- bound a variance when the density has no derivative in the parameter;
- bound the mean squared error of every estimator with a prior law;
- compute the variance of a U-statistic;
- estimate the variance between batches, and say what to do if the estimate is negative.

## Prerequisites

Chapter 1: @lem:smod-halmos-savage, @thm:smod-factorization, @def:smod-exponential, @thm:smod-cumulants, @def:smod-complete, @thm:smod-full-rank-complete, @thm:smod-order-complete. Chapter 2: @lem:dcsn-jensen, @thm:dcsn-rao-blackwell, @thm:dcsn-minimax. P2: @thm:pest-rao-blackwell, @thm:pest-lehmann-scheffe, @thm:mle-cramer-rao, @thm:mle-information-identity, @thm:sdist-normal-sample, @thm:anova-expected-mean-squares, @thm:boot-jackknife-bias. P1: @thm:cauchy-schwarz-expectation. P3: @thm:cexp-properties, @prop:cexp-best-predictor. N6: @thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated, @thm:ldiff-ftc. N1: @cor:ps-uniqueness. D1: @thm:hockey-stick.

In this chapter $\theta$ is a vector in $\mathbb{R}^k$, and vectors are columns. The matrix $a^{\mathsf T}$ is the transpose of $a$. For symmetric matrices $A \ge B$ means that $A - B$ is positive semidefinite. The matrix of the partial derivatives of a map $\psi$ is $\dot\psi$, with one row for each component of $\psi$. A letter $\pi$ is a prior density, and in $\pi^2$, $\cos$ and $\sqrt{2\pi}$ it is the number $3.14159\ldots$.

The programs are in `examples/P7/bounds/`.
