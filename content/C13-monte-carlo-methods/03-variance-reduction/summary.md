---
title: Summary
---

- Each method keeps the estimator unbiased, or nearly so, and makes the constant $\sigma^2$ in $\sigma^2/n$ smaller, at the same cost in values of $f$.
- Harris's inequality (@lem:vred-monotone-correlation): increasing functions of independent coordinates are positively correlated. So an antithetic pair is never worse than two independent points for a monotone $f$ (@thm:vred-antithetic-monotone).
- A control $h$ with a known mean removes the share $\rho^2$ of the variance at the best $\beta^*$ (@prop:vred-control-optimal). The least squares $\hat{\beta}$ from the same sample has the same limit law (@thm:vred-control-estimated). With a floor on $S_{hh}$ and bounded $f$ and $h$, its bias is at most $C/n$ (@prop:vred-regression-estimator).
- Stratification with proportional allocation removes the variance between the strata (@prop:vred-proportional). Neyman allocation also removes the spread of the $\sigma_k$ (@prop:vred-neyman).
- One point in each of $k^d$ cubes has the error at most $L\sqrt{d}\,n^{-1/2 - 1/d}/\sqrt{12}$ for a Lipschitz $f$ (@thm:vred-stratified-lipschitz). This is the best order for the randomized rules of Chapter 1.
- A Latin hypercube stratifies each coordinate. For an additive $f$ its variance is that of one stratified sample in each coordinate (@prop:vred-latin-additive), and it is never worse than $n - 1$ crude points (@thm:vred-latin-owen).
- Conditioning never increases the variance (@prop:vred-conditional). Common random numbers help for two functions that move in the same direction (@prop:vred-common-random-numbers).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{\theta}_{\mathrm{anti}}$ | the antithetic estimator with $m$ pairs | @sec:vred-antithetic |
| $\hat{\theta}_\beta$ | the control estimator with the coefficient $\beta$ | @sec:vred-control |
| $\beta^*$ | the best coefficient $\operatorname{Cov}(f, h)/\operatorname{Var} h$ | @sec:vred-control |
| $S_{fh}, S_{hh}$ | the sample covariance of $f$ and $h$, and the sample variance of $h$ | @sec:vred-control |
| $R^2$ | the squared multiple correlation of $f$ with the controls | @sec:vred-control |
| $p_k, \sigma_k^2$ | the probability of stratum $k$, and the variance of $f$ in it | @sec:vred-stratified |
| $\hat{\theta}_{\mathrm{str}}$ | the stratified estimator | @sec:vred-stratified |
| $\hat{\theta}_{\mathrm{cube}}$ | one uniform point in each of $k^d$ cubes | @sec:vred-cube |
| $\hat{\theta}_{\mathrm{LHS}}$ | Latin hypercube sampling | @sec:vred-latin |
| $\hat{\theta}_{\mathrm{reg}}$ | the regression estimator with a floor $\tau$ | @sec:vred-compare |
