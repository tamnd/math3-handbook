---
title: Summary
---

- On a partition into events of positive probability, $\mathbb{E}[X \mid \mathcal{G}]$ is the average of $X$ on each cell (@prop:cexp-partition, @alg:cexp-partition). In general it is the $\mathcal{G}$-measurable variable with the defining property @eq:cexp-defining, unique almost surely. For the opening example, from $k = 4$ on, the error halves with each new level of dyadic information.
- For $X \in L^2$, $\mathbb{E}[X \mid \mathcal{G}]$ is the orthogonal projection on the closed subspace $L^2(\mathcal{G})$ (@thm:cexp-l2-projection), and so the best predictor in mean square (@prop:cexp-best-predictor). Truncation and monotone convergence extend it to $L^1$ (@thm:cexp-existence-l1).
- The rules: linearity, monotonicity, the mean, taking out what is known and the tower rule (@thm:cexp-properties). Independence gives the constant $\mathbb{E}[X]$ (@prop:cexp-independent). Then come the conditional Jensen inequality (@thm:cexp-conditional-jensen), the contraction in $L^p$ (@prop:cexp-contraction) and the conditional convergence theorems (@prop:cexp-convergence).
- $\mathbb{P}(A \mid \mathcal{G}) = \mathbb{E}[\mathbf{1}_A \mid \mathcal{G}]$ (@def:cexp-conditional-probability) satisfies the axioms only almost surely, with a null set for each sequence of events, and these null sets can cover $\Omega$ (@ex:cexp-bad-versions).
- $\mathcal{A}$ and $\mathcal{B}$ are conditionally independent given $\mathcal{G}$ when the product rule holds for conditional probabilities (@def:cexp-conditional-independence), or when $\mathcal{B}$ adds nothing to $\mathcal{G}$ for predicting $\mathcal{A}$ (@prop:cexp-ci-forms). The tosses of a coin with a uniform random bias are conditionally independent given the bias but not independent, and Laplace's rule gives $\frac{S_n + 1}{n + 2}$ for the next head (@prop:cexp-random-bias).
- A probability kernel (@def:cexp-kernel) that gives a version of $\mathbb{P}(X \in B \mid Y)$ for every $B$ at once is a regular conditional law (@def:cexp-regular). It exists for real $X$ (@thm:cexp-regular-exists), and it disintegrates expectations (@thm:cexp-disintegration). Its value at a single null point has no meaning, and limits of shrinking conditions depend on how they shrink (@prop:cexp-borel-kolmogorov).
- For a Gaussian vector, $\mathbb{E}[X \mid Y]$ is affine in $Y$ and the conditional law is Gaussian with a variance that does not depend on $Y$ (@prop:cexp-gaussian). The Kalman filter updates the conditional mean and variance of a hidden state with each new measurement (@prop:cexp-kalman, @eq:cexp-kalman, @alg:cexp-kalman).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{E}[X \mid \mathcal{G}]$ | the conditional expectation of $X$ given the σ-algebra $\mathcal{G}$ | @sec:cexp-partition |
| $\mathbb{E}[X \mid Z]$ | the conditional expectation given $\sigma(Z)$ | @sec:cexp-partition |
| $L^2(\mathcal{G})$ | the square integrable variables that are measurable for $\mathcal{G}$ | @sec:cexp-projection |
| $\mathbb{P}(A \mid \mathcal{G})$ | the conditional probability $\mathbb{E}[\mathbf{1}_A \mid \mathcal{G}]$ | @sec:cexp-probability |
| $\operatorname{Var}(X \mid \mathcal{G})$ | the conditional variance | @sec:cexp-properties |
| $\kappa(y, B)$ | a probability kernel, or a regular conditional law of $X$ given $Y = y$ | @sec:cexp-regular |
| $\mathbb{P}_Y$ | the law of $Y$ | @sec:cexp-regular |
| $m_k$, $p_k$ | the conditional mean and variance of the state in the Kalman filter | @sec:cexp-gaussian |
| $p_k^-$, $g_k$ | the variance before the measurement, and the gain of the Kalman filter at step $k$ | @sec:cexp-gaussian |
| $q$ | the variance of the state noise | @sec:cexp-gaussian |
| $r$ | the variance of the measurement noise | @sec:cexp-gaussian |
