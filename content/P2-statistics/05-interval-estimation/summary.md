---
title: Summary
---

- A confidence set is a random set $C(X)$, and its coverage probability $\gamma(\theta)$ is the chance that it contains the true value (@def:cint-confidence-set, @def:cint-coverage). The level is a property of the method, not a probability for the parameter after the data are in (@pit:cint-probability-of-mu).
- A pivot is a function of the data and the parameter with a law that does not depend on the parameter, and its quantiles give exact intervals (@def:cint-pivot, @thm:cint-pivot-interval). In a normal sample the $t$ interval covers $\mu$ and the chi-squared interval covers $\sigma^2$ (@thm:cint-t-interval, @prop:cint-variance-interval). Both rely on normality, the variance interval most (@pit:cint-normality).
- Two independent samples give the pooled interval for $\mu_1 - \mu_2$ when the variances are equal, and Welch's interval when they may differ (@thm:cint-two-sample-t, @prop:cint-welch). Paired data need the interval for the mean difference (@prop:cint-paired, @pit:cint-paired-as-independent).
- For a proportion the Wald interval covers poorly, even for large $n$ (@pit:cint-wald-proportion). The Wilson interval inverts the score statistic and covers near the level (@def:cint-wilson, @prop:cint-wilson-solves). The Clopper-Pearson interval inverts the binomial tails and never covers less than the level (@def:cint-clopper-pearson, @thm:cint-clopper-pearson-coverage). The exact coverage is a finite sum (@alg:cint-coverage).
- In a regular model the MLE gives the Wald interval $\hat\theta_n \pm z_{\alpha/2} / \sqrt{n I(\hat\theta_n)}$ with the asymptotic level $1 - \alpha$ (@thm:cint-wald-asymptotic). A variance-stabilizing transformation makes the standard error free of $\theta$ (@prop:cint-variance-stabilizing).
- The likelihood interval keeps the $\theta$ with $\ell_n(\theta) \ge \ell_n(\hat\theta_n) - \frac12 \chi^2_{1, \alpha}$. It has the asymptotic level, follows the skew of the likelihood and respects every reparametrization (@def:cint-likelihood-interval, @prop:cint-likelihood-asymptotic, @pit:cint-wald-boundary).
- A prediction interval covers a new observation, and it is wider than the confidence interval for the mean by a factor near $\sqrt{n+1}$ (@def:cint-prediction-interval, @prop:cint-prediction, @pit:cint-prediction-normality). The width of an interval sets the size of a study (@prop:cint-sample-size).
- Several intervals at the level $1 - \alpha$ each can miss together much more often than $\alpha$. Bonferroni's rule uses the level $1 - \frac\alpha k$ for each of $k$ intervals (@prop:cint-bonferroni), and intervals chosen after looking at the data lose their level (@pit:cint-selected).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C(X)$ | a confidence set, a set of parameter values computed from the data | @sec:cint-meaning |
| $\gamma(\theta)$ | the coverage probability of a confidence set at the parameter value $\theta$ | @sec:cint-meaning |
| $t_{k, \alpha}$ | the upper $\alpha$ point of the $t$ law with $k$ degrees of freedom | @sec:cint-pivots |
| $\chi^2_{k, \alpha}$ | the upper $\alpha$ point of the chi-squared law with $k$ degrees of freedom | @sec:cint-pivots |
| $S_p^2$ | the pooled variance of two samples | @sec:cint-two-samples |
| $F_{m, n, \alpha}$ | the upper $\alpha$ point of the $F$ law with $m$ and $n$ degrees of freedom | @sec:cint-two-samples |
| $z_\alpha$ | the upper $\alpha$ point of the standard normal law | @sec:cint-proportion |
| $J_n(\theta)$ | the observed information of a sample of size $n$ | @sec:cint-wald |
