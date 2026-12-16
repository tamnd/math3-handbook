---
title: The mgf determines the law
---

A pgf fixes the law of a count, because its coefficients are the probabilities (@prop:gf-pgf-properties). For an mgf there are no coefficients to read the probabilities from. The series of @thm:mgf-moments only gives the moments. Still the mgf fixes the law, if it is finite near 0.

::: theorem thm:mgf-uniqueness (Uniqueness of the mgf)
Let $h > 0$, and let $X$ and $Y$ be random variables with $M_X(t) = M_Y(t) < \infty$ for all $t$ in $(-h, h)$. Then $X$ and $Y$ have the same law: $F_X = F_Y$.
:::

::: lean thm:mgf-uniqueness
:::

The proof needs complex analysis or the Fourier transform, and it comes in P3 Chapter 6. For counts it follows from @prop:gf-pgf-properties: put $s = e^t$, and the pgfs agree on the interval $(e^{-h}, e^h)$, which contains $[e^{-h}, 1]$. For general variables we use the theorem without proof in this book, and we mark each use.

The theorem turns @thm:mgf-sum-independent into a way to find the law of a sum. Compute the product of the mgfs, and recognise the result in a table.

::: example ex:gf-mgf-uniqueness-apps (Example: sums of exponential variables)
Let $X_1, \ldots, X_r$ be independent with the law $\operatorname{Exp}(\lambda)$. The mgf of the sum is $(\lambda / (\lambda - t))^r$ for $t < \lambda$, the mgf of $\operatorname{Gamma}(r, \lambda)$. By @thm:mgf-uniqueness, $X_1 + \cdots + X_r \sim \operatorname{Gamma}(r, \lambda)$. In the same way the sum of independent $\operatorname{Gamma}(\alpha, \lambda)$ and $\operatorname{Gamma}(\beta, \lambda)$ variables has the law $\operatorname{Gamma}(\alpha + \beta, \lambda)$.
:::

@exr:gf-normal-sum uses the same method with @prop:mgf-normal, and it shows that a sum of independent normal variables is normal.

## Moments do not determine the law

@thm:mgf-moments and @thm:mgf-uniqueness together say: if the mgf is finite near 0, then the moments fix the mgf, and the mgf fixes the law. The condition is necessary. There are two laws with the same moments of all orders and different densities.

::: example ex:gf-lognormal (Example: two laws with the same moments)
Let $Z \sim \mathcal{N}(0, 1)$ and $X = e^Z$. Then $X$ has the density $f(x) = \frac{1}{x \sqrt{2\pi}} e^{-(\log x)^2 / 2}$ for $x > 0$, by @thm:density-transform. Its moments are $\mathbb{E}[X^n] = \mathbb{E}[e^{nZ}] = M_Z(n) = e^{n^2/2}$, all finite. Let
$$ g(x) = f(x) \big( 1 + \sin(2\pi \log x) \big) , \qquad x > 0 . $$
Then $g \ge 0$. We show that $\int_0^\infty x^n f(x) \sin(2\pi \log x) \, dx = 0$ for each $n = 0, 1, 2, \ldots$ With $n = 0$ this makes $g$ a density, and for each $n$ it gives $g$ the same $n$-th moment as $f$. Substitute $x = e^y$:
$$ \int_0^\infty x^n f(x) \sin(2\pi \log x) \, dx = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{ny - y^2/2} \sin(2\pi y) \, dy . $$
Write $ny - y^2/2 = n^2/2 - (y - n)^2/2$, and substitute $y = n + u$. Since $\sin(2\pi (n + u)) = \sin(2\pi u)$ for an integer $n$, the integral is $\frac{e^{n^2/2}}{\sqrt{2\pi}} \int e^{-u^2/2} \sin(2\pi u) \, du$. The integrand is odd in $u$, so the integral is 0.
:::

The two densities $f$ and $g$ are different, so the laws are different (@fig:gf-mgf-infinite). The moments $e^{n^2/2}$ grow so fast that the series $\sum_n \mathbb{E}[X^n] t^n / n!$ diverges for each $t > 0$. Indeed $M_X(t) = \infty$ for each $t > 0$, because $e^{tx}$ grows faster than $f(x)$ falls.

::: figure fig:gf-mgf-infinite {fig=p1-mgf-infinite width=1}
Laws without an mgf near 0. (a) The integrand $e^{tx} f(x)$ for $t = 0.5$. For the standard normal density it is a bump that encloses a finite area. For the standard Cauchy density it rises without bound for large $x$. (b) The lognormal density $f$ and the density $f(x)(1 + \sin(2\pi \log x))$. They have the same moments of all orders.
:::

::: pitfall pit:gf-moments-law (Equal moments are not equal laws)
Two laws with the same mean and variance are usually different, and even equal moments of all orders do not fix the law, as @ex:gf-lognormal shows. To use @thm:mgf-uniqueness, check that one mgf is finite on an interval $(-h, h)$. For bounded variables this always holds, and the moments fix the law.
:::

::: check chk:gf-uniqueness
1. $X$ and $Y$ are independent, $X \sim \operatorname{Poisson}(2)$, and $X + Y \sim \operatorname{Poisson}(5)$. Use mgfs to find the law of $Y$.
2. $X$ has the mgf $e^{2t + 8t^2}$. Name the law of $X$.
3. Why does @ex:gf-lognormal not contradict @thm:mgf-uniqueness?
:::
