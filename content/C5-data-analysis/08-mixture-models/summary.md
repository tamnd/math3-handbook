---
title: Summary
---

- A finite mixture is the law of a two-stage experiment with a latent label (@def:gmm-mixture). A Gaussian mixture has $d = (k - 1) + kp + kp(p+1)/2$ free parameters (@def:gmm-gaussian-mixture, @eq:gmm-params).
- The likelihood is the same for all $k!$ orders of the components (@prop:gmm-label-switching). It is unbounded, and a floor $\varepsilon$ on the eigenvalues bounds it (@thm:gmm-unbounded).
- EM maximizes the expected complete-data log-likelihood $Q(\theta \mid \theta_t)$ at each step (@def:gmm-complete-likelihood, @def:gmm-em). Each step raises $\ell$ by at least the gain in $Q$, by Gibbs' inequality (@thm:gmm-em-ascent).
- EM is coordinate ascent on the ELBO $F(q, \theta) \le \ell(\theta)$ (@def:gmm-elbo, @prop:gmm-elbo, @prop:gmm-coordinate-ascent).
- For a Gaussian mixture the M step is a weighted mean and covariance for each component (@thm:gmm-m-step, @alg:gmm-em).
- With equal weights and covariances $\sigma^2 I$, EM tends to Lloyd's algorithm as $\sigma \to 0$ (@thm:gmm-hard-limit). The responsibilities measure doubt.
- The limit points of EM are critical points under Wu's conditions (@thm:gmm-wu). The rate is linear. BIC chooses $k$, after it discards the fits that the floor holds (@eq:gmm-bic, @alg:gmm-bic).
- For a normal pair with values missing at random, EM converges to the maximum likelihood estimate. Its fills lie on the complete-case regression line (@thm:gmm-missing-normal, @alg:gmm-em-missing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi_j$ | the weight of component $j$ of a mixture | @sec:gmm-mixtures |
| $f(x; \mu, \Sigma)$ | the normal density | @sec:gmm-mixtures |
| $f(x; \theta)$ | the density of a mixture | @sec:gmm-mixtures |
| $\ell(\theta)$ | the log-likelihood of the observed data | @sec:gmm-mixtures |
| $\gamma_{ij}$ | the responsibility of component $j$ for point $i$ | @sec:gmm-mixtures |
| $N_j$ | the soft count of component $j$ | @sec:gmm-mixtures |
| $\varepsilon$ | the variance floor | @sec:gmm-mixtures |
| $\ell_c(\theta; z)$ | the complete-data log-likelihood | @sec:gmm-em |
| $Q(\theta \mid \theta')$ | the expected complete-data log-likelihood | @sec:gmm-em |
| $F(q, \theta)$ | the evidence lower bound | @sec:gmm-em |
| $J$ | the derivative of the EM map at its limit | @sec:gmm-convergence |
| $\tau^2$ | the conditional variance of $y$ given $x$ | @sec:gmm-missing |
