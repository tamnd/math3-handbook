---
title: Random sequences in use
---

The extension theorem and the Ionescu-Tulcea theorem build the main random sequences of this volume. We list them, and then look at one more kind.

*Independent sequences.* For laws $\nu_t$ on a Polish space, @cor:kext-existence gives independent $X_t$ with these laws, for any index set. On $\mathbb{R}^{\mathbb{N}}$ with the product law, the 0-1 laws of Kolmogorov and of Hewitt and Savage hold (@thm:indep-kolmogorov-01, @thm:indep-hewitt-savage).

*Gaussian processes.* Each mean $m$ and each positive semidefinite $K$ give a Gaussian process. The covariance $\min(s, t)$ gives the finite-dimensional distributions of Brownian motion, and $e^{-\lvert s - t \rvert}$ those of the stationary Ornstein-Uhlenbeck process. Chapter 9 studies these processes.

*Markov chains.* A kernel and an initial law give a chain, by @thm:kext-ionescu-tulcea. Chapter 2 starts here.

## Exchangeable sequences

A sequence $(X_n)_{n \ge 1}$ with values in a Polish space $S$ is exchangeable when $(X_{\sigma(1)}, \ldots, X_{\sigma(n)})$ has the law of $(X_1, \ldots, X_n)$ for each $n$ and each permutation $\sigma$ of $\{1, \ldots, n\}$. In the terms of @sec:kext-projective, the laws $\nu_{1 \ldots n}$ do not change when we permute the coordinates. Sequences of independent terms with one law are exchangeable. So are mixtures of them: draw a law $\lambda$ at random, and then terms that are independent with the law $\lambda$.

Pólya's urn of @ex:kext-polya-kernels is such a mixture. Its draws are exchangeable, since a sequence of $n$ draws with $k$ red has the probability $k! \, (n - k)! / (n + 1)!$ in each order. They are not independent: the first two draws are both red with the probability $\frac13$, not $\frac14$. By P3, @eq:mconv-beta-binomial, the fraction of red balls tends to a uniform limit $\Theta$. Given $\Theta = \theta$, the draws are independent coins with the probability $\theta$ of red (@eq:mconv-mixture). @fig:kext-exchangeable shows the fraction for ten runs and the law of its limit.

::: figure fig:kext-exchangeable {fig=p4-kext-exchangeable width=1.0 panels=2}
Simulated runs of Pólya's urn from one red and one black ball, from numpy seed $5$. (a) The fraction of red balls over $2000$ draws for ten runs, each settling at its own random limit. (b) A histogram of the fraction after $2000$ draws in $5000$ runs, with the uniform density.
:::

The Go function `PolyaFraction` runs the urn, and `KSUniform` computes the Kolmogorov distance $\sup_x \lvert F_n(x) - x \rvert$ of an empirical distribution function $F_n$ from the uniform law. In $10^4$ runs of $10^5$ draws with seed $1$, the first five fractions are $0.1253$, $0.5438$, $0.0893$, $0.6746$ and $0.4954$. The Kolmogorov distance of the $10^4$ fractions from the uniform law is $0.0057$.

De Finetti's theorem says that each exchangeable sequence is such a mixture. P3 sketched the proof for values in $\{0, 1\}$ (@prop:mconv-de-finetti). Here is the form for Polish spaces. For each $\omega$, let $\Lambda_\omega$ be a law on $S$, and write $\Lambda(B)$ for the random variable $\omega \mapsto \Lambda_\omega(B)$.

::: proposition prop:kext-de-finetti (De Finetti's theorem)
Let $(X_n)_{n \ge 1}$ be an exchangeable sequence with values in a Polish space $S$, and let $\mathcal{E}_X$ be its exchangeable σ-algebra, defined as in @def:indep-exchangeable. Then there is a family $(\Lambda_\omega)$ of laws on $S$, with $\Lambda(B)$ measurable for $\mathcal{E}_X$ for each Borel $B$, such that for each $n$ and all Borel sets $B_1, \ldots, B_n$,
$$ \mathbb{P}(X_1 \in B_1, \ldots, X_n \in B_n \mid \mathcal{E}_X) = \Lambda(B_1) \cdots \Lambda(B_n) \quad \text{almost surely.} $$ {#eq:kext-de-finetti}
For almost every $\omega$, $\Lambda_\omega$ is the weak limit of the empirical laws $\frac1n \sum_{k \le n} \delta_{X_k(\omega)}$.
:::

We do not prove the theorem. The proof uses the backward martingales of P3, Chapter 11, as in the sketch of @prop:mconv-de-finetti [@durrett2019, Chapter 4]. By @eq:kext-de-finetti, given $\mathcal{E}_X$ the sequence has the finite-dimensional distributions of the product law $\Lambda_\omega^{\otimes \mathbb{N}}$ of @cor:kext-existence, and by @prop:kext-fdd-determine these fix its law. For an independent sequence with the law $\nu$, the Hewitt-Savage law makes $\mathcal{E}_X$ trivial, and then $\Lambda_\omega = \nu$. For Pólya's urn, $\Lambda_\omega$ is the coin with the probability $\Theta(\omega)$ of red.

::: check chk:kext-uses
1. Find $\mathbb{P}(X_1 = 1, X_2 = 1)$ for Pólya's urn, and show that the first two draws are not independent.
2. Let $\lambda_1$ and $\lambda_2$ be laws on $S$. Draw $\lambda_1$ or $\lambda_2$ with the probability $\frac12$ each, and then independent terms with that law. Show that the sequence is exchangeable.
3. In the sequence of part 2 with two different laws, which event of $\mathcal{E}_X$ tells $\lambda_1$ from $\lambda_2$?
:::
