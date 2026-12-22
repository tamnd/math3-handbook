---
title: Summary
---

- The winter rain at Los Angeles fits a chain on $\{\text{dry}, \text{wet}\}$ with $a = 269/2148$ and $b = \frac12$, fitted to the record. Its stationary wet fraction $269/1343$ is close to the record by the fit, and the dry spells of the record are typical for the model. The reflected walk on $\mathbb{N}$ is transient, null recurrent or positive recurrent as $p$ crosses $\frac12$ (@sec:cmc-opening).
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
| $P$ | the transition matrix of a chain on $S$ | @sec:cmc-opening |
| $P^n(x, y)$ | the $n$-step transition probability from $x$ to $y$ | @sec:cmc-opening |
| $a$ | the probability of a step from dry to wet | @sec:cmc-opening |
| $b$ | the probability of a step from wet to dry | @sec:cmc-opening |
| $\mathbb{P}_x$ | the law of the canonical chain that starts at $x$ | @sec:cmc-hitting |
| $\mathbb{E}_x$ | the expectation under $\mathbb{P}_x$ | @sec:cmc-hitting |
| $\mathbb{P}_\mu$ | the law of the canonical chain with the initial law $\mu$ | @sec:cmc-hitting |
| $\theta_n$ | the shift by $n$ steps of a path | @sec:cmc-hitting |
| $\tau_A$ | the hitting time of a set $A$ | @sec:cmc-hitting |
| $\tau_x^+$ | the first return time to $x$ | @sec:cmc-hitting |
| $\tau_x^{(k)}$ | the time of the $k$-th return to $x$ | @sec:cmc-hitting |
| $m_x$ | the mean return time to $x$ | @sec:cmc-hitting |
| $E_k$ | the $k$-th excursion from a state | @sec:cmc-excursions |
| $L_k$ | the length of the $k$-th excursion | @sec:cmc-excursions |
| $V_x(n)$ | the number of visits to $x$ before the time $n$ | @sec:cmc-excursions |
| $\lambda$ | an invariant measure of a chain | @sec:cmc-invariant |
| $\mu_x$ | the excursion measure, the mean number of visits in an excursion from $x$ | @sec:cmc-invariant |
| $\pi$ | a stationary law | @sec:cmc-positive |
| $\pi(f)$ | the mean of $f$ under the stationary law | @sec:cmc-ergodic |
| $p_k$ | the probability of a step up from $k$ in a birth and death chain | @sec:cmc-positive |
| $q_k$ | the probability of a step down from $k$ in a birth and death chain | @sec:cmc-positive |
| $w_k$ | the invariant measure of a birth and death chain | @sec:cmc-positive |
| $\tilde P$ | the product chain of two copies of $P$ | @sec:cmc-convergence |
| $d_{TV}(\mu, \nu)$ | the total variation distance | @sec:cmc-convergence |
| $d$ | the period of a chain | @sec:cmc-convergence |
| $C_r$ | a cyclic class of a chain of period $d$ | @sec:cmc-convergence |
