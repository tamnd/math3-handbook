---
title: Summary
---

- A statistical model is a family $\{P_\theta : \theta \in \Theta\}$ of laws for the data (@def:pest-model). It is identifiable when different parameters give different laws (@def:pest-identifiable). Every result about an estimator holds only under the model (@pit:pest-model-assumption).
- An estimator is a statistic $T = t(X)$ that guesses $g(\theta)$ (@def:pest-estimator). Its bias is $E_\theta T - g(\theta)$, and it is unbiased when the bias is 0 for every $\theta$ (@def:pest-bias).
- The mean squared error is the variance plus the squared bias (@def:pest-mse, @thm:pest-bias-variance). For a normal sample the biased $\hat\sigma_n^2$ beats the unbiased $S_n^2$ (@prop:pest-s2-mse). For serial numbers the maximum beats the mean (@prop:pest-uniform-max). Simulation measures both errors when no formula exists (@alg:pest-mse).
- An estimator is consistent when it converges in probability to $g(\theta)$ under every $P_\theta$ (@def:pest-consistent). A mean squared error that tends to 0 is enough (@prop:pest-mse-consistent), and continuous functions keep consistency (@lem:pest-continuous-map).
- The method of moments matches the moments of the model with the sample moments (@def:pest-method-of-moments). It is strongly consistent when the moment map has a continuous inverse (@thm:pest-moments-consistent).
- A statistic is sufficient when the conditional law of the data given it does not depend on $\theta$ (@def:pest-sufficient). The factorization theorem finds sufficient statistics (@thm:pest-factorization), and exponential families have sums as sufficient statistics (@def:pest-exponential-family, @prop:pest-expfam-sufficient).
- Conditioning on a sufficient statistic keeps the bias and does not raise the error (@thm:pest-rao-blackwell). An unbiased function of a complete sufficient statistic is the minimum variance unbiased estimator (@def:pest-complete, @thm:pest-lehmann-scheffe).
- Error curves cross, so no estimator is best at every $\theta$. Relative efficiency compares two estimators by their errors, and the median beats the mean for heavy tails (@prop:pest-median-efficiency).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{\theta}$ | an estimator of the parameter $\theta$ | @sec:pest-estimators |
| $b_T(\theta)$ | the bias $E_\theta T - g(\theta)$ of the estimator $T$ | @sec:pest-estimators |
| $\operatorname{MSE}_T(\theta)$ | the mean squared error $E_\theta (T - g(\theta))^2$ of the estimator $T$ | @sec:pest-estimators |
