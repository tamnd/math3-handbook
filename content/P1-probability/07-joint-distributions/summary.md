---
title: Summary
---

- A random vector $(X, Y)$ is a pair of random variables on one probability space. Its joint distribution $\mu_{X,Y}$ gives the probability of each Borel set of the plane, and the joint distribution function $F_{X,Y}(x, y) = \mathbb{P}(X \le x, Y \le y)$ determines it (@def:random-vector, @def:joint-cdf, @thm:jd-joint-cdf-determines). Rectangles get their probabilities from four values of $F_{X,Y}$ (@thm:jd-joint-cdf-properties).
- A discrete pair has a joint pmf $p_{X,Y}$, and a continuous pair can have a joint density $f_{X,Y}$. The marginals come from sums over a row or integrals over a line (@def:jd-joint-pmf, @def:joint-density, @prop:jd-marginal-pmf, @prop:jd-marginal-density). The marginals do not determine the joint law (@pit:jd-marginals-not-enough).
- The expectation of $g(X, Y)$ is a sum or an integral against the joint law (@thm:jd-lotus).
- $X$ and $Y$ are independent when the events $\{X \in A\}$ and $\{Y \in B\}$ are independent. For a pair with a density, this holds exactly when the joint density is the product of the marginal densities (@def:independent-random-variables, @thm:independence-product-density). Functions of independent variables are independent (@prop:jd-functions-independent).
- The law of the sum of independent variables is the convolution of their laws (@prop:jd-convolution-pmf, @thm:convolution-density). Sums of independent Poisson variables are Poisson, and sums of independent normal variables are normal (@thm:jd-poisson-sum, @ex:jd-normal-sum).
- For independent variables, $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ (@thm:expectation-product-independent). The covariance $\operatorname{Cov}(X, Y)$ measures the joint movement; the variance of a sum is the sum of the covariances, and for uncorrelated variables the variances add (@def:covariance, @thm:variance-of-sum). This gives $\operatorname{Var} \operatorname{NegBin}(r, p) = r(1-p)/p^2$ (@ex:jd-negative-binomial-variance).
- The correlation $\rho(X, Y)$ lies in $[-1, 1]$ by the Cauchy-Schwarz inequality, and $|\rho| = 1$ exactly for a linear relation (@def:correlation, @thm:cauchy-schwarz-expectation, @prop:correlation-bounds). Uncorrelated variables can depend on each other (@fig:jd-zero-correlation-dependent).
- A change of variables in the plane multiplies the density by the absolute value of a Jacobian. In polar coordinates a normal dart has an independent uniform angle and the distance with $\mathbb{P}(R > r) = e^{-r^2/2}$ (@sec:jd-change-of-variables). Bertrand's three models of a random chord give $\frac13$, $\frac12$ and $\frac14$, and the simulation agrees with each.
- The bivariate normal law has normal marginals and the correlation $\rho$, and it comes from two independent normal variables by a linear map. For this law, uncorrelated variables are independent (@def:bivariate-normal, @prop:jd-bivariate-normal, @thm:jd-bivariate-normal-independence). Its level curves are ellipses (@fig:jd-bivariate-normal-contours).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $F_{X,Y}(x, y)$ | the joint distribution function of the pair (X, Y) | @sec:jd-random-vectors |
| $\mu_{X,Y}$ | the joint distribution of the pair (X, Y) | @sec:jd-random-vectors |
| $p_{X,Y}(x, y)$ | the joint probability mass function of a discrete pair | @sec:jd-joint-densities |
| $f_{X,Y}(x, y)$ | the joint density of a pair | @sec:jd-joint-densities |
| $p * q$ | the convolution of two pmfs or of two densities | @sec:jd-sums |
| $\operatorname{Cov}(X, Y)$ | the covariance of X and Y | @sec:jd-covariance |
| $\rho(X, Y)$ | the correlation coefficient of X and Y | @sec:jd-covariance |
