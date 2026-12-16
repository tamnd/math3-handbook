---
title: Summary
---

- The likelihood is the probability or density of the observed data as a function of the parameter, and the log-likelihood is its logarithm (@def:mle-likelihood). Only ratios of likelihoods have a meaning, and the likelihood is not a density of $\theta$ (@pit:mle-not-probability).
- The maximum likelihood estimator maximizes the likelihood (@def:mle-mle). It may sit at a boundary (@ex:mle-uniform), it may fail to exist (@pit:mle-may-not-exist), and it commutes with any function of the parameter (@prop:mle-invariance). In an exponential family it matches the mean of the sufficient statistic (@prop:mle-expfam).
- The score is the derivative of the log-likelihood, with mean 0 at the true value (@def:mle-score, @prop:mle-score-mean-zero). The Fisher information is its variance, equal to the mean curvature (@def:mle-fisher-information, @thm:mle-information-identity), and it adds up over independent observations (@prop:mle-information-additive).
- The Cramér-Rao bound $\frac{g'(\theta)^2}{nI(\theta)}$ limits the variance of every unbiased estimator in a regular model (@thm:mle-cramer-rao). An estimator that reaches it is efficient, which forces an exponential family (@def:mle-efficient, @cor:mle-efficiency). Without the regularity conditions the bound can fail (@pit:mle-cr-regularity).
- The Kullback-Leibler divergence is nonnegative, and 0 only for equal laws (@def:mle-kl, @thm:mle-gibbs). The average log-likelihood converges to a function with its peak at the true value, so the MLE is consistent: for a finite parameter space (@prop:mle-consistency-finite) and for a concave log-likelihood (@thm:mle-consistency).
- In a regular model, $\sqrt n(\hat\theta_n - \theta_0)$ tends to $\mathcal N(0, \frac{1}{I(\theta_0)})$ (@def:mle-asymptotic-normal, @thm:mle-asymptotic-normal). The normal limit can be poor in the tails (@pit:mle-asymptotic-tails).
- Newton's method and Fisher scoring compute the MLE when no formula exists (@alg:mle-newton); in an exponential family they agree (@prop:mle-fisher-scoring). A root of the score may be a local maximum that is not global (@ex:mle-cauchy, @pit:mle-local-maximum).
- The standard error is $\frac{1}{\sqrt{I_n(\hat\theta)}}$ or $\frac{1}{\sqrt{J_n(\hat\theta)}}$, with the observed information $J_n$ (@def:mle-observed-information). The profile likelihood handles nuisance parameters and gives intervals that follow the skew of the likelihood (@def:mle-profile).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L_n(\theta)$ | the likelihood of a sample of size $n$, the joint density or mass function of the data as a function of the parameter | @sec:mle-likelihood |
| $\ell_n(\theta)$ | the log-likelihood of a sample of size $n$, the logarithm of the likelihood | @sec:mle-likelihood |
| $S_n(\theta)$ | the score of a sample of size $n$, the derivative of the log-likelihood in the parameter | @sec:mle-information |
| $I(\theta)$ | the Fisher information of one observation, the variance of its score | @sec:mle-information |
| $I_n(\theta)$ | the Fisher information of a sample of size $n$, $n$ times the information of one observation | @sec:mle-information |
| $D(f \,\|\, g)$ | the Kullback-Leibler divergence of a density or mass function $g$ from $f$ | @sec:mle-consistency |
| $J_n(\theta)$ | the observed information of a sample of size $n$, minus the second derivative of the log-likelihood | @sec:mle-standard-errors |
| $\ell_p(\psi)$ | the profile log-likelihood of one parameter, the largest log-likelihood over the other parameters | @sec:mle-standard-errors |
