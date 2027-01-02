---
title: Summary
---

- The Metropolis chain proposes a move with a symmetric matrix and accepts it with the chance $\min(1, \pi(y)/\pi(x))$. It is reversible for $\pi$ (@def:mcmc-metropolis).
- Glauber dynamics picks a uniform site and draws its value from the target law given the other sites. It is reversible for the target law (@def:mcmc-glauber, @prop:mcmc-glauber-reversible). For proper colourings with $q \ge \Delta + 2$ colours it is irreducible (@prop:mcmc-colouring-irreducible).
- Path coupling: if one step from each pair of neighbouring states shrinks the mean path distance by the factor $1 - \alpha$, then $d(t) \le D(1 - \alpha)^t$ and $t_{\mathrm{mix}}(\varepsilon) \le \lceil \ln(D/\varepsilon)/\alpha \rceil$ (@thm:mcmc-path-coupling).
- Glauber dynamics for proper $q$-colourings with $q > 2\Delta$ has $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{q - \Delta}{q - 2\Delta} \, n \ln(n/\varepsilon) \rceil$ (@thm:mcmc-colourings).
- Glauber dynamics for the hardcore model with $\lambda < 1/(\Delta - 1)$ has $t_{\mathrm{mix}}(\varepsilon) \le \lceil \frac{(1 + \lambda) n}{1 - (\Delta - 1)\lambda} \ln(n/\varepsilon) \rceil$ (@prop:mcmc-hardcore-fast).
- On $K_{n, n}$ the independent sets on one side form a bottleneck, and for each fixed $\lambda > 0$ the mixing time grows at least as $(1 + \lambda)^n$ (@prop:mcmc-bipartite-bottleneck).
- Coupling from the past runs one random map from further and further in the past. It is a Las Vegas algorithm, and when it stops its output has the law $\pi$ exactly (@alg:mcmc-cftp, @thm:mcmc-cftp).
- For a monotone random map it is enough to follow the top state and the bottom state (@def:mcmc-monotone-coupling, @prop:mcmc-monotone). The heat bath for the Ising model is monotone (@prop:mcmc-ising-monotone).
- As of 2026-12-31, for the hardcore model on graphs of the largest degree $\Delta \ge 3$, the uniqueness threshold $\lambda_c(\Delta)$ separates fast sampling from hardness (@sec:mcmc-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_v(x)$ | the set of the colours that no neighbour of $v$ has in the colouring $x$ | @sec:mcmc-rules |
| $Z(\lambda)$ | the partition function of the hardcore model, the sum of $\lambda^{\lvert J \rvert}$ over the independent sets $J$ | @sec:mcmc-rules |
| $\rho(x, y)$ | the path metric of a graph $H$, the length of a shortest path from $x$ to $y$ in $H$ | @sec:mcmc-path-coupling |
| $F^{0}_{-T}$ | the composition $f_{-1} \circ f_{-2} \circ \cdots \circ f_{-T}$ of the random maps of the times $-1, \dots, -T$ | @sec:mcmc-cftp |
| $\sigma \preceq \tau$ | the order of the states of a monotone chain; for spins, $\sigma_v \le \tau_v$ at each site $v$ | @sec:mcmc-cftp |
| $\hat{0}$ | the least state of a monotone chain; $\hat{1}$ is the greatest state | @sec:mcmc-cftp |
| $\lambda_c(\Delta)$ | the uniqueness threshold $(\Delta - 1)^{\Delta - 1}/(\Delta - 2)^{\Delta}$ of the hardcore model for the largest degree $\Delta$ | @sec:mcmc-known |
