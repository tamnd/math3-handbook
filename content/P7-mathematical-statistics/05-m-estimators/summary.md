---
title: Summary
---

- An M-estimator makes $P_n m_\theta$ nearly as large as possible, and a Z-estimator solves $P_n \psi_\theta = 0$ (@def:mzes-estimators). Its target is the same point for $P$.
- Consistency follows from uniform convergence and a separated maximum (@thm:mzes-argmax), from a compact set and semicontinuity (@thm:mzes-wald), or from convexity (@thm:mzes-convex).
- Under the classical conditions $\sqrt n \, (\hat\theta_n - \theta_0) \Rightarrow N(0, V^{-1} S V^{-\mathsf T})$ (@thm:mzes-asymptotic-normal). In a right model with the information conditions $V = S = I$ (@cor:mzes-mle).
- In a wrong model maximum likelihood estimates the nearest law, and the data give the sandwich (@prop:mzes-sandwich-consistent).
- One step of Newton's method from a start with an error of the order $1/\sqrt n$ gives the same limit law as the zero (@thm:mzes-one-step).
- A convex criterion needs no derivative at each $x$ (@thm:mzes-convex-normal). Examples are quantiles and absolute errors.
- One wrong value can ruin the mean. The median, the MAD and Huber's estimate bear almost one half (@prop:mzes-breakdown). Huber's estimator has the least largest variance over symmetric contaminations (@thm:mzes-huber-minimax).
- With a finite variance only, the median of means has an error of at most $2 \sigma \sqrt{K/n}$ with a chance of at least $1 - e^{-K/8}$ (@thm:mzes-median-of-means).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P f$, $P_n f$, $G_n f$ | mean under $P$, mean over the data, scaled difference | @sec:mzes-definition |
| $m_\theta$, $\psi_\theta$, $\rho$ | criterion, estimating function, loss | @sec:mzes-definition |
| $V$, $S$ | $-P \dot\psi_{\theta_0}$, $P \psi_{\theta_0} \psi_{\theta_0}^{\mathsf T}$ | @sec:mzes-normality |
| $\operatorname{IF}(x)$ | influence function | @sec:mzes-robustness |
| $\mathcal{P}_\varepsilon$ | contamination neighbourhood | @sec:mzes-huber |
| $K$ | number of blocks | @sec:mzes-heavy-tails |
