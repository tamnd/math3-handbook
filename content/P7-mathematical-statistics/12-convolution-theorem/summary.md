---
title: Summary
---

- Hodges's estimator beats the mean at one point in the limit, but its largest risk is at least $\frac12(\sqrt n + 1)$ times that of the mean (@prop:cvlm-hodges).
- An estimator is regular if its scaled error has the same limit law under all $\theta_0 + h/\sqrt n$ (@def:cvlm-regular). An asymptotically linear one is regular if and only if $E_{\theta_0} [a \, s^{\mathsf T}] = \dot\psi$ (@prop:cvlm-linear-regular).
- The limit law of a regular estimator is $N(0, \Sigma) * M$ with $\Sigma = \dot\psi I^{-1} \dot\psi^{\mathsf T}$ (@thm:cvlm-convolution). So its covariance is at least $\Sigma$ (@cor:cvlm-covariance).
- Independent noise never lowers the mean of a bowl-shaped loss of a normal vector with mean $0$ (@lem:cvlm-anderson). The proof uses an inequality for integrals (@lem:cvlm-prekopa-leindler).
- For one observation from $N(h, I^{-1})$ the minimax risk is $E \, \ell(Z)$ with $Z \sim N(0, \Sigma)$ (@thm:cvlm-gaussian-minimax).
- For every sequence of estimators the largest limit risk near $\theta_0$ is at least $E \, \ell(Z)$ (@thm:cvlm-minimax).
- An estimator is asymptotically efficient if and only if it is asymptotically linear with $a = \dot\psi I^{-1} s$ (@thm:cvlm-best-regular). A consistent zero of the likelihood equation is, under the classical conditions (@thm:cvlm-mle-efficient).
- A risk that goes to $0$ at one point has a price without bound near it (@prop:cvlm-price).
- For the mean of a law with an unknown form the bound is the variance (@thm:cvlm-mean).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_n$ | $\sqrt n \, (T_n - \psi(\theta_0))$ | @sec:cvlm-regular |
| $E_{n,h}$ | mean under $\theta_0 + h/\sqrt n$ | @sec:cvlm-regular |
| $\Sigma$ | $\dot\psi I^{-1} \dot\psi^{\mathsf T}$ | @sec:cvlm-convolution |
| $L_1 * L_2$ | convolution of two laws | @sec:cvlm-convolution |
| $V_\tau$ | covariance of the posterior law | @sec:cvlm-gaussian-minimax |
| $\Lambda(h)$ | limit of the likelihood ratios of $h$ against $0$ | @sec:cvlm-local-minimax |
| $\ell_\varepsilon$ | lower envelope of $\ell$ | @sec:cvlm-local-minimax |
| $\tilde s_1$ | efficient score | @sec:cvlm-efficient |
| $P_{t,g}$ | the law $(1 + tg) \, dP$ | @sec:cvlm-beyond |
