---
title: "Link: characteristic functions in P3"
---

This section compares the chapter with the characteristic functions of P3. The later chapters do not depend on it.

## Characteristic functions and densities {#sec:ftr-p3-link link=P3}

P3 Chapter 6 attached to a law $\mu$ on $\mathbb{R}$ its characteristic function $\varphi(t) = \int e^{itx} \, d\mu(x)$ (@def:chf-characteristic). If $\mu$ has the density $f$, then $\varphi(t) = \int f(x) e^{itx} \, dx$, and comparison with @eq:ftr-transform gives
$$ \varphi(t) = \hat f\Big( {-\frac{t}{2\pi}} \Big) , \qquad \hat f(\xi) = \varphi(-2\pi \xi) . $$ {#eq:ftr-chf}
So the Fourier transform of N8 is the characteristic function of a density, up to the sign of $t$ and a factor $2\pi$, and @prop:chf-density is its inversion theorem. The substitution $t = -2\pi \xi$ turns the formula $f(x) = \frac{1}{2\pi} \int e^{-itx} \varphi(t) \, dt$ of @prop:chf-density into $f(x) = \int \hat f(\xi) e^{2\pi i x \xi} \, d\xi$, which is part 2 of @thm:ftr-inversion.

The two results start from different places. @prop:chf-density assumes only that $\mu$ is a probability with $\varphi \in L^1$, and it proves that $\mu$ has a continuous density. Part 2 of @thm:ftr-inversion assumes a density $f \in L^1$, perhaps complex, with $\hat f \in L^1$, on $\mathbb{R}^n$ for any $n$. The proofs differ too. P3 derives @prop:chf-density from @thm:chf-inversion, whose proof rests on the Dirichlet integral. This chapter convolves $f$ with the Gaussians $G_\delta$ and uses the multiplication formula.

The other results correspond in the same way.

- Uniqueness. @thm:chf-uniqueness says that $\varphi$ fixes $\mu$, for every law. @cor:ftr-injective says that $\hat f$ fixes $f$, but only for laws with a density. The proof in P3 passes through @thm:chf-inversion, which recovers $\mu$ of an interval.
- Intervals. The kernel of @thm:chf-inversion is $\frac{e^{-ita} - e^{-itb}}{it} = \int_a^b e^{-itu} \, du$, the characteristic function of $\mathbf{1}_{[a,b]}$ up to the sign of $t$. For $[a, b] = [-\frac12, \frac12]$ and $\mu$ a point mass at $x$, @thm:chf-inversion is @prop:ftr-dirichlet-integral. The halves $\frac12 \mu(\{a\})$ and $\frac12 \mu(\{b\})$ are the values $\frac12$ at the jumps of the box.
- Sums. The density of $X + Y$ for independent $X$ and $Y$ with densities is $f * g$. The rule $\varphi_{X+Y} = \varphi_X \varphi_Y$ of @prop:chf-sum is then @thm:ftr-convolution.
- Laplace and Cauchy. @ex:chf-laplace-cauchy inverts $\frac{1}{1 + t^2}$, the characteristic function of the density $\frac12 e^{-|x|}$, to get the Cauchy row. This is @eq:ftr-exp-inverted after the substitution of Section 5.7.
- Triangles. Inverting $\hat \Lambda = \big( \frac{\sin \pi \xi}{\pi \xi} \big)^2$ with $\xi = \frac{x}{2\pi}$ gives $\Lambda(t) = \int \frac{1 - \cos x}{\pi x^2} e^{itx} \, dx$. This is part 1 of @prop:chf-polya.

The Gaussian row also matches. The standard normal density $\frac{1}{\sqrt{2\pi}} e^{-x^2/2}$ is $\frac{1}{\sqrt{2\pi}} e^{-\pi y^2}$ with $y = \frac{x}{\sqrt{2\pi}}$. Part 3 of @prop:ftr-rules gives the transform $e^{-2\pi^2 \xi^2}$, and @eq:ftr-chf gives $\varphi(t) = e^{-t^2/2}$.

::: check chk:ftr-link-p3
1. Find the characteristic function of the uniform law on $[-\frac12, \frac12]$ from the box row.
2. Why does @cor:ftr-injective not prove @thm:chf-uniqueness?
3. The exponential law has the density $e^{-x}$ for $x > 0$. Find $\hat f$ and $\varphi$, and explain why $\varphi$ is not integrable.
:::
