---
title: "M-estimators and Z-estimators"
---

Two of Newcomb's $66$ times for light lie far below the others (@fig:mzes-newcomb). They move the mean, and they do not move the median. This chapter gives one theory for both estimates, and for many others: each one is a highest point of a mean, or a zero of a mean.

::: figure fig:mzes-newcomb {fig=p7-mzes-newcomb width=0.95 panels=2}
Newcomb's times for light, in the units of the first section. (a) All $66$ values. (b) The $64$ values above $0$. The lines mark the mean of all values $26.21$, the median $27$ and the mean of the $64$ values $27.75$.
:::

The theory needs no right model. It says what an estimate converges to, how large its error is, and how much a few wrong values can change it.

## Goals

After this chapter you can:

- write an estimator as a zero or a highest point of a mean over the data, and name its target;
- prove that it is consistent, with a separated maximum, a compact set or a convex criterion;
- find its limit law and its standard error with the sandwich, also in a wrong model;
- improve a simple estimator with one step of Newton's method;
- compute influence functions and breakdown points;
- choose the cut of Huber's estimator, and say in which class it is best;
- estimate a mean from data with heavy tails.

## Prerequisites

Chapters 1, 3 and 4: @thm:smod-cumulants, @def:unbi-regular, @lem:unbi-interchange, @prop:umpt-affinity-bounds. P1: @thm:hoeffding. P2: @def:desc-mad, @def:desc-trimmed-mean, @prop:desc-median-minimizes, @prop:pest-median-efficiency, @prop:sdist-quantile-asymptotic, @thm:mle-asymptotic-normal, @thm:nlm-gauss-markov, @prop:nlm-sandwich. P3: @prop:slaw-iid-truncation, @thm:lind-multivariate, @thm:lind-lindeberg-feller, @thm:chf-cramer-wold, @thm:wconv-slutsky. N2: @thm:implicit-function. N3: @thm:cmap-banach. N6: @thm:mct-dominated, @prop:lsp-riesz-subsequence.

In this chapter $\rho$ is a loss, not the affinity of Section 4.9. The matrix $\mathbf{1}_k$ is the identity matrix, and $\mathbf{1}\{\cdot\}$ is $1$ if the condition holds and $0$ otherwise. The density and the distribution function of $N(0, 1)$ are $\varphi_0$ and $\Phi$. The letter $k$ is the dimension of $\theta$, and from Section 5.8 on the constant of Huber's estimator.

The programs are in `examples/P7/mest/`.
