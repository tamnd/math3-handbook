---
title: "Link: laws that come from the gamma function"
---

This section shows three integrals of the chapter as laws of probability in P1. Nothing later depends on it.

## Densities from Euler's integrals {#sec:gmfn-link-densities link=P1}

A positive function with a finite integral becomes a density when we divide it by its integral. The functions of this chapter give three families in this way.

*The gamma law.* With $t = \lambda s$ in Euler's integral, $\int_0^\infty s^{\alpha - 1} e^{-\lambda s} \, ds = \Gamma(\alpha) / \lambda^\alpha$. So the [[gamma-distribution]] with the shape $\alpha$ and the rate $\lambda$ has the density of @def:gamma-law. For a random variable $X$ with this law and $x > 0$, the two incomplete functions give
$$ \mathbb{P}(X \le x) = \frac{\gamma(\alpha, \lambda x)}{\Gamma(\alpha)} , \qquad \mathbb{P}(X > x) = \frac{\Gamma(\alpha, \lambda x)}{\Gamma(\alpha)} . $$
For an integer shape $n$, @eq:gmfn-incomplete-integer turns the second probability into $e^{-\lambda x} \sum_{k < n} \frac{(\lambda x)^k}{k!}$. This is the probability of fewer than $n$ events in a Poisson law with the mean $\lambda x$. The mean of $\ln X$ is $\psi(\alpha) - \ln \lambda$ by @eq:gmfn-gamma-derivatives.

*The normal law.* If $Z$ is standard normal, then $\mathbb{P}(Z > x) = \frac12 \operatorname{erfc}(x / \sqrt2)$. The upper bound of @prop:gmfn-erfc-bounds becomes $\mathbb{P}(Z > x) < \frac{1}{x \sqrt{2\pi}} \, e^{-x^2/2}$ for $x > 0$. For $x = 3 \sqrt2 = 4.243$ the probability is $1.1045 \cdot 10^{-5}$.

*The beta law and its form on a simplex.* The [[beta-distribution]] has the density $x^{\alpha - 1} (1 - x)^{\beta - 1} / B(\alpha, \beta)$ on $(0, 1)$ (@def:beta-law). @thm:gmfn-dirichlet with positive numbers $a_0, \dots, a_d$ gives a density on the simplex $S_d$,
$$ \frac{\Gamma(a_0 + \dots + a_d)}{\Gamma(a_0) \cdots \Gamma(a_d)} \, x_1^{a_1 - 1} \cdots x_d^{a_d - 1} \, (1 - x_1 - \dots - x_d)^{a_0 - 1} . $$
Its law has the name *Dirichlet distribution*. For $d = 1$ it is the beta law. Together with $x_0 = 1 - x_1 - \dots - x_d$, a point of $S_d$ is a list of $d + 1$ positive numbers with the sum 1. So the law describes random shares of a whole. The proof of the theorem says more: the last coordinate $x_d$ has the law $\operatorname{Beta}(a_d, s)$ with $s = a_0 + \dots + a_{d-1}$, and the shares of the rest, $x_i / (1 - x_d)$, are independent of it.
