---
title: Summary
---

- A chain in continuous time on a countable set is built from its jump chain and exponential clocks. At the explosion time $\zeta$ the minimal chain leaves the state space, so its transition matrices can have row sums below $1$ (@def:ctq-explosion-time, @def:ctq-minimal-chain, @lem:ctq-markov).
- The chain explodes exactly when the mean holding times along the jump chain have a finite sum. Bounded rates, a recurrent jump chain or a function with a drift of at most $cV$ exclude this (@thm:ctq-explosion, @prop:ctq-nonexplosion, @exr:ctq-explosion-drift).
- The matrices $P_t$ are the minimal nonnegative solution of the backward equation, by the first jump, and of the forward equation, by the last jump. Without explosion they are the only solution with row sums at most $1$ (@thm:ctq-backward, @prop:ctq-forward, @prop:ctq-uniqueness).
- For bounded rates $P_t$ is a Poisson mixture of the powers of one stochastic matrix, which is a stable way to compute it (@prop:ctq-uniformization).
- Recurrence depends on the jump chain only. A non-explosive irreducible chain is positive recurrent exactly when $\pi Q = 0$ has a solution that is a law, and then $\pi(x) = 1/(q(x) m_x)$. For an explosive chain such a law proves nothing (@prop:ctq-recurrence, @thm:ctq-invariant, @ex:ctq-false-law).
- For a positive recurrent chain, fractions of time tend to $\pi(x)$, jumps from $x$ to $y$ come at the rate $\pi(x) q(x, y)$, and the law at $t$ tends to $\pi$. No aperiodicity is needed (@thm:ctq-ergodic).
- The M/M/c queue has a stationary law for $\rho < 1$. Erlang's formula gives the fraction of customers who wait, $\frac49$ for the help desk of Section 6.1 (@prop:ctq-mmc, @prop:ctq-erlang-c).
- The reversed stationary chain is a chain with the rates $\pi(y) q(y, x) / \pi(x)$. So the departures of a stationary M/M/c queue are a Poisson process, and those up to $t$ are independent of the number at $t$ (@prop:ctq-reversal, @thm:ctq-burke).
- In an open Jackson network in which each station can serve its traffic, the stationary law is a product of the laws of M/M/c queues (@prop:ctq-jackson).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q(x, y)$, $q(x)$ | the rate of jumps from $x$ to $y$, and the rate of leaving $x$ | @sec:ctq-construction |
| $\Pi$, $Y_n$ | the jump matrix and the jump chain | @sec:ctq-construction |
| $S_n$, $J_n$ | the holding times and the jump times | @sec:ctq-construction |
| $\zeta$ | the explosion time | @sec:ctq-explosion-time |
| $\partial$ | the point outside $S$ where the minimal chain is after $\zeta$ | @sec:ctq-explosion-time |
| $P_t$ | the transition matrix of the minimal chain at the time $t$ | @sec:ctq-explosion-time |
| $R$ | the sum of the mean holding times along the jump chain; in Section 6.8 the routing matrix | @sec:ctq-explosion |
| $N_t$ | the Yule process | @sec:ctq-markov |
| $\theta$, $K$ | a bound on the rates, and the matrix $I + Q/\theta$ | @sec:ctq-uniformization |
| $H_x$, $m_x$ | the first return time to $x$ and its mean | @sec:ctq-return |
| $\lambda_x$ | the mean times spent in each state before the return to $x$ | @sec:ctq-return |
| $N_T(A)$ | the number of jumps of the kind $A$ up to $T$ | @sec:ctq-ergodic |
| $\lambda$, $\mu$, $c$ | the arrival rate, the service rate and the number of servers | @sec:ctq-mmc |
| $a$, $\rho$ | the offered load $\lambda/\mu$ and the load $a/c$ of a server | @sec:ctq-mmc |
| $C(c, a)$ | Erlang's probability of waiting | @sec:ctq-erlang |
| $B_k$ | the numbers in the recursion for $C(c, a)$ | @sec:ctq-erlang |
| $\hat Q$, $\hat X$ | the reversed Q-matrix and the reversed chain | @sec:ctq-reversal |
| $D_t$ | the number of departures up to $t$ | @sec:ctq-burke |
| $\alpha_i$, $r_{ij}$ | the outside rate and the routing probabilities of a network | @sec:ctq-jackson |
| $\lambda_i$ | the total rate through station $i$ | @sec:ctq-jackson |
