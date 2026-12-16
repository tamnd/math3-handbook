---
title: "Sampling distributions: chi-square, t and F"
---

Take five numbers from a normal law and compute two summaries: the mean $\overline{X}$ and the sample variance $S^2$. Do this 1000 times and plot the 1000 points $(\overline{X}, S^2)$. Then do the same with five numbers from an exponential law. @fig:sdist-opening shows the two clouds. In the left panel, a large mean says nothing about the spread. In the right panel, the points with a large mean also tend to have a large variance.

::: figure fig:sdist-opening {fig=p2-sdist-opening width=1}
Each point is one sample of size 5: its mean $\overline{X}$ on the horizontal axis and its sample variance $S^2$ on the vertical axis, for 1000 samples. Left: samples from $\mathcal{N}(1, 1)$. The correlation of the 1000 pairs is 0.01, and the cloud has no tilt. Right: samples from the exponential law with the mean 1, which also has the variance 1. The correlation is 0.69, and the cloud spreads upward to the right.
:::

The left panel is a theorem. For a normal sample, $\overline{X}$ and $S^2$ are independent random variables, and the law of each is known exactly: $\overline{X}$ is normal, and $S^2$ is a multiple of a chi-squared variable. The right panel shows that the theorem needs the normal law. For the exponential law, a sample with a large value has a large mean and a large spread at the same time.

This independence is the base of the small-sample methods of statistics. In 1908 W. S. Gosset, a brewer at Guinness in Dublin, needed the law of the ratio $\frac{\overline{X} - \mu}{S}$ for samples of four or ten numbers. If $\overline{X}$ and $S$ are independent, the law of the ratio is a law of a quotient of two independent variables, and it does not depend on the unknown $\sigma$. This law is Student's $t$ law. The same pattern, a normal variable over the root of an independent chi-squared variable, or the ratio of two independent chi-squared variables, gives every exact test and interval of the normal model in this book.

The questions of the chapter are these. What is the law of a statistic, such as $\overline{X}$ or $S^2$, when the sample is random? Why are $\overline{X}$ and $S^2$ independent for normal samples? What are the laws of $t$ and $F$, and how do we compute their tables? What can we say when the sample is large but not normal?

@sec:sdist-statistics defines a statistic and its sampling distribution, and computes the mean and the variance of $\overline{X}$ and $S^2$ for any law. @sec:sdist-mvn builds the multivariate normal law from independent standard normal variables, and @sec:sdist-orthogonal shows that a rotation does not change the law of a standard normal vector. @sec:sdist-chi-squared proves that the squared length of a projected normal vector has a chi-squared law. @sec:sdist-normal-sample puts these facts together and proves the independence of $\overline{X}$ and $S^2$. @sec:sdist-t and @sec:sdist-f derive the $t$ and $F$ laws and compute their points in Go. @sec:sdist-large-samples proves Slutsky's theorem and the delta method, which replace the exact laws when the sample is large.

## Goals

After this chapter you can:

- tell a statistic from a parameter, and compute the mean and the variance of $\overline{X}$ and $S^2$ for any law;
- define the multivariate normal law, find the law of an affine image, and write its density when $\Sigma$ is positive definite;
- prove that uncorrelated components of a normal vector are independent, and that rotations keep the standard normal law;
- prove that the squared length of a projected standard normal vector has a chi-squared law, with the rank as degrees of freedom;
- prove that $\overline{X}$ and $S^2$ of a normal sample are independent, and give their laws;
- define the $t$ and $F$ laws, derive their densities, and compute their points with the incomplete gamma and beta functions in Go;
- use Slutsky's theorem and the delta method to find the approximate law of a statistic of a large sample.

## Prerequisites

From P1 you need the normal, gamma, beta, chi-squared and Cauchy laws (@def:normal-law, @def:gamma-law, @def:beta-law, @def:cl-chi-squared, @def:cauchy-law), the change of variables in the plane (@thm:jd-change-of-variables), covariance and the variance of a sum (@def:covariance, @thm:variance-of-sum), moment generating functions (@def:mgf, @thm:mgf-sum-independent, @thm:mgf-uniqueness), and the limit theorems (@thm:weak-law, @thm:clt, @def:convergence-in-distribution, @def:convergence-in-probability). From A1 you need orthogonal matrices (@def:orthogonal-matrix), projection matrices (@prop:orth-projection-matrix), the trace (@def:trace), positive semidefinite matrices (@def:positive-semidefinite) and the Cholesky factorization (@thm:cholesky). From N2 you need the change of variables in $\mathbb{R}^n$ (@thm:change-of-variables). Chapter 1 defined the sample mean $\overline{X}$ and the sample variance $S^2$ with the divisor $n - 1$.
