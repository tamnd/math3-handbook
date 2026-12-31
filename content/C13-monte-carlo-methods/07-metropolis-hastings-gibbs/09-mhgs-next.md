---
title: What comes next
---

This chapter built chains that leave a given law $\pi$ invariant. The Metropolis-Hastings kernel is reversible for every proposal (@thm:mhgs-detailed-balance). Gibbs samplers, data augmentation and slice samplers are compositions or mixtures of reversible kernels with the invariant law $\pi$. For a $\pi$-irreducible and aperiodic Metropolis-Hastings chain, @sec:mhgs-proposals combined Tierney's theorem with @thm:gssc-orey to get $P^n(x, \cdot) \to \pi$ in total variation for every $x$.

These results say that the chain is correct. They do not say when to stop it. The independence samplers of @sec:mhgs-proposals show the gap. Both chains below are $\pi$-invariant, irreducible and aperiodic, and both converge. Over $5000$ steps, one of them gives a good estimate and the other does not.

::: figure fig:mhgs-trace {fig=c13-mhgs-trace width=0.95 panels=2}
The first $5000$ steps of two independence samplers for $\pi(x) = x e^{-x}$ from $x = 1$, with exponential proposals of the rates $\beta = 1/2$ (a) and $\beta = 2$ (b). The dashed line is the mean $2$ of $\pi$. Path (a) moves at about three steps out of four. Path (b) has long flat stretches, where it sits at a point in the tail.
:::

Three questions remain, and Chapter 8 answers them for chains on general spaces.

1. How fast does $P^n(x, \cdot)$ approach $\pi$? Geometric ergodicity asks for a geometric rate, and drift conditions of Foster-Lyapunov type prove it. For the independence sampler with $\beta = 1/2$, the bound $q \ge (e/4) \pi$ and @exr:gssc-independence-doeblin give it at once. For $\beta = 2$, $q / \pi \to 0$ in the tail, and no such bound exists.
2. Do the averages satisfy a central limit theorem, and with which variance? For finite chains, @lem:mhgs-variance-formula gave the variance. In general it needs moments of return times or a drift condition.
3. How do we estimate the error from one path? Batch means, as used in this chapter, and spectral estimators of the asymptotic variance need the central limit theorem to be valid.

After Chapter 8, Chapter 9 uses the gradient of $\log \pi$ to build better proposals.

::: check chk:mhgs-next

1. Why does the chain with $\beta = 2$ in @fig:mhgs-trace converge in total variation, although its estimates are poor?
:::
