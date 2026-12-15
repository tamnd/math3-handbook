---
title: Classic continuous distributions
---

A shop rounds each price to the nearest cent. A bus comes at a random moment. A surveyor measures the same angle ten times and gets ten slightly different numbers. A web server waits for the third request of the next minute. A poll asks how many voters favour a new law. In each case the result is a real number, and no single value has a positive probability. Chapter 3 described such results by densities (@def:density). This chapter studies the six densities in @fig:cl-laws, which describe these situations again and again.

::: figure fig:cl-laws {fig=p1-continuous-laws width=1}
Six classic densities and a typical use of each. (a) The uniform law on $[-\frac12, \frac12]$, for a rounding error. (b) The exponential law with the rate 1, for a wait. (c) The standard normal law, for an error of measurement. (d) The gamma law $\operatorname{Gamma}(3, 1)$, for the wait for the third event. (e) The beta law $\operatorname{Beta}(2, 5)$, for a proportion. (f) The Cauchy law (colour) against the standard normal law (dashed): its peak is lower and its tails are heavier.
:::

The six laws are related. The uniform law is the source of all the others, because a quantile function turns a uniform number into a number with any given law (@thm:quantile-transform). The exponential law is the limit of the geometric law of Chapter 5, and like it, it has no memory. The gamma law is the limit of the negative binomial law: it is the wait for the $r$-th event of a stream of random events. The beta law describes a proportion, and the maximum of $n$ uniform numbers is one of its cases. The normal law is the law of errors, and the chi-squared and Cauchy laws come from normal numbers by squares and by quotients.

The normal law gets the most room. Its distribution function $\Phi$ has no elementary formula, so a program computes it with Simpson's rule. The last section shows how a computer draws samples from each law.

## Goals

After this chapter you can:

- recognize the uniform, exponential, normal, gamma, beta, chi-squared and Cauchy laws in a description of an experiment, and give their densities and distribution functions;
- compute means and variances for these laws, and prove the formulas with the gamma function;
- prove that the exponential law has no memory, and that it is the limit of scaled geometric laws;
- prove that the normal density integrates to 1, that an affine function of a normal variable is normal, and use the table of $\Phi$;
- compute $\Phi$ by numerical integration, and bound the error;
- find the densities of the square of a normal variable and of the tangent of a uniform angle;
- draw samples from each law with uniform random numbers.

## Prerequisites

From Chapter 1 you need the uniform probability on an interval (@def:uniform-interval). From Chapter 3 you need densities, distribution functions, the density of a monotone function and the quantile transform (@def:density, @thm:cdf-properties, @thm:density-transform, @thm:quantile-transform). From Chapter 4 you need the expectation of a variable with a density, the law of the unconscious statistician, the variance and the tail formula (@def:expectation-density, @thm:lotus, @prop:variance-formula, @prop:tail-formula). From Chapter 5 you need the geometric law and its memoryless property (@def:geometric, @thm:geometric-memoryless, @prop:dl-slots-limit). From the calculus course you need improper integrals, the Gaussian integral (@thm:gaussian-integral), the gamma function (@def:gamma-function) and Simpson's rule (@def:simpson-rule, @thm:simpson-error).
