---
title: Log-Sobolev inequalities and the entropy method of Herbst
---

Take $n$ independent standard normal variables and keep only the largest one. For $n = 10^6$ this number has a standard deviation of $0.25$, one quarter of the standard deviation of a single variable. In @fig:lsi-maximum the variance of the largest of $n$ variables falls slowly as $n$ grows.

::: figure fig:lsi-maximum {fig=p8-lsi-maximum width=0.8 panels=1}
The variance of the largest of $n$ independent $N(0, 1)$ variables (solid, with dots at the powers of $10$) and the bound $1$ of @thm:lsi-poincare (dashed). The scale of $n$ is logarithmic.
:::

The maximum is $1$-Lipschitz, and @thm:cms-gauss says that all $1$-Lipschitz functions in Gauss space have bounded fluctuations. The proof there turns a Gaussian vector into a copy of itself, so it needs the symmetry of the Gaussian law. The constant in its exponent is also not the best one.

This chapter has another method. It asks how much a function varies if only one coordinate changes, and it adds the answers. For the variance this is an inequality of Efron and Stein. For exponential tails the variance is replaced by an entropy, which adds up in the same way. The method works for all product laws. In Gauss space it gives the best constant, and it uses neither rotations nor isoperimetry.

## Goals

After this chapter you can:

- bound the variance of a function of independent variables by its changes in single coordinates;
- compute the entropy of a random variable, and use its dual formula;
- compare two laws by relative entropy, total variation and transportation cost;
- prove the logarithmic Sobolev inequality on the cube and pass to Gauss space by the central limit theorem;
- turn an inequality for the entropy into a tail bound with Herbst's argument;
- prove tail bounds of Poisson type for functions that bound themselves;
- choose between the methods of Chapters 3 to 5 for a given function.

## Prerequisites

Chapter 1: @eq:sgv-h, @eq:sgv-h-lower. Chapter 3: @lem:cms-smoothing. P1: @thm:chernoff-bound, @lem:lln-hoeffding-lemma, @thm:mgf-moments, @def:total-variation, @def:coupling. P3: @def:wconv-weak, @thm:lind-multivariate, @def:ldev-relative-entropy. N6: @thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated, @thm:mct-fatou, @thm:lsp-holder, @thm:radn-radon-nikodym. A1: @thm:spectral-real.

In this chapter $X = (X_1, \ldots, X_n)$ has independent coordinates, and $X_i$ has its values in a measurable space $S_i$. The $\varepsilon_i$ are independent random signs, and $g$ is a standard Gaussian vector. We put $0 \log 0 = 0$, and $\log$ is the natural logarithm.

The programs are in `examples/P8/entropy/`.
