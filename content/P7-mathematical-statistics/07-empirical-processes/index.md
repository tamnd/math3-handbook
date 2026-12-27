---
title: "Empirical processes and Glivenko-Cantelli and Donsker classes"
---

@fig:dnkc-two-samples shows two samples of the size $50$ and their [[empirical-distribution-function|empirical distribution functions]]. The largest distance is $14/50$. Can two samples from one law differ so much? This chapter finds the law of the largest distance. It treats the errors of infinitely many means as one random function, the [[empirical-process|empirical process]].

::: figure fig:dnkc-two-samples {fig=p7-dnkc-two-samples width=0.8}
Two simulated samples of $50$ values each, one from $N(0, 1)$ (solid) and one from $N(0.4, 1)$ (dashed). The steps are their empirical distribution functions. The thick vertical line marks the largest distance, $14/50 = 0.28$.
:::

## Goals

After this chapter you can:

- prove a uniform law of large numbers with brackets or covering numbers;
- prove weak convergence of random functions with the criterion;
- show that a class is a Donsker class;
- compute the exact and the limit law of the largest distance of two samples;
- find limit laws of quantiles with the functional delta method;
- find the limit law or the rate of an M-estimator whose criterion has corners or jumps.

## Prerequisites

Chapter 5: @thm:mzes-argmax. P2: @thm:desc-glivenko-cantelli, @thm:desc-dkw, @eq:perm-kolmogorov, @pit:perm-ks-estimated. P3: @thm:indep-kolmogorov-extension, @prop:slaw-iid-truncation, @def:wconv-weak, @thm:wconv-portmanteau, @thm:lind-multivariate. P8: @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume, @thm:vcu-symmetrization, @prop:vcu-tail, @prop:vcu-linear, @thm:vcu-covering, @eq:chn-exponential, @ex:chn-processes, @thm:chn-continuity. D1: @thm:reflection-principle.

As in Chapter 5, $G_n f = \sqrt n \, (P_n f - P f)$. The letter $F$ is an envelope in Sections 7.2 to 7.4, 7.7 and 7.8, except where the text calls it a distribution function. In the other sections it is a distribution function. $K$ is Kolmogorov's distribution function, and $C$ is a constant.

The programs are in `examples/P7/empproc/`.
