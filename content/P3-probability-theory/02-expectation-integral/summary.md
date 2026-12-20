---
title: Summary
---

- The expectation is the integral against the probability, $\mathbb{E}[X] = \int_\Omega X \, d\mathbb{P}$, so the theorems of N6 apply to it. A mean can be computed on the sample space or against the law, $\mathbb{E}[g(X)] = \int g \, d\mu_X$ (@thm:pexp-change-variables). The proof is the standard machine: indicators, simple functions, monotone limits, and the positive and negative parts.
- Markov's inequality bounds a tail by a mean, and with a function $\varphi$ it gives Chebyshev's inequality and the Chernoff bound. Jensen's and Hölder's inequalities hold for each probability. Lyapunov's inequality says that $(\mathbb{E}|X|^p)^{1/p}$ is nondecreasing in $p$ (@prop:pexp-lyapunov).
- The tail formula $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt$ holds for each $X \ge 0$, by Tonelli's theorem.
- Monotone convergence, Fatou's lemma and dominated convergence exchange limits and means. Monotone convergence gives Wald's identity for nonnegative terms, with no moment condition on $N$ (@prop:pexp-random-sum).
- The mass that escapes in the limit is $\lim_K \limsup_n \mathbb{E}[(X_n - K)^+]$ (@prop:pexp-escape). For the spikes $n \, \mathbf{1}\{U < 1/n\}$ it is $1$.
- A family is uniformly integrable when $\sup_i \mathbb{E}[|X_i| \mathbf{1}\{|X_i| > K\}] \to 0$ as $K \to \infty$. Equivalently, it is bounded in $L^1$ and uniformly absolutely continuous (@prop:pexp-ui-forms). A bound in $L^p$ for some $p > 1$, or one integrable dominating variable, is enough (@prop:pexp-bounded-lp-ui). The criterion of de la Vallée Poussin gives the exact condition with a function $G$ with $G(x)/x \to \infty$ (@thm:pexp-vallee-poussin).
- A simulation of tail means can test uniform integrability, but it cannot see a heavy tail.
- Vitali's theorem: if $X_n \to X$ in probability, then $X_n \to X$ in $L^1$ if and only if $(X_n)$ is uniformly integrable (@thm:pexp-vitali). Scheffé's lemma: for nonnegative variables, or for densities, convergence almost everywhere and of the means gives convergence in $L^1$, and for densities convergence in total variation (@prop:pexp-scheffe).
- The four modes of convergence form a diagram (@thm:pexp-modes): almost surely and in $L^p$ each give in probability, which gives in distribution. The spikes, the typewriter and the flip show that no other arrow holds. Convergence in probability gives almost sure convergence along a subsequence (@prop:pexp-subsequence), and it comes from the distance $\mathbb{E}[\min(|X - Y|, 1)]$ (@prop:pexp-metric-probability).
- A density $Z \ge 0$ with $\mathbb{E}[Z] = 1$ defines a new probability $\mathbb{Q}(A) = \mathbb{E}[Z \mathbf{1}_A]$, with $\mathbb{E}_\mathbb{Q}[Y] = \mathbb{E}[YZ]$ (@prop:pexp-change-law). Exponential tilting $Z = e^{\theta X}/M(\theta)$ moves the mean of $X$ to $M'(\theta)/M(\theta)$; Chapter 8 uses it for rare events.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{E}[X]$ | the expectation, the integral $\int_\Omega X \, d\mathbb{P}$ | @sec:pexp-two-ways |
| $\mathbf{1}_A$ | the indicator of the event $A$ | @sec:pexp-two-ways |
| $L^p$ | the random variables $X$ with $\mathbb{E}\lvert X \rvert^p < \infty$ | @sec:pexp-modes |
| $x^+$ | the positive part $\max(x, 0)$ | @sec:pexp-two-ways |
| $\mathbb{Q}$ | a probability with a density $Z$ with respect to $\mathbb{P}$ | @sec:pexp-change-measure |
| $d\mathbb{Q}/d\mathbb{P}$ | the density of $\mathbb{Q}$ with respect to $\mathbb{P}$ | @sec:pexp-change-measure |
| $\mathbb{E}_\mathbb{Q}$ | the expectation under $\mathbb{Q}$ | @sec:pexp-change-measure |
| $M(\theta)$ | the moment generating function $\mathbb{E}[e^{\theta X}]$ | @sec:pexp-change-measure |
