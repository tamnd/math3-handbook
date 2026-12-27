---
title: "The Bernstein-von Mises theorem"
---

For a smooth model with finitely many parameters and many data the posterior law is nearly the normal law of the maximum likelihood estimator. This chapter proves it, and it shows where it fails.

## Goals

After this chapter you can:

- prove that a posterior law gathers near the true parameter;
- prove the normal limit of the posterior law, and check its conditions;
- say which credible intervals are confidence intervals in the limit, and when they are not;
- approximate a Bayes factor by Laplace's method.

## Prerequisites

Chapter 1: @def:smod-exponential, @prop:smod-natural-space, @thm:smod-cumulants. Chapter 2: @eq:dcsn-posterior. Chapter 5: @def:mzes-classical, @thm:mzes-asymptotic-normal, @cor:mzes-mle, @prop:mzes-roots, @prop:mzes-sandwich-consistent. Chapter 10: @eq:cgla-dqm, @eq:cgla-new-mass, @prop:cgla-dqm-score, @prop:cgla-dqm-sufficient, @thm:cgla-lan, @eq:cgla-delta, @eq:cgla-lan, @cor:cgla-linear. P1: @thm:hoeffding, @thm:borel-cantelli-first. P2: @thm:conj-beta-binomial, @thm:conj-normal-normal, @pit:conj-zero-prior, @prop:conj-concentration, @prop:conj-jeffreys-invariant, @def:conj-bayes-factor, @ex:conj-lindley, @sec:conj-large-samples. P3: @eq:pexp-total-variation, @prop:pexp-scheffe, @prop:slaw-iid-truncation, @thm:wconv-slutsky, @thm:lind-multivariate, @def:ldev-relative-entropy. N6: @thm:mct-fatou, @thm:mct-dominated, @thm:fub-tonelli.

The letter $\pi$ is the prior and its density, and in a constant such as $2\pi$ the number. $P_n f$ is the mean of $f(X_1), \ldots, f(X_n)$, and $G_n f = \sqrt n \, (P_n f - P f)$. The letter $h$ is the local parameter. The programs are in `examples/P7/posterior/`.
