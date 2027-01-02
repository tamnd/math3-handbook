---
title: Summary
---

- The Metropolis-Hastings kernel proposes $y$ from $q(x, \cdot)$ and accepts it with the probability $\alpha(x, y)$, which needs $\pi$ only up to a constant. It is reversible with respect to $\pi$ for every proposal (@thm:mhgs-detailed-balance).
- Random walk Metropolis with a step density bounded below near $0$ is irreducible and aperiodic, and compact sets are small (@prop:mhgs-rwm-irreducible). The independence sampler accepts with $\min(1, w(y)/w(x))$ (@prop:mhgs-independence-form); a bounded weight gives Doeblin's condition, and an unbounded one gives long stays.
- A Gibbs kernel draws one coordinate from its conditional law. Each one is reversible, the systematic scan leaves $\pi$ invariant, and the random scan is reversible (@prop:mhgs-gibbs-invariant).
- The data augmentation kernel is reversible and positive, so its autocovariances are nonnegative (@thm:mhgs-two-block). For the bivariate normal the asymptotic variance is $(1 + \rho^2)/(1 - \rho^2)$.
- The slice sampler is data augmentation with the uniform law under the graph (@prop:mhgs-slice-invariant). Stepping out and shrinkage replace the exact uniform draw on the slice.
- If $P \succeq Q$ in the Peskun order, then $P$ has the smaller asymptotic variance (@thm:mhgs-peskun), and the Metropolis rule is the largest acceptance rule (@prop:mhgs-metropolis-optimal).
- On $\mathcal{N}(0, I_d)$ with the step $\ell/\sqrt{d}$, the acceptance rate tends to $2\Phi(-\ell/2)$ (@prop:mhgs-gaussian-acceptance), and the best rate in the diffusion limit is $0.234$ (@thm:mhgs-optimal-scaling, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q(x, y)$ | the proposal density | @sec:mhgs-kernel |
| $\alpha(x, y)$ | the acceptance probability @eq:mhgs-alpha | @sec:mhgs-kernel |
| $r(x)$ | the rejection probability, the mass of $P(x, \cdot)$ at $x$ | @sec:mhgs-kernel |
| $K_i$ | the Gibbs kernel of the coordinate $i$ | @sec:mhgs-gibbs |
| $S(u)$ | the slice $\{f > u\}$ | @sec:mhgs-slice |
| $P \succeq Q$ | the Peskun order | @sec:mhgs-peskun |
| $\sigma^2(f, P)$ | the asymptotic variance of $f$ for the chain $P$ | @sec:mhgs-peskun |
| $\ell$ | the scaled step of random walk Metropolis | @sec:mhgs-scaling |
