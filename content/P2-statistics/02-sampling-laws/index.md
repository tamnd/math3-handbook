---
title: "Sampling distributions: chi-square, t and F"
---

Take five numbers from a normal law and compute two summaries: the mean $\overline{X}$ and the sample variance $S^2$. Do this 1000 times and plot the 1000 points $(\overline{X}, S^2)$. Then do the same with five numbers from an exponential law. @fig:sdist-opening shows the two clouds. In the left panel, a large mean says nothing about the spread. In the right panel, the points with a large mean also tend to have a large variance.

::: figure fig:sdist-opening {fig=p2-sdist-opening width=1}
Each point is one sample of size 5: its mean $\overline{X}$ on the horizontal axis and its sample variance $S^2$ on the vertical axis, for 1000 samples. Left: samples from $\mathcal{N}(1, 1)$. The correlation of the 1000 pairs is 0.00, and the cloud has no tilt. Right: samples from the exponential law with the mean 1, which also has the variance 1. The correlation is 0.70, and the cloud spreads upward to the right.
:::

The left panel is a theorem. For a normal sample, $\overline{X}$ and $S^2$ are independent random variables, and the law of each is known exactly: $\overline{X}$ is normal, and $S^2$ is a multiple of a chi-squared variable. The right panel shows that the theorem needs the normal law. For the exponential law, a sample with a large value has a large mean and a large spread at the same time.

This independence is the base of the small-sample methods of statistics. In 1908 W. S. Gosset, a brewer at Guinness in Dublin, needed the law of $\frac{\overline{X} - \mu}{S}$ for samples of four or ten numbers. If $\overline{X}$ and $S$ are independent, this law does not depend on the unknown $\sigma$: it is Student's $t$ law. The same pattern gives every exact test and interval of the normal model in this book.

@sec:sdist-statistics to @sec:sdist-orthogonal build the tools: statistics and their laws, the multivariate normal law, and rotations of a standard normal vector. @sec:sdist-chi-squared and @sec:sdist-normal-sample prove the chi-squared law of a projection and the independence of $\overline{X}$ and $S^2$. @sec:sdist-t and @sec:sdist-f derive the $t$ and $F$ laws and compute their points in Go, and @sec:sdist-large-samples treats large samples of any law.

## Goals

After this chapter you can:

- compute the mean and the variance of $\overline{X}$ and $S^2$ for any law, and tell a statistic from a parameter;
- work with the multivariate normal law: affine images, the density, independence of uncorrelated blocks, rotations;
- prove that a projected standard normal vector has a chi-squared squared length, and that $\overline{X}$ and $S^2$ of a normal sample are independent;
- derive the $t$ and $F$ laws and compute their points in Go;
- use Slutsky's theorem and the delta method for large samples.

## Prerequisites

From P1 you need the normal, gamma, beta, chi-squared and Cauchy laws (@def:normal-law, @def:gamma-law, @def:beta-law, @def:cl-chi-squared, @def:cauchy-law). You also need the change of variables (@thm:jd-change-of-variables), covariance (@def:covariance, @thm:variance-of-sum) and moment generating functions (@def:mgf, @thm:mgf-sum-independent, @thm:mgf-uniqueness). The limit theorems are @thm:weak-law and @thm:clt, with @def:convergence-in-distribution and @def:convergence-in-probability. From A1 you need orthogonal and projection matrices (@def:orthogonal-matrix, @prop:orth-projection-matrix), the trace (@def:trace), positive semidefinite matrices (@def:positive-semidefinite) and the Cholesky factorization (@thm:cholesky). From N2 you need the change of variables in $\mathbb{R}^n$ (@thm:change-of-variables). Chapter 1 defined i.i.d. samples (@def:desc-iid-sample), the sample mean $\overline{X}$ and the sample variance $S^2$ with the divisor $n - 1$ (@def:desc-sample-variance).
