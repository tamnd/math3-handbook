---
title: "Link: Wiener's theorem"
---

This section is for the readers of N7. The later chapters do not depend on it.

## A mean with one kernel and with all kernels {#sec:anpt-n7-link link=N7}

The proof of @prop:anpt-ikehara-smooth has two halves. The first half shows @eq:anpt-mean-limit: for each $\lambda > 0$ the mean $\int_0^\infty B(u)\, K_\lambda(y - u)\, du$ tends to $c \int_{-\infty}^\infty K_\lambda(v)\, dv$ when $y \to \infty$. The second half passes from these means to $B$ itself. N7 has a theorem on such steps.

The theorem of Wiener in @sec:gelf-tauberian says the following. Let $B$ be bounded, and let $k$ be an integrable function whose Fourier integral is not 0 at any point. If the means of $B$ with the kernel $k$ tend to $c \int k$, then the means with every integrable kernel $j$ tend to $c \int j$. So one good kernel gives all kernels, for example the indicator of a short interval. For the primes $B(u) = \psi(e^u)\, e^{-u}$ is bounded by @thm:cheb-bounds. A mean over a short interval and the fact that $\psi$ does not decrease then give $B(y) \to 1$, as in Steps 4 and 5.

The kernel $K_\lambda$ does not satisfy the condition of Wiener: its Fourier integral is a multiple of $1 - \frac{\lvert t \rvert}{2\lambda}$ for $\lvert t \rvert < 2\lambda$ and 0 outside. But we know the limit for all $\lambda$, and for each point $t$ there is a $\lambda$ with $2\lambda > \lvert t \rvert$. The family has no common zero, and this is enough. Our proof is simpler still, because the kernels $K_\lambda$ become narrow peaks when $\lambda \to \infty$.

In the opposite direction the condition of Wiener explains the line $\sigma = 1$. If $1 + i\tau$ were a zero of $\zeta(s)$, then $B(u)$ would have a part $e^{i\tau u}$. A kernel whose Fourier integral is 0 at $\tau$ does not see this wave, and its means could converge although $B$ does not.
