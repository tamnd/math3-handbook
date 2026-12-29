---
title: What comes next
---

This chapter assumed two things: that we can draw independent samples from $\pi$, and that we accept the constant $\sigma$. The rest of the volume removes these assumptions one at a time.

- Chapter 2 makes the samples. It turns random bits into uniform numbers, and uniform numbers into samples from the normal, gamma and other laws.
- Chapter 3 makes $\sigma$ smaller with the same samples: antithetic pairs, control variates, stratification and conditioning. Stratification reaches the rate $n^{-1/2 - 1/d}$ of @sec:mcin-randomized on Lipschitz functions.
- Chapter 4 changes the law of the samples. Importance sampling turns the rare event $\mathbb{P}(Z > 5)$ of @sec:mcin-cost into a computation with a few thousand samples.
- Chapter 5 replaces random points by points that spread out evenly. For smooth integrands the error falls faster than $n^{-1/2}$.
- Chapter 6 drops independence. When $\pi$ is known only up to a constant, a Markov chain with the invariant law $\pi$ gives the samples, and the chapters after it prove a law of large numbers and a central limit theorem for chain averages.

The tools of this chapter return in each of them: the work-normalized variance compares methods, the interval of @thm:mcin-clt-interval gives error bars, and a stopping rule decides the length of a run.

::: check chk:mcin-next

1. Which assumption of this chapter does Chapter 6 drop?
2. Which tool of this chapter decides between two variance reduction methods with different costs?
:::
