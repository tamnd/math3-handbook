---
title: Summary
---

- Tanaka's equation $dX_t = \operatorname{sgn}(X_t) \, dB_t$ from $0$ has a solution built backwards: take a Brownian motion $X$ and $B = \int \operatorname{sgn}(X) \, dX$ (@eq:wsol-tanaka). On a grid path with seed $2027$, $B_1 = -0.3821$ (@ex:wsol-tanaka-path).
- A weak solution is a space, a Brownian motion $B$ and an adapted $X$ with $X_t = X_0 + \int b(X) \, ds + \int \sigma(X) \, dB$ (@def:wsol-weak-solution). Uniqueness in law compares the laws of solutions on any spaces (@def:wsol-uniqueness-in-law). For $dX_t = \mathbf{1}_{\{X_t \ne 0\}} \, dB_t$ both fail (@ex:wsol-indicator).
- Being a solution is a property of the law of $(X, B)$ (@lem:wsol-law). Weak existence and pathwise uniqueness give a strong solution $X = F(B)$ and uniqueness in law (@thm:wsol-yamada-watanabe).
- $\mathbb{P}$ solves the martingale problem if $M^f_t = f(X_t) - f(X_0) - \int_0^t \mathcal{L} f(X_s) \, ds$ is a martingale for all $f \in C_c^\infty$ (@def:wsol-martingale-problem). Its solutions are the laws of weak solutions (@thm:wsol-equivalence).
- For bounded continuous $b$ and $\sigma$ with $a$ uniformly elliptic, the laws of the scheme are tight and their limits solve the martingale problem (@thm:wsol-existence). On a test equation $\mathbb{E} X_1^2$ settles near $2.88$ (@ex:wsol-scheme-law).
- Bounded solutions of $\partial_t u = \mathcal{L} u$ give $\mathbb{E}[f(X_t) \mid \mathcal{C}_s] = u_f(t - s, X_s)$ and uniqueness (@thm:wsol-uniqueness). For continuous uniformly elliptic $a$ and bounded Borel $b$ the problem is well posed (@thm:wsol-stroock-varadhan).
- A well-posed problem gives a strong Markov family: $\mathbb{P}_x(\tau < \infty, \, \theta_\tau X \in A \mid \mathcal{C}_\tau) = \mathbb{P}_{X_\tau}(A)$ on $\{\tau < \infty\}$ (@thm:wsol-strong-markov).
- Tanaka's equation has weak solutions and uniqueness in law, but $-X$ solves it with the same $B$, so pathwise uniqueness fails (@prop:wsol-tanaka). On $20000$ paths, $B_1$ has the variance $1.0003$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C^d$ | the space $C([0, \infty), \mathbb{R}^d)$ of continuous paths, with the coordinate process $X$ | @sec:wsol-weak |
| $\mathbb{W}$ | the Wiener measure, the law of a Brownian motion from $0$ on $C^m$ | @sec:wsol-weak |
| $\mathcal{L}$ | the generator $\sum_i b_i \partial_i + \frac12 \sum_{i, j} a_{ij} \partial_{ij}$ | @sec:wsol-martingale-problem |
| $M^f$ | the process $f(X_t) - f(X_0) - \int_0^t \mathcal{L} f(X_s) \, ds$ | @sec:wsol-martingale-problem |
| $\mathbb{P}_x$ | the law of the diffusion with the start $x$ | @sec:wsol-martingale-problem |
| $\theta_\tau X$ | the path $t \mapsto X_{\tau + t}$ after a stopping time $\tau$ | @sec:wsol-strong-markov |
