---
title: Summary
---

- The winter rain at Los Angeles fits a chain on $\{\text{dry}, \text{wet}\}$ with $a = 269/2148$ and $b = \frac12$, and its stationary wet fraction $269/1343$ is close to the record. The reflected walk on $\mathbb{N}$ is transient, null recurrent or positive recurrent as $p$ crosses $\frac12$ (@sec:cmc-opening).
- Hitting times and return times are stopping times, and the strong Markov property restarts the chain at them. A recurrent class is closed (@def:cmc-hitting-time, @def:cmc-return-time, @prop:cmc-recurrent-closed).
- The returns to a recurrent state cut the path into i.i.d. excursions, and the fraction of the time at $x$ tends to $1/m_x$ (@prop:cmc-excursions-iid, @eq:cmc-visit-fraction).
- The mean number of visits to $y$ in an excursion from $x$ is an invariant measure, and for a recurrent chain it is the only one up to a factor. A transient chain can have several (@thm:cmc-invariant-measure, @prop:cmc-transient-invariant).
- An irreducible chain has a stationary law if and only if it is positive recurrent, and then $\pi(x) = 1/m_x$. The simple random walk on $\mathbb{Z}$ is null recurrent (@thm:cmc-positive-recurrence, @eq:cmc-kac, @prop:cmc-srw-null).
- For a positive recurrent chain, time averages of $\pi$-integrable functions tend to $\pi(f)$ from each start. Otherwise each state gets the fraction $0$ of the time (@thm:cmc-ergodic, @prop:cmc-null-fraction).
- An aperiodic positive recurrent chain converges to $\pi$ in total variation, by coupling. A chain of period $d$ cycles through $d$ classes, and $P^{nd+j}$ converges on each of them (@thm:cmc-convergence, @prop:cmc-cyclic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S$ | a countable state space | @sec:cmc-opening |
| $P$, $P^n(x, y)$ | the transition matrix and its $n$-step entries | @sec:cmc-opening |
| $a$, $b$ | the probabilities of the steps from dry to wet and from wet to dry | @sec:cmc-opening |
| $\mathbb{P}_x$, $\mathbb{E}_x$ | the law of the chain from $x$ and its expectation | @sec:cmc-hitting |
| $\mathbb{P}_\mu$ | the law of the chain with the initial law $\mu$ | @sec:cmc-hitting |
| $\theta_n$ | the shift by $n$ steps of a path | @sec:cmc-hitting |
| $\tau_A$, $\tau_x$ | the first time in $A$, and the first time at $x$ | @sec:cmc-hitting |
| $\tau_x^+$, $\tau_x^{(k)}$ | the first return time to $x$, and the time of the $k$-th return | @sec:cmc-hitting |
| $m_x$ | the mean return time $\mathbb{E}_x[\tau_x^+]$ | @sec:cmc-hitting |
| $E_k$, $L_k$ | the $k$-th excursion from $x$ and its length | @sec:cmc-excursions |
| $V_x(n)$ | the number of visits to $x$ before the time $n$ | @sec:cmc-excursions |
| $\lambda$ | an invariant measure, and $1 - a - b$ in @ex:cmc-rain-forecast | @sec:cmc-invariant |
| $\mu_x$ | the excursion measure, the mean visits in an excursion from $x$ | @sec:cmc-invariant |
| $\pi$, $\pi(f)$ | the stationary law, and the mean of $f$ under it | @sec:cmc-positive |
| $p_k$, $q_k$, $w_k$ | the rates of a birth and death chain and its invariant measure | @sec:cmc-positive |
| $\tilde P$ | the product chain of two copies of $P$ | @sec:cmc-convergence |
| $d_{TV}$ | the total variation distance | @sec:cmc-convergence |
| $d$, $C_r$ | the period and the cyclic classes | @sec:cmc-convergence |
