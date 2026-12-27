---
title: "Empirical processes and Glivenko-Cantelli and Donsker classes"
---

At one point $t$ the empirical distribution function is a mean, and the central limit theorem gives its error. The largest error over all $t$ needs more. This chapter treats the whole function $f \mapsto P_n f - P f$ on a class of functions $f$ as one random object, the [[empirical-process|empirical process]], and finds its limit.

## Goals

After this chapter you can:

- show that means converge uniformly over a class, with brackets or with covering numbers;
- say what weak convergence means for random functions, and prove it with the criterion;
- show that a class is a Donsker class;
- compute the exact and the limit law of the largest distance between two empirical distribution functions;
- find limit laws of quantiles and of other functions of a distribution function with the functional delta method;
- find the limit law or the rate of an M-estimator whose criterion has corners or jumps.

## Prerequisites

Chapter 5: @thm:mzes-argmax. P2: @thm:desc-glivenko-cantelli, @thm:desc-dkw, @eq:perm-kolmogorov, @pit:perm-ks-estimated. P3: @thm:indep-kolmogorov-extension, @thm:slaw-kolmogorov, @def:wconv-weak, @thm:wconv-portmanteau, @thm:lind-multivariate. P8: @def:rmn-covering, @prop:rmn-packing, @prop:rmn-volume, @thm:vcu-symmetrization, @prop:vcu-tail, @prop:vcu-linear, @thm:vcu-covering, @eq:chn-exponential, @ex:chn-processes, @thm:chn-continuity. D1: @thm:reflection-principle.

As in Chapter 5, $P_n f$ is the mean of $f$ over the data and $G_n f = \sqrt n \, (P_n f - P f)$. The letter $F$ is an envelope in Sections 7.2 to 7.4, 7.7 and 7.8, and a distribution function elsewhere. $K$ is Kolmogorov's distribution function, and $C$ is a constant.

The programs are in `examples/P7/empproc/`.
