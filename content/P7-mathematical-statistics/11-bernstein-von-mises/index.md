---
title: "The Bernstein-von Mises theorem"
---

For many smooth models with finitely many parameters and for many data the posterior law is nearly the normal law of the maximum likelihood estimator (@fig:brvm-coin). This chapter proves it with its conditions, and it shows where it fails.

::: figure fig:brvm-coin {fig=p7-brvm-coin width=0.98 panels=3}
Densities for the chance $\theta$ of heads of a coin with $30$ percent heads in $n$ tosses: the posterior density for the uniform prior (solid) and the density of $N(0.3, 0.21/n)$ (dashed). (a) $n = 10$. (b) $n = 100$. (c) $n = 1000$. Each panel has a shorter range of $\theta$.
:::

## Goals

After this chapter you can:

- prove that a posterior law gathers near the true parameter;
- prove the normal limit of the posterior law, and check its conditions;
- say which credible intervals are confidence intervals in the limit, and when they are not;
- approximate a Bayes factor by Laplace's method.

## Prerequisites

Chapter 1: @def:smod-exponential, @thm:smod-cumulants. Chapter 2: @eq:dcsn-posterior. Chapter 5: @def:mzes-classical, @thm:mzes-asymptotic-normal, @cor:mzes-mle, @thm:mzes-wald, @prop:mzes-roots, @prop:mzes-sandwich-consistent. Chapter 10: @eq:cgla-dqm, @eq:cgla-new-mass, @prop:cgla-dqm-score, @prop:cgla-dqm-sufficient, @thm:cgla-lan, @eq:cgla-delta, @eq:cgla-lan, @cor:cgla-linear. P1: @thm:hoeffding, @thm:borel-cantelli-first. P2: @thm:conj-beta-binomial, @thm:conj-normal-normal, @pit:conj-zero-prior, @prop:conj-concentration, @prop:conj-jeffreys-invariant, @def:conj-bayes-factor, @ex:conj-lindley, @sec:conj-large-samples. P3: @eq:pexp-total-variation, @prop:pexp-scheffe, @prop:slaw-iid-truncation, @thm:wconv-slutsky, @thm:lind-multivariate, @def:ldev-relative-entropy. N6: @thm:mct-fatou, @thm:mct-dominated, @thm:fub-tonelli.

The letter $\pi$ is the prior and its density, and in a constant such as $2\pi$ the number. $P_n f$ is the mean of $f(X_1), \ldots, f(X_n)$, and $G_n f = \sqrt n \, (P_n f - P f)$. The letter $h$ is the local parameter. The programs are in `examples/P7/posterior/`.
