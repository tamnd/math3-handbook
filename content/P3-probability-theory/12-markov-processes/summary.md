---
title: Summary
---

- A Markov kernel gives a law $P(x, \cdot)$ for each state $x$. Kernels act on functions and on laws, and they compose (@def:mkv-kernel, @prop:mkv-kernel-compose).
- An initial law and a kernel define the law of the chain on the paths (@thm:mkv-ionescu-tulcea). Given $\mathcal{F}_n$, the path from time $n$ on has the law $\mathbb{P}_{X_n}$ (@eq:mkv-simple-markov), and the same holds at stopping times (@thm:mkv-strong-markov).
- $f(X_n)$ minus the sum of its drifts $(Pf - f)(X_k)$ is a martingale, and harmonic functions give hitting probabilities (@prop:mkv-chain-martingale, @prop:mkv-harmonic-hitting).
- Exponential gaps give a Poisson process, with independent Poisson increments (@thm:mkv-poisson-increments). Given $N_t = n$ the arrivals are sorted uniform points (@prop:mkv-order-statistics).
- Thinning gives independent Poisson processes, and merging adds the rates (@thm:mkv-thinning, @prop:mkv-superposition). The gap that covers a fixed time is biased toward long gaps (@prop:mkv-inspection).
- A Q-matrix defines a chain in continuous time by a jump chain and exponential holding times (@def:mkv-continuous-chain). On a finite set $P(t) = e^{tQ}$, with the forward and backward equations (@thm:mkv-matrix-exponential, @prop:mkv-forward-backward).
- A law is stationary for a birth and death chain exactly when it satisfies detailed balance (@prop:mkv-birth-death-stationary). The M/M/1 queue with $\rho < 1$ has the law $(1 - \rho) \rho^k$ (@thm:mkv-mm1), and Little's law gives $W = 1 / (\mu - \lambda)$ (@prop:mkv-little).

## Symbols

| symbol | meaning |
| --- | --- |
| $P(x, A)$, $Pf$, $\mu P$, $PQ$ | a kernel, its action on a function and on a law, and a composition |
| $\mathcal{N}(ax, 1)$ | the kernel of the AR(1) chain |
| $\mathbb{P}_\mu$, $\mathbb{P}_x$, $\mathbb{E}_x$ | the law of the canonical chain from $\mu$ or from $x$, and its mean |
| $\theta_n$ | the shift by $n$ steps of a path |
| $\mathcal{F}_\tau$ | the σ-algebra of the events before a stopping time $\tau$ |
| $T_y$, $H_A$ | the first visit to $y$ after time $0$, and the first time in $A$ |
| $N_t$, $T_n$, $G_n$ | the count, the arrival times and the gaps of a Poisson process |
| $\lambda$ | the rate of a Poisson process, or the arrival rate of a queue |
| $A_t$, $R_t$, $L_t$ | the age, the residual time and the gap that covers $t$ |
| $Q$, $q(x, y)$, $q(x)$ | a Q-matrix, its rates, and the rate out of $x$ |
| $\Pi$, $Y_n$, $S_n$, $J_n$ | the jump matrix, the jump chain, the holding times and the jump times |
| $P(t) = e^{tQ}$ | the transition matrices in continuous time |
| $\pi$, $\Pi_\infty$ | a stationary law, and the matrix whose rows equal $\pi$ |
| $\lambda_k$, $\mu_k$ | the birth and death rates |
| $\mu$, $\rho$ | the service rate and the load $\lambda / \mu$ of a queue |
| $L$, $W$ | the mean number in the system and the mean time in the system |
