---
title: Exercises
---

::: exercise exr:gkm-sqrt2 {level=1}
Find the first four digits of $\sqrt 2 - 1$. Which digits have a positive frequency, and why is this no contradiction to @cor:gkm-frequencies?
:::

::: exercise exr:gkm-interval-111 {level=1}
Find the interval $I(1, 1, 1)$, its length and its Gauss measure. Find the Gauss measure of $[0, \frac12]$ too, and compare it with the length.
:::

::: exercise exr:gkm-ten {level=1}
Which share of the digits of almost every number is at least $10$? Compare it with $m \{ a_1 \ge 10 \}$.
:::

::: exercise exr:gkm-pair {level=2}
Compute the frequency of the pair $(1, 1)$ among the digits of almost every number. Is a $1$ more or less likely after a $1$?
:::

::: exercise exr:gkm-arithmetic {level=2}
Prove that $\frac1n (a_1 + \dots + a_n) \to \infty$ for almost every $x$.
:::

::: exercise exr:gkm-harmonic {level=2}
Prove that the harmonic mean $n \big/ \sum_{j \le n} \frac{1}{a_j}$ has the same limit $H$ for almost every $x$. Write $\frac1H$ as a series. Its value is $H = 1.7454\dots$
:::

::: exercise exr:gkm-error-rate {level=2}
Prove that $\frac1n \log \lvert x - \frac{p_n}{q_n} \rvert \to - \frac{\pi^2}{6 \log 2}$ for almost every $x$.
:::

::: exercise exr:gkm-pair-law {level=2}
Let $x$ have the law $\mu$. Prove that for each continuous $f : [0, 1]^2 \to \mathbb{R}$ the mean of $f \big( G^n x, \frac{q_{n-1}(x)}{q_n(x)} \big)$ tends to $\int f \, d\widehat\mu$. Hint: choose $y$ at random too, and use @prop:gkm-extension.
:::

::: exercise exr:gkm-quadratic {level=3}
Let $x \in X$. Prove that the digits of $x$ repeat from some place on exactly if $x$ is a quadratic irrational. Hint: if $A x^2 + B x + C = 0$, find a quadratic equation for each $G^n x$, and show that the integers in it stay bounded.
:::

::: exercise exr:gkm-periodic {level=3}
Let the digits of $x$ repeat from some place on, with the period $b_1, \dots, b_r$. Find the limit of the geometric mean of the digits. For each $M$ find a quadratic irrational whose limit is larger than $M$, and one whose limit is within $10^{-6}$ of $K_0$.
:::

::: exercise exr:gkm-even {level=3}
Which share of the digits of almost every number is even? Write it as $\log_2$ of a product, and find the product with the formulas $\Gamma(s + 1) = s \, \Gamma(s)$ and $\frac{\Gamma(n + s)}{\Gamma(n)} n^{-s} \to 1$.
:::

::: exercise exr:gkm-bounded {level=3}
Let $x$ be irrational and $M = \limsup a_n < \infty$. Prove that $\frac{1}{M + 2} \le \liminf_{q \to \infty} q^2 \min_p \lvert x - \frac pq \rvert \le \frac1M$. If $a_n \le M$ for all $n \ge 1$, prove that $\lvert x - \frac pq \rvert \ge \frac{1}{(M + 2) q^2}$ for all fractions.
:::

::: exercise exr:gkm-log {level=3}
Prove that for almost every $x$ there are infinitely many fractions with $\lvert x - \frac pq \rvert < \frac{1}{q^2 \log q}$. Do it from @thm:gkm-borel-bernstein and @thm:gkm-levy, without @thm:gkm-khinchin-approx.
:::

::: exercise exr:gkm-monotone {level=3}
Let $P$ be the normalized operator of @eq:gkm-operator. Prove that $Pf$ does not increase if $f$ does not decrease. Conclude that $m \{ G^n x < t \} - \log_2(1 + t)$ has the sign $(-1)^{n+1}$ or is $0$, for each $t$.
:::

::: exercise exr:gkm-largest {level=4 source=iosifescukraaikamp2002}
Let $L_n$ be the largest of the first $n$ digits. Prove that $\mu \{ x : L_n(x) \le \frac{s n}{\log 2} \} \to e^{-1/s}$ for each $s > 0$. Hint: cut $1, \dots, n$ into $k$ blocks with gaps, and use @lem:gkm-contraction.
:::

::: exercise exr:gkm-nearest {level=4 source=nakada1981}
Let $T : [0, \frac12] \to [0, \frac12]$ with $T0 = 0$ send $x$ to the distance from $\frac1x$ to the nearest integer. Prove that $T$ keeps the probability with the density
$$ \frac{1}{\log \varphi} \Big( \frac{1}{\varphi + x} + \frac{1}{\varphi^2 - x} \Big) , \qquad \varphi = \frac{1 + \sqrt 5}{2} . $$
:::

::: exercise exr:gkm-cube-root {level=2 compute=true}
Compute the digits of $\sqrt[3]{2}$ that its first $10^4$ decimals fix. Compare the shares of the digits $1$ to $5$, the geometric mean, $\frac1n \log q_n$ and the number of digits for each decimal with Section 6.5.
:::

::: exercise exr:gkm-lean {level=2 lean=true}
Let $a : \mathbb{N} \to \mathbb{Z}$, and define $p_n$ and $q_n$ by @eq:gkm-recurrence, from $p_{-1} = 1$, $q_{-1} = 0$, $p_0 = 0$, $q_0 = 1$. Prove in Lean with Mathlib that $p_{n-1} q_n - p_n q_{n-1} = (-1)^n$.
:::

## Talk about it

A friend computes a million digits of the continued fraction of a new constant. The geometric mean is $2.6855$, and the friend says: "So the constant follows the law of Gauss." What has the computation shown?
