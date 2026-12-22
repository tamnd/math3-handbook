---
title: Classic continuous distributions
---

A shop rounds each price to the nearest cent. A bus comes at a random moment. A poll asks how many voters favour a new law. In each case the result is a real number, and no single value has a positive probability. Chapter 3 described such results by densities (@def:density). This chapter studies the six densities in @fig:cl-laws, which describe such situations.

::: figure fig:cl-laws {fig=p1-continuous-laws width=1}
Six classic densities. (a) Uniform on $[-\frac12, \frac12]$. (b) Exponential with the rate 1. (c) Standard normal. (d) $\operatorname{Gamma}(3, 1)$. (e) $\operatorname{Beta}(2, 5)$. (f) Cauchy (colour) against the standard normal law (dashed).
:::

The six laws are related. The uniform law is the source of all the others, because a quantile function turns a uniform number into a number with any given law (@thm:quantile-transform). The exponential law is the limit of the geometric law of Chapter 5, and like it, it has no memory. The gamma law is the limit of the negative binomial law. The normal law is the law of errors, and the chi-squared and Cauchy laws come from normal numbers by squares and by quotients.

The normal law gets the most room. Its distribution function $\Phi$ has no elementary formula, so a program computes it with Simpson's rule. The last section shows how a computer draws samples from each law.

## Goals

After this chapter you can:

- recognize the uniform, exponential, normal, gamma, beta, chi-squared and Cauchy laws, and compute their means and variances;
- prove that the exponential law has no memory, and that an affine function of a normal variable is normal;
- compute $\Phi$ by numerical integration, and use its table;
- draw samples from each law with uniform random numbers.

## Prerequisites

From Chapter 1 you need the uniform probability on an interval (@def:uniform-interval). From Chapter 2 you need the rule for the complements of independent events (@prop:cp-independent-complements). From Chapter 3 you need densities, distribution functions, the density of a monotone function and the quantile transform (@def:density, @thm:cdf-properties, @thm:density-transform, @thm:quantile-transform). From Chapter 4 you need the expectation of a variable with a density, the law of the unconscious statistician, the variance and the tail formula (@def:expectation-density, @thm:lotus, @prop:variance-formula, @prop:tail-formula). From Chapter 5 you need the geometric law and its memoryless property (@def:geometric, @thm:geometric-memoryless, @prop:dl-slots-limit). From the calculus course you need improper integrals, the Gaussian integral (@thm:gaussian-integral), the gamma function (@def:gamma-function) and Simpson's rule (@def:simpson-rule, @thm:simpson-error).
