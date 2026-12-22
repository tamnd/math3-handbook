---
title: Summary
---

- A renewal process has i.i.d. positive gaps with the mean $\mu$. Its count satisfies $N_t / t \to 1/\mu$ almost surely, and the renewal function $U(t) = \mathbb{E}[N_t]$ is finite (@def:renw-process, @prop:renw-finite).
- Wald's identity at the first renewal after $t$ ties the mean count to the mean wait: $U(t) = \frac t\mu - 1 + \frac{\mathbb{E}[R_t]}{\mu}$ (@eq:renw-count-residual). It gives $U(t)/t \to 1/\mu$ (@thm:renw-elementary).
- Conditioning on the first gap gives a renewal equation. Its only locally bounded solution is $Z(t) = \mathbb{E}[\sum_{n \le N_t} z(t - S_n)]$ (@prop:renw-equation).
- Far from the start a window of length $h$ holds $h/\mu$ renewals on average, for non-arithmetic laws (@thm:renw-blackwell).
- If the law is non-arithmetic and $z$ is directly Riemann integrable, the solution tends to $\frac1\mu \int_0^\infty z(s) \, ds$ (@thm:renw-key).
- For a non-arithmetic law the gap that covers a late time $t$ has the size-biased law in the limit, and $t$ lies uniformly in it. The mean residual life tends to $\mathbb{E}[X^2]/(2\mu)$ (@prop:renw-age-limit).
- A long-run reward per unit of time is the mean reward of one cycle over the mean length of one cycle (@thm:renw-reward, @prop:renw-regenerative).
- In a queue that empties again and again, $L = \lambda W$ for any order of service (@thm:renw-little). In the M/G/1 queue $L = \rho + \frac{\lambda^2 \mathbb{E}[B^2]}{2(1 - \rho)}$, so irregular services make a longer line (@prop:renw-pollaczek-khinchine).
- For a chain the sums over excursions are i.i.d., and this gives a central limit theorem. Its variance is the mean square of one block sum over the mean return time (@thm:renw-chain-clt). For two states it is $\pi_0 \pi_1 \frac{1 + \lambda}{1 - \lambda}$ (@eq:renw-two-state-variance).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu$ | the mean gap | @sec:renw-process |
| $S_n$ | the renewal times | @sec:renw-process |
| $N_t$ | the number of renewals up to $t$ | @sec:renw-process |
| $U(t)$ | the renewal function $\mathbb{E}[N_t]$ | @sec:renw-process |
| $u_n$ | the probability that $n$ is a renewal time | @sec:renw-key |
| $A_t, R_t$ | the age and the residual life at the time $t$ | @sec:renw-age |
| $L_t$ | the length of the gap that covers $t$ | @sec:renw-age |
| $Q_t$ | a regenerative process, or the number in a system | @sec:renw-reward |
| $L, W$ | the mean number in a system, and the mean time in it | @sec:renw-queues |
| $\lambda, \rho$ | the arrival rate and the load of a queue | @sec:renw-queues |
