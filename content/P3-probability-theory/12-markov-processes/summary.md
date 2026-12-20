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

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(x, A)$ | a Markov kernel, the probability to go from $x$ into $A$ | @sec:mkv-kernels |
| $Pf$ | the function $x \mapsto \int f(y) \, P(x, dy)$ | @sec:mkv-kernels |
| $\mu P$ | the law $B \mapsto \int P(x, B) \, \mu(dx)$ | @sec:mkv-kernels |
| $PQ$ | the composition of two kernels | @sec:mkv-kernels |
| $\mathcal{N}(ax, 1)$ | the kernel of the AR(1) chain | @sec:mkv-kernels |
| $\mathbb{P}_\mu$ | the law of the canonical chain with the initial law $\mu$ | @sec:mkv-canonical |
| $\mathbb{P}_x$ | the law of the canonical chain that starts at $x$ | @sec:mkv-canonical |
| $\mathbb{E}_x$ | the expectation under $\mathbb{P}_x$ | @sec:mkv-canonical |
| $\theta_n$ | the shift by $n$ steps of a path | @sec:mkv-canonical |
| $\mathcal{F}_\tau$ | the σ-algebra of the events before a stopping time $\tau$ | @sec:mkv-strong-markov |
| $T_y$, $H_A$ | the first visit to $y$ after time $0$, and the first time in $A$ | @sec:mkv-strong-markov |
| $N_t$, $T_n$, $G_n$ | the count, the arrival times and the gaps of a Poisson process | @sec:mkv-poisson |
| $\lambda$ | the rate of a Poisson process, or the arrival rate of a queue | @sec:mkv-poisson |
| $A_t$ | the age at the time $t$ | @sec:mkv-poisson-operations |
| $R_t$ | the residual time at the time $t$ | @sec:mkv-poisson-operations |
| $L_t$ | the gap that covers $t$ | @sec:mkv-poisson-operations |
| $Q$ | a Q-matrix | @sec:mkv-continuous-time |
| $q(x, y)$, $q(x)$ | the rate of a jump from $x$ to $y$, and the rate out of $x$ | @sec:mkv-continuous-time |
| $\Pi$, $Y_n$, $S_n$, $J_n$ | the jump matrix, the jump chain, the holding times and the jump times | @sec:mkv-continuous-time |
| $e^{tQ}$ | the transition matrix $P(t)$ of a chain in continuous time | @sec:mkv-continuous-time |
| $\pi$ | a stationary law | @sec:mkv-kernels |
| $\Pi_\infty$ | the matrix whose rows equal a stationary law $\pi$ | @sec:mkv-continuous-time |
| $\lambda_k$, $\mu_k$ | the birth and death rates | @sec:mkv-continuous-time |
| $\mu$, $\rho$ | the service rate and the load $\lambda / \mu$ of a queue | @sec:mkv-queue |
| $L$, $W$ | the mean number in the system and the mean time in the system | @sec:mkv-queue |
