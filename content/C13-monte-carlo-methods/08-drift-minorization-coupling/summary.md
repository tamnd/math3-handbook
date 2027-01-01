---
title: Summary
---

- A geometric drift condition $PV \le \gamma V + K$ makes the chain come back from far away (@def:drmc-geometric-drift). Powers $V^\theta$ satisfy it too (@prop:drmc-sqrt-drift).
- If the level set $\{V \le R\}$ with $R > 2K/(1 - \gamma)$ is small, then $P$ is a strict contraction in the weighted distance $\rho_\beta$ (@thm:drmc-harris-contraction). So there is a unique invariant law (@prop:drmc-invariant-exists), and the convergence is geometric (@cor:drmc-geometric, @cor:drmc-m-step).
- A drift to a small set does not give a rate, as a periodic chain shows. On a countable set, aperiodicity gives the minorization of an iterate (@prop:drmc-countable-geometric).
- Random walk Metropolis with bounded steps on a target with exponential tails is geometrically ergodic with $V = e^{s|x|}$ (@thm:drmc-rwm-geometric). A bounded weight makes the independence sampler uniformly ergodic (@prop:drmc-independence-uniform). Heavy tails exclude a geometric rate.
- If $|f| \le c(1 + V^\theta)$, the Poisson equation $g - Pg = f - \pi(f)$ has the solution $g = \sum_n P^n \bar f$ (@prop:drmc-poisson-solution).
- Martingale differences with averaged conditional variances tending to $\sigma^2$ and the conditional Lindeberg condition obey the central limit theorem (@thm:drmc-martingale-clt).
- For $|f| \le c(1 + V^{1/4})$ and $\mu(V) < \infty$, chain averages obey the central limit theorem with the variance $\sigma^2_\infty(f) = \pi(g^2 - (Pg)^2)$ (@thm:drmc-chain-clt).
- Batch means estimate $\sigma^2_\infty(f)$ from one run (@prop:drmc-batch-means, stated). Couplings give explicit bounds on $d_{TV}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V$, $\gamma$, $K$ | a drift function and its constants @eq:drmc-drift | @sec:drmc-drift |
| $b$ | the constant of the drift $PV \le \lambda V + b\mathbf{1}_F$ | @sec:drmc-countable |
| $\lVert \varphi \rVert_\beta$ | the weighted supremum norm | @sec:drmc-drift |
| $\rho_\beta$ | the weighted total variation distance | @sec:drmc-drift |
| $\bar\alpha$ | the contraction constant @eq:drmc-harris-constants | @sec:drmc-harris |
| $C_\pi$ | the constant $2 + \beta\pi(V)$ of the geometric bound | @sec:drmc-harris |
| $\bar f$ | the centred function $f - \pi(f)$ | @sec:drmc-poisson |
| $g$, $a$, $b$ | the step density, the tail rate and the step bound of random walk Metropolis | @sec:drmc-mh-geometric |
| $g$ | the solution of the Poisson equation, in Sections 8.6 to 8.8 | @sec:drmc-poisson |
| $v_k$ | the conditional variance of a martingale difference | @sec:drmc-martingale-clt |
| $\sigma^2_\infty(f)$ | the asymptotic variance of a chain average | @sec:drmc-chain-clt |
| $\hat\sigma^2_{BM}$, $b$, $a$ | the batch means estimator, the batch size and the number of batches, in Section 8.9 | @sec:drmc-batch-means |
