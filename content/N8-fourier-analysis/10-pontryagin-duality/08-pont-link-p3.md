---
title: Bochner's theorem in probability
---

This section compares Section 10.5 with the characteristic functions of the volume P3.

## Positive definite functions and laws {#sec:pont-link-p3 link=P3}

P3 studies the law $\mu$ of a random variable $X$ by its characteristic function $g(t) = \int e^{itx} \, d\mu(x)$ (@def:chf-characteristic). In our terms $\mu$ is a probability measure on the dual of $\mathbb{R}$, with the characters written as $e^{itx}$. If $\nu$ is the law of $\frac{X}{2\pi}$, then $g(t) = \int e^{2\pi i t \xi} \, d\nu(\xi)$. By @prop:pont-positive-measure $g$ is continuous and positive definite with $g(0) = 1$, a fact that P3 proves in the same way.

P3 also states the converse (@prop:chf-bochner). It is @thm:pont-bochner for $n = 1$ and $\varphi(0) = 1$, so the proof of Section 10.5 completes it. The uniqueness in the theorem says that a law is determined by its characteristic function.

The triangle $\max(0, 1 - |t|)$ of @prop:chf-polya is the tent of @ex:pont-positive. Its measure has the density $\big( \frac{\sin \pi\xi}{\pi\xi} \big)^2$ in $\xi$, and with $x = 2\pi \xi$ this becomes the density $\frac{1 - \cos x}{\pi x^2}$ of P3. A mixture $\int \max\big( 0, 1 - \frac{|t|}{s} \big) \, d\rho(s)$ over $s > 0$ with a probability measure $\rho$ is again positive definite and continuous, so it is a characteristic function. For example, $\int_0^\infty \max\big( 0, 1 - \frac{|t|}{s} \big) \, s e^{-s} \, ds = e^{-|t|}$ gives again that $e^{-|t|}$ is positive definite. In probability it belongs to the Cauchy law.

::: check chk:pont-link-p3
1. Which finite measure on $\mathbb{R}$ represents $\cos t$ in the form $\int e^{itx} \, d\mu(x)$, and what is the random variable?
2. Why is $\max(0, 1 - t^2)$ not the characteristic function of a law? Use the points $0, \frac12, 1$.
3. Verify the formula for $e^{-|t|}$ above.
:::
