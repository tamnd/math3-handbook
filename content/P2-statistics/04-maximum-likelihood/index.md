---
title: "Maximum likelihood"
---

Minh plants 20 seeds of a new kind of rice, and 7 of them come up. What is the germination rate $p$? Before the experiment, the number $X$ of seeds that come up has the binomial law with the probability $\binom{20}{7} p^7 (1-p)^{13}$ of the value 7. After the experiment, the 7 is fixed and $p$ is unknown. Read the same formula as a function of $p$. @fig:mle-opening draws it. It is 0 at $p = 0$ and at $p = 1$, where the data are impossible, and it is largest at $p = 0.35$. The value $0.35$ is the rate that makes the observed result most probable.

::: figure fig:mle-opening {fig=p2-mle-opening width=1}
The probability $L(p) = \binom{20}{7} p^7 (1 - p)^{13}$ of 7 germinations in 20 trials, read as a function of the unknown rate $p$. It is largest at $\hat p = \frac{7}{20} = 0.35$, with the value $0.1844$.
:::

This chapter turns that idea into a general method. The likelihood is the probability or the density of the observed data, read as a function of the parameter. The maximum likelihood estimator is the point where the likelihood is largest. The method needs no clever guess: it applies to every model that has a density, and it gives the same answer as common sense in the simple models.

The second half of the chapter explains why the method works. The score and the Fisher information measure how fast the likelihood changes with the parameter. The bound of Cramér and Rao says that no unbiased estimator has a variance below the inverse of the information. As the sample grows, the maximum likelihood estimator converges to the true value, its law is approximately normal, and its variance approaches that bound. The last two sections compute the estimator by Newton's method when no formula exists, and give it a standard error.

## Goals

After this chapter you can:

- write the likelihood and the log-likelihood of a model, and find the maximum likelihood estimator by calculus or at a boundary;
- use the invariance of the estimator to estimate a function of the parameter;
- compute the score and the Fisher information, and prove the identity between the two forms of the information;
- prove the bound of Cramér and Rao, and decide if an unbiased estimator reaches it;
- explain consistency with the Kullback-Leibler divergence, and prove Gibbs' inequality;
- state and prove the asymptotic normality of the estimator, and use it to give a standard error;
- compute the estimator with Newton's method and Fisher scoring, in Go, and recognize a local maximum that is not global;
- form the profile likelihood of one parameter when the model has others.

## Prerequisites

From P1 you need the classic laws (@def:bernoulli, @def:binomial, @def:poisson, @def:normal-law, @def:exponential-law, @def:uniform-law, @def:gamma-law, @def:cauchy-law). You also need Jensen's inequality (@thm:jensen), the Cauchy-Schwarz inequality for expectations (@thm:cauchy-schwarz-expectation), the laws of large numbers (@thm:weak-law, @thm:strong-law), the central limit theorem (@thm:clt) and the modes of convergence (@def:convergence-in-probability, @def:convergence-in-distribution). From N1 you need Taylor's theorem (@thm:taylor-lagrange), Newton's method (@def:newton-iteration, @thm:newton-quadratic), the gamma function (@def:gamma-function) and differentiation under the integral sign (@lem:tech-differentiate-under). From N2 you need the Hessian and the second derivative test (@def:hessian, @thm:second-derivative-test-rn). From Chapter 3 you need statistical models, estimators, consistency, sufficiency and exponential families (@def:pest-model, @def:pest-estimator, @def:pest-consistent, @thm:pest-factorization, @def:pest-exponential-family, @prop:pest-expfam-moments). From Chapter 2 you need Slutsky's theorem (@thm:sdist-slutsky) and the delta method (@prop:sdist-delta-method).
