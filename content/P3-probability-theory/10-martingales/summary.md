---
title: Summary
---

- No rule for the stakes or the time to stop makes a fair game favourable, unless something is unbounded. The doubling strategy wins $1$ almost surely, but only with unbounded stakes.
- A martingale is an adapted integrable process with $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] = X_n$ (@def:mart-martingale). Sums, squares less the variance, products of factors of mean $1$ and conditional expectations of one variable give martingales (@prop:mart-examples). Convex functions give submartingales (@prop:mart-convex).
- A transform by a predictable process is a martingale (@thm:mart-transform), and so is a stopped martingale (@prop:mart-stopped).
- Optional stopping keeps the mean at bounded stopping times, and at unbounded ones when $\mathbb{E}[\tau] < \infty$ with bounded increments, or when $\tau < \infty$ almost surely and the stopped process is bounded (@thm:mart-optional-stopping). It gives the ruin probabilities and durations (@prop:mart-gambler-ruin) and the waiting time $\sum_j m^j$ of a word (@prop:mart-abracadabra).
- Wald's identities give $\mathbb{E}[S_\tau] = \mathbb{E}[\xi_1] \mathbb{E}[\tau]$ and $\mathbb{E}[S_\tau^2] = \sigma^2 \mathbb{E}[\tau]$ (@thm:mart-wald), and bounds for mean exit times (@prop:mart-exit-time).
- Each adapted integrable process is $X_0$ plus a martingale plus a predictable process (@thm:mart-doob-decomposition). Doob's maximal inequality (@thm:mart-doob-maximal) and $L^p$ inequality (@thm:mart-doob-lp) bound the maximum by the end point.
- A martingale with increments bounded by $c_k$ has Gaussian tails $e^{-s^2/(2 \sum c_k^2)}$, and so has each function of independent variables with bounded differences (@prop:mart-azuma).

## Symbols

| symbol | meaning |
| --- | --- |
| $(\mathcal{F}_n)$ | a filtration |
| $\mathcal{F}_\tau$ | the σ-algebra of the past at the stopping time $\tau$ |
| $(H \cdot X)_n$ | the martingale transform of $X$ by $H$ |
| $\tau \wedge n$, $\tau \vee \sigma$ | the minimum and the maximum |
| $X_\tau$, $X^\tau_n = X_{\tau \wedge n}$ | the value at $\tau$, and the stopped process |
| $\rho$ | the ratio $q/p$ in the gambler's ruin |
| $r_i$, $k_i$ | the ruin probability and the mean duration from $i$ |
| $A_n$, $\langle M \rangle_n$ | the compensator, and the predictable quadratic variation |
| $\bar X_n$ | the running maximum $\max_{k \le n} X_k$ |
