---
title: Summary
---

- The posterior law is a random law. It is consistent if the prior gives mass to each Kullback-Leibler neighbourhood of the truth and there are tests with exponentially small errors (@thm:brvm-schwartz).
- Tests whose errors only go to $0$ give tests with errors $\exp(-cn \min(\lvert \theta - \theta_0 \rvert^2, 1))$ (@lem:brvm-tests). They exist for compact parameter sets and for exponential families (@prop:brvm-tests-exist).
- *Bernstein-von Mises.* Let the model be differentiable in quadratic mean with an invertible information, let $\theta_0$ be an inner point that tests can separate, and let the prior density be continuous and positive there. Then $d_{TV}(\Pi_n, N(\hat\theta_n, (n \hat I_n)^{-1})) \to 0$ in probability for a good center $\hat\theta_n$ (@thm:brvm-main).
- So credible intervals between two posterior quantiles, and ellipsoids around $\hat\theta_n$, have the right coverage in the limit (@cor:brvm-credible). Not every credible set has it (@pit:brvm-any-set).
- The posterior median, and the posterior mean for a prior with a mean, have the limit law $N(0, I^{-1})$ (@thm:brvm-bayes-estimators).
- In a wrong model the center is right and the width is wrong (@thm:brvm-misspecified, stated).
- The evidence is $(2\pi/n)^{k/2} L_n(\hat\theta_n) \pi(\hat\theta_n)/\sqrt{\det I}$ up to a factor that goes to $1$ (@thm:brvm-laplace). A further parameter costs $\frac12 \ln n$ (@cor:brvm-bic).
- For the end of a uniform law the limit is exponential (@prop:brvm-uniform). At the edge of $\Theta$, and with infinitely many parameters, credible sets can fail.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Pi_n$ | posterior law | @sec:brvm-posterior |
| $K_\varepsilon$ | Kullback-Leibler neighbourhood | @sec:brvm-posterior |
| $\tilde\Pi_n$ | posterior law of $\sqrt n \, (\theta - \theta_0)$ | @sec:brvm-theorem |
| $\hat I_n$ | estimate of the information | @sec:brvm-theorem |
| $J_n(\theta)$ | observed information of one datum | @sec:brvm-laplace |
| $\hat\ell_j$ | largest log likelihood of the model $M_j$ | @sec:brvm-laplace |
| $B_{10}$ | Bayes factor of $M_1$ against $M_0$ | @sec:brvm-laplace |
