---
title: The convolution theorem and local asymptotic minimax
---

An estimator of a normal mean can be better than the sample mean at one point and as good at every other point, in the limit. For each finite $n$ it is much worse at some points near the good one (@fig:cvlm-hodges). The two theorems of this chapter take these points into account.

::: figure fig:cvlm-hodges {fig=p7-cvlm-hodges width=0.8}
The number $n E_\theta (T_n - \theta)^2$ for Hodges's estimator against $\theta$, for $n = 25$ (dotted), $100$ (dashed) and $400$ (solid) values from $N(\theta, 1)$. For the sample mean it is $1$ (gray line).
:::

## Goals

After this chapter you can:

- decide with the score if an estimator is regular;
- split the limit law of a regular estimator into the best normal law and independent noise;
- compare laws for every bowl-shaped loss with Anderson's lemma;
- bound the largest risk near a point for all estimators;
- find the efficient influence function, also with a nuisance parameter;
- say what an estimator pays for a gain at one point.

## Prerequisites

Chapters 2 and 3: @def:dcsn-risk, @thm:dcsn-james-stein, @eq:dcsn-james-stein-risk, @eq:dcsn-poisson, @def:unbi-regular, @lem:unbi-interchange, @eq:unbi-efficient-score, @prop:unbi-nuisance, @eq:unbi-gamma, @cor:unbi-local. Chapters 5 and 6: @def:mzes-classical, @cor:mzes-mle, @eq:mzes-mle-law, @thm:mzes-one-step, @eq:mzes-one-step, @exr:mzes-gamma-shape, @def:dlth-asymptotically-linear, @eq:dlth-correlation, @ex:dlth-correlation. Chapters 10 and 11: @def:cgla-dqm, @prop:cgla-dqm-sufficient, @thm:cgla-lan, @eq:cgla-delta, @eq:cgla-lan, @cor:cgla-linear, @thm:cgla-third-lemma, @thm:cgla-representation, @prop:cgla-uniform, @thm:brvm-bayes-estimators. P2: @prop:sdist-quantile-asymptotic. P3: @thm:wconv-prokhorov, @thm:wconv-portmanteau, @thm:wconv-mapping, @thm:wconv-slutsky, @prop:wconv-ui-means, @prop:chf-vector-uniqueness, @thm:chf-levy-continuity. N1: @cor:ps-uniqueness. N6: @thm:fub-tonelli.

In this chapter $h$ is the local parameter, $\ell$ is a loss for the error, and $L$ and $M$ are laws. $\varphi_0$ and $\Phi$ are the density and the distribution function of $N(0, 1)$, and $\varphi_L$ is the characteristic function of $L$. For symmetric matrices $A \ge B$ means that $A - B$ is positive semidefinite.

The programs are in `examples/P7/efficiency/`.
