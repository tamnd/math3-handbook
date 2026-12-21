---
title: The canonical process
---

The extension theorem gives a probability on the paths. The paths themselves then form a process.

::: definition def:kext-canonical-process (Canonical process)
Let $S$ be a Polish space, $T$ a nonempty set, $(\mu_J)$ a projective family of laws on the spaces $S^J$, and $\mu$ the probability of @thm:kext-extension. On the probability space $(S^T, \mathcal{B}(S)^{\otimes T}, \mu)$ let $X_t(\omega) = \omega(t)$. The process $(X_t)_{t \in T}$ is the **canonical process** of the family.
:::

So the sample point $\omega$ is the path, and the coordinate $X_t = \pi_t$ reads off its value at the time $t$. @fig:kext-canonical shows the coordinate maps.

::: figure fig:kext-canonical {fig=p4-kext-canonical width=1.0 panels=2}
The canonical process of the Gaussian family with the covariance $\min(s, t)$, from numpy seed $4$. (a) Three points $\omega$ of $\mathbb{R}^{[0, 4]}$, drawn as paths, and their values $X_2(\omega) = \omega(2)$ on the vertical line $t = 2$. (b) A histogram of $X_2$ over $2000$ paths, with the density of $\mathcal{N}(0, 2)$.
:::

::: corollary cor:kext-existence (Processes with given finite-dimensional distributions)
Let $S$ be a Polish space, $T$ a nonempty set and $(\mu_J)$ a projective family of laws on the spaces $S^J$. Then there is a process with the index set $T$, the state space $S$ and the finite-dimensional distributions $\mu_J$. In particular:

1. for laws $\nu_t$ on $S$, $t \in T$, there are independent random elements $X_t$ with the laws $\nu_t$;
2. for each $m \colon T \to \mathbb{R}$ and each positive semidefinite $K$ on $T \times T$, there is a Gaussian process with the mean $m$ and the covariance $K$;
3. for a Markov kernel $P$ and a law $\mu$ on $S$, there is a sequence $(X_n)_{n \ge 0}$ with the laws @eq:kext-markov-fdd.
:::

::: proof
For the canonical process, $(X_t)_{t \in J} = \pi_J$, so its law is $\mu \circ \pi_J^{-1} = \mu_J$ by @eq:kext-extension. The three cases are the families of @ex:kext-products, @prop:kext-gaussian-consistent and @ex:kext-markov-family.
:::

Part 1 holds for each index set, for example for a coin at each point of $[0, 1]$ (@exr:kext-uncountable-coins). Part 2 with $m = 0$ and $K(s, t) = \min(s, t)$ on $[0, \infty)$ gives a process with the finite-dimensional distributions of Brownian motion (@def:brown-brownian). @sec:kext-countable shows that it says nothing about the continuity of the paths. Part 3 gives a sequence with the right laws, and @sec:kext-ionescu shows that it is a Markov chain with the kernel $P$.

## One model for each law

A process $Y$ on any probability space has the same law as the canonical process of its finite-dimensional distributions. So questions about the law of $Y$ are questions about the measure on the product.

::: proposition prop:kext-unique (The canonical process is a model of each process)
Let $Y$ be a process on $(\Omega, \mathcal{F}, \mathbb{P})$ with the state space $S$ and the finite-dimensional distributions $(\mu_J)$, and let $\mu$ be the probability of @thm:kext-extension. Then:

1. $\mu_Y = \mu$, so $\mathbb{P}(Y \in A) = \mu(A)$ for each $A \in \mathcal{B}(S)^{\otimes T}$;
2. $\mathbb{E}\, \Phi(Y) = \int_{S^T} \Phi \, d\mu$ for each measurable $\Phi \colon S^T \to [0, \infty]$, and for each bounded measurable $\Phi$;
3. $\mu$ is the only probability on $\mathcal{B}(S)^{\otimes T}$ whose images under the maps $\pi_J$ are the $\mu_J$.
:::

::: proof
The processes $Y$ and $X$ have the same finite-dimensional distributions, so $\mu_Y = \mu_X = \mu$ by @prop:kext-fdd-determine. Part 2 is the change of variables formula @thm:pexp-change-variables for the random element $Y$ of $S^T$. Part 3 is the uniqueness in @thm:kext-extension.
:::

Part 3 holds for each measurable space $E$ in place of $S$, by the same proof. Mathlib has this form as `MeasureTheory.IsProjectiveLimit.unique`, for finite measures on a product of measurable spaces. @exr:kext-lean-unique uses it.

The canonical chain of P3, @def:mkv-canonical, is the canonical process of the Markov family for $T = \mathbb{N}$, with $\mathbb{P}_\mu = \mu$. A statement about the law of a chain, such as the probability to hit a set, is a statement about $\mathbb{P}_\mu$. So it holds for each chain with the same kernel and initial law, on any probability space.

::: check chk:kext-canonical
1. For the canonical process of independent fair coins on $\mathbb{N}$, write $\{X_1 = X_2\}$ as a set of paths, and find its probability.
2. Let $Y$ be the Gaussian walk, and $\Phi(\omega) = \max(\omega(1), \omega(2), \omega(3))$. Why does $\mathbb{E}\, \Phi(Y)$ depend only on $\mu_{\{1, 2, 3\}}$?
3. Why does the definition of the canonical process need a projective family?
:::
