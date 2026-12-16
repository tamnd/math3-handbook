---
title: "Bayesian inference with conjugate priors"
---

Minh plants 20 seeds of a new variety, and 14 of them germinate. What does he now know about the germination rate $p$? Chapter 4 gives the single number $\hat p = 0.7$, and Chapter 5 gives an interval with a stated coverage. This chapter treats $p$ itself as uncertain and gives it a law. Before the trial, Minh's belief about $p$ is a density, the prior. After the trial, Bayes's rule turns it into a new density, the posterior. @fig:conj-opening shows the two densities and the likelihood that connects them.

::: figure fig:conj-opening {fig=p2-conj-opening width=0.8}
The germination rate after 14 seeds of 20. The prior $\operatorname{Beta}(2, 2)$ (dashed) is wide and centred at $\frac12$. The likelihood $p^{14}(1-p)^6$, scaled to area 1 (dotted), peaks at the maximum likelihood estimate 0.7. The posterior $\operatorname{Beta}(16, 8)$ (solid) lies between them and is narrower than both.
:::

The posterior is a complete answer: it gives the probability of any statement about $p$, such as $P(p > 0.5 \mid \text{data}) = 0.953$. For most priors the posterior has no closed form. For some pairs of model and prior, the posterior is in the same family as the prior, and the update only changes the parameters. These conjugate pairs are the subject of the chapter. They give exact answers with pencil and paper, and they show the general behaviour of Bayesian inference that later volumes compute by simulation.

The first three sections find posteriors: Bayes's rule for a parameter, the beta-binomial pair, and the gamma, normal and exponential family pairs. The next three sections use them: summaries and credible intervals, Bayes estimators from a loss function, and predictions of new data. The last three sections discuss the choice of prior, the normal model with two unknown parameters, and the behaviour for large samples, where the posterior forgets the prior and Bayes factors compare models.

## Goals

After this chapter you can:

- compute a posterior from a prior and a likelihood, on a grid or in closed form;
- update the beta, gamma and normal conjugate priors, and explain the posterior mean as a weighted mean;
- find the conjugate prior of an exponential family;
- compute equal-tailed and highest posterior density intervals, and explain how they differ from confidence intervals;
- derive Bayes estimators for squared and absolute loss;
- compute posterior predictive probabilities;
- choose between flat, informative and Jeffreys priors, and check whether an improper prior gives a proper posterior;
- show that the posterior concentrates at the true value, and compute a Bayes factor.

## Prerequisites

From P1 you need Bayes's rule (@thm:bayes), the law of total probability (@thm:total-probability), conditional densities (@def:conditional-density), the tower rule (@thm:tower-rule) and Chebyshev's inequality (@thm:chebyshev-inequality). You also need the binomial, Poisson and normal laws (@def:binomial, @def:poisson, @def:normal-law) and the gamma and beta laws (@def:gamma-law, @def:beta-law, @prop:cl-beta-function). From Chapter 2 you need the $t$ law (@def:sdist-t) and the laws of a normal sample (@thm:sdist-normal-sample). From Chapter 3 you need exponential families (@def:pest-exponential-family), sufficiency (@thm:pest-factorization) and bias (@def:pest-bias). From Chapter 4 you need the likelihood (@def:mle-likelihood) and the Fisher information (@def:mle-fisher-information). From Chapter 5 you need the $t$ interval (@thm:cint-t-interval) and coverage (@def:cint-coverage).
