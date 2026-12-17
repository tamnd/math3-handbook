---
title: Summary
---

- A prior $\pi(\theta)$ and a model $f(x \mid \theta)$ give a joint law. The posterior is the conditional law of $\theta$ given the data: $\pi(\theta \mid x) \propto \pi(\theta)L(\theta)$ (@def:conj-prior, @def:conj-posterior). A value with prior probability 0 stays at 0 (@pit:conj-zero-prior).
- A beta prior and binomial data give a beta posterior: $\operatorname{Beta}(a + k, b + n - k)$. The posterior mean is a weighted mean of the prior mean and $\frac kn$, and the weight of the data tends to 1 (@thm:conj-beta-binomial, @prop:conj-posterior-mean-weights).
- Updating one observation at a time gives the same posterior as updating with all the data (@prop:conj-sequential). With the uniform prior, the next trial succeeds with the probability $\frac{k+1}{n+2}$ (@prop:conj-rule-of-succession).
- Gamma priors are conjugate for Poisson and exponential data, and normal priors for normal data with a known variance, where the precisions add. Every exponential family has a conjugate family (@prop:conj-gamma-poisson, @thm:conj-normal-normal, @thm:conj-expfam-conjugate).
- A credible interval holds $\theta$ with a stated posterior probability. The HPD interval is the shortest one, and @alg:conj-hpd finds it from the quantiles. A credible interval is not a confidence interval (@def:conj-credible, @def:conj-hpd, @pit:conj-credible-confidence).
- The posterior mean minimizes the Bayes risk for squared loss, and the posterior median for absolute loss. Bayes estimators are biased, and they trade bias for variance (@thm:conj-posterior-mean-optimal, @prop:conj-posterior-median).
- The predictive law averages the model over the posterior. It is wider than the plug-in law; for binomial data it is the beta-binomial law (@def:conj-predictive, @prop:conj-beta-binomial-predictive).
- An improper prior can give a proper posterior, but this must be checked. The Jeffreys prior $\sqrt{I(\theta)}$ does not depend on the choice of parameter (@def:conj-improper, @pit:conj-improper-posterior, @prop:conj-jeffreys-invariant).
- For normal data with both parameters unknown, the normal-gamma prior is conjugate, and the marginal posterior of $\mu$ is a $t$ law. The prior $\frac{1}{\sigma^2}$ reproduces the $t$ interval (@thm:conj-normal-gamma, @cor:conj-flat-t).
- The posterior concentrates at the true value and becomes normal. Bayes factors compare models, and they can disagree with p-values in large samples (@prop:conj-concentration, @def:conj-bayes-factor, @ex:conj-lindley).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi(\theta)$ | the prior density of the parameter; $\pi(\theta \mid x)$ is the posterior density | @sec:conj-posterior |
| $m(x)$ | the marginal density of the data, the prior mean of the likelihood | @sec:conj-posterior |
| $\operatorname{NG}(\mu_0, \kappa_0, a_0, b_0)$ | the normal-gamma law of a normal mean and precision | @sec:conj-normal-gamma |
| $L(\theta, a)$ | the loss of the estimate $a$ when the parameter is $\theta$ | @sec:conj-decision |
| $r(\pi, \delta)$ | the Bayes risk of the estimator $\delta$ under the prior $\pi$ | @sec:conj-decision |
| $\operatorname{BetaBin}(m, a, b)$ | the beta-binomial law with $m$ trials and the parameters $a$ and $b$ | @sec:conj-predictive |
| $\pi_J$ | the Jeffreys prior, proportional to the square root of the Fisher information | @sec:conj-priors |
| $B_{01}$ | the Bayes factor of the model $M_0$ against the model $M_1$ | @sec:conj-large-samples |
