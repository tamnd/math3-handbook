---
title: Moment generating functions
---

A pgf needs values in $\{0, 1, 2, \ldots\}$. A waiting time or a measurement can take any real value. Put $s = e^t$ in $\mathbb{E}[s^X]$, and the result $\mathbb{E}[e^{tX}]$ makes sense for every random variable. For $X \sim \operatorname{Exp}(\lambda)$ (@def:exponential-law) and $t < \lambda$,
$$ \mathbb{E}[e^{tX}] = \int_0^\infty e^{tx} \lambda e^{-\lambda x} \, dx = \lambda \int_0^\infty e^{-(\lambda - t) x} \, dx = \frac{\lambda}{\lambda - t} . $$
Expand it as a geometric series: $\frac{\lambda}{\lambda - t} = \sum_{n \ge 0} t^n / \lambda^n$. We will see that the coefficient of $t^n / n!$ is the moment $\mathbb{E}[X^n]$, so $\mathbb{E}[X^n] = n! / \lambda^n$, with no integration by parts. For $t \ge \lambda$ the integral is infinite.

## The definition

::: definition def:mgf (Moment generating function)
Let $X$ be a random variable. The **moment generating function** of $X$ is
$$ M_X(t) = \mathbb{E}[e^{tX}] , $$
for each real number $t$ for which this expectation is finite.
:::

::: lean def:mgf
:::

We write mgf for short. The variable $e^{tX}$ is positive, so its expectation always exists in $[0, \infty]$ (@def:expectation-general), and $M_X(0) = 1$. The mgf depends only on the law of $X$. By @thm:lotus, $M_X(t) = \sum_x e^{tx} p_X(x)$ for a discrete $X$, and $M_X(t) = \int e^{tx} f_X(x) \, dx$ for an $X$ with a density. For a count $X$, $M_X(t) = G_X(e^t)$.

The set $D$ of the $t$ with $M_X(t) < \infty$ is an interval that contains 0. Let $0 < s < t$ with $t \in D$. Then $e^{sX} \le 1$ where $X \le 0$, and $e^{sX} \le e^{tX}$ where $X > 0$. So $e^{sX} \le 1 + e^{tX}$, and $s \in D$. The same argument works for negative values. The interval can be all of $\mathbb{R}$, a bounded interval, or the point $\{0\}$ only.

::: example ex:gf-mgf-examples (Example: mgfs of classic laws)
Let $\lambda > 0$, $0 < p < 1$ and $q = 1 - p$.

1. For $X \sim \operatorname{Ber}(p)$, $M_X(t) = q + p e^t$. For $X \sim \operatorname{Poisson}(\lambda)$, $M_X(t) = G_X(e^t) = e^{\lambda (e^t - 1)}$. Both are finite for all $t$.
2. For $X \sim \operatorname{Unif}(a, b)$ (@def:uniform-law) and $t \ne 0$, $M_X(t) = \dfrac{1}{b - a} \displaystyle\int_a^b e^{tx} \, dx = \dfrac{e^{tb} - e^{ta}}{t (b - a)}$, and $M_X(0) = 1$.
3. For $X \sim \operatorname{Exp}(\lambda)$, $M_X(t) = \lambda / (\lambda - t)$ for $t < \lambda$, as above.
4. For $X \sim \operatorname{Gamma}(\alpha, \lambda)$ (@def:gamma-law) and $t < \lambda$, the gamma density with the rate $\lambda - t$ integrates to 1, so
$$ M_X(t) = \frac{\lambda^\alpha}{\Gamma(\alpha)} \int_0^\infty x^{\alpha - 1} e^{-(\lambda - t) x} \, dx = \frac{\lambda^\alpha}{(\lambda - t)^\alpha} = \Big( \frac{\lambda}{\lambda - t} \Big)^\alpha . $$
:::

For a constant shift and scale the rule is direct: $M_{a + bX}(t) = \mathbb{E}[e^{at} e^{(bt) X}] = e^{at} M_X(bt)$.

::: proposition prop:mgf-normal (The mgf of a normal law)
If $X \sim \mathcal{N}(\mu, \sigma^2)$, then $M_X(t) = \exp\big( \mu t + \tfrac12 \sigma^2 t^2 \big)$ for all real $t$.
:::

::: proof
First let $Z \sim \mathcal{N}(0, 1)$. Complete the square: $tz - \frac12 z^2 = \frac12 t^2 - \frac12 (z - t)^2$. So
$$ M_Z(t) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{tz - z^2/2} \, dz = e^{t^2/2} \cdot \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} e^{-(z - t)^2/2} \, dz = e^{t^2/2} , $$
because the last integral is the integral of the density of $\mathcal{N}(t, 1)$ (@thm:normal-density-integrates). By @thm:normal-affine, $X$ has the same law as $\mu + \sigma Z$. The rule for a shift and scale gives $M_X(t) = e^{\mu t} M_Z(\sigma t) = e^{\mu t + \sigma^2 t^2 / 2}$.
:::

::: lean prop:mgf-normal
:::

@fig:gf-mgf-curves shows mgfs of both kinds. Three laws with the mean 0 and the variance 1 have mgfs that touch at $t = 0$ with the same slope and the same curvature. The exponential and gamma mgfs are finite only to the left of $t = \lambda$.

::: figure fig:gf-mgf-curves {fig=p1-mgf-curves width=1}
Moment generating functions. (a) The mgfs of $\mathcal{N}(0, 1)$, of $\operatorname{Unif}(-\sqrt3, \sqrt3)$ and of the law with the values $\pm 1$ with the probability $\frac12$ each: $e^{t^2/2}$, $\sinh(\sqrt3 t)/(\sqrt3 t)$ and $\cosh t$. All three laws have the mean 0 and the variance 1, so the curves agree at $t = 0$ up to the second derivative. (b) The mgfs $1/(1 - t)$ of $\operatorname{Exp}(1)$ and $1/(1 - t)^2$ of $\operatorname{Gamma}(2, 1)$. Both tend to $\infty$ at the dashed line $t = 1$ and are infinite to its right.
:::

## Moments from the mgf

The name says what the mgf does: it generates the moments (@def:moment). The proof exchanges an expectation with an infinite sum. For terms of one sign this is always allowed.

::: lemma lem:gf-series-expectation (Expectation of a series)
Let $Y_0, Y_1, Y_2, \ldots$ be random variables with $Y_k \ge 0$, and let $S = \sum_{k \ge 0} Y_k$, with values in $[0, \infty]$. Then $\mathbb{E}[S] = \sum_{k \ge 0} \mathbb{E}[Y_k]$, where both sides may be $+\infty$.
:::

::: proof
The general proof is in N6. Here is the case where all $Y_k$ are functions of one discrete variable $X$, with $Y_k = g_k(X)$. By @thm:lotus, $\mathbb{E}[S] = \sum_x \sum_k g_k(x) p_X(x)$. The terms are nonnegative, so the order of the two sums does not change the value, and the result is $\sum_k \sum_x g_k(x) p_X(x) = \sum_k \mathbb{E}[Y_k]$.
:::

::: lean lem:gf-series-expectation
:::

::: theorem thm:mgf-moments (Moments from the mgf)
Let $h > 0$, and let $M_X(t) < \infty$ for all $t$ in $(-h, h)$. Then all moments of $X$ are finite, and for $|t| < h$,
$$ M_X(t) = \sum_{n \ge 0} \frac{\mathbb{E}[X^n]}{n!} \, t^n . $$
So $M_X$ has derivatives of all orders on $(-h, h)$, and $M_X^{(n)}(0) = \mathbb{E}[X^n]$ for each $n$.
:::

::: proof
Fix $t$ with $|t| < h$, and let $u = |t|$. Since $e^{u|X|} \le e^{uX} + e^{-uX}$, we have $\mathbb{E}[e^{u|X|}] \le M_X(u) + M_X(-u) < \infty$. The series $e^{u|X|} = \sum_n u^n |X|^n / n!$ has nonnegative terms, so @lem:gf-series-expectation gives
$$ \sum_{n \ge 0} \frac{u^n \, \mathbb{E}[|X|^n]}{n!} = \mathbb{E}[e^{u|X|}] < \infty . $$
In particular each $\mathbb{E}[|X|^n]$ is finite. Now split each term of $e^{tX} = \sum_n (tX)^n / n!$ into its positive part $P_n$ and its negative part $N_n$, so that $(tX)^n / n! = P_n - N_n$ and $P_n + N_n = u^n |X|^n / n!$. Apply @lem:gf-series-expectation to $\sum P_n$ and to $\sum N_n$. Both expectations are finite, so linearity (@thm:linearity-expectation) gives
$$ M_X(t) = \mathbb{E}\Big[ \sum_n P_n \Big] - \mathbb{E}\Big[ \sum_n N_n \Big] = \sum_n \big( \mathbb{E}[P_n] - \mathbb{E}[N_n] \big) = \sum_n \frac{t^n \, \mathbb{E}[X^n]}{n!} . $$
So $M_X$ is a [[power-series]] with a radius of at least $h$. By @thm:power-series-differentiable it has derivatives of all orders on $(-h, h)$, and the $n$-th derivative at 0 is $n!$ times the coefficient of $t^n$, which is $\mathbb{E}[X^n]$.
:::

::: lean thm:mgf-moments
:::

So $\mathbb{E}[X] = M_X'(0)$ and $\operatorname{Var}(X) = M_X''(0) - M_X'(0)^2$. @fig:gf-mgf-moments shows the first two terms of the series for the exponential law.

::: example ex:gf-mgf-moments (Example: moments from mgfs)
1. For $X \sim \operatorname{Exp}(\lambda)$, $M_X(t) = \sum_n t^n / \lambda^n$ for $|t| < \lambda$. The coefficient of $t^n$ is $\mathbb{E}[X^n] / n!$, so $\mathbb{E}[X^n] = n! / \lambda^n$. In particular $\mathbb{E}[X] = 1/\lambda$ and $\operatorname{Var}(X) = 2/\lambda^2 - 1/\lambda^2 = 1/\lambda^2$.
2. For $Z \sim \mathcal{N}(0, 1)$, $e^{t^2/2} = \sum_k t^{2k} / (2^k k!)$. The odd moments are 0, and $\mathbb{E}[Z^{2k}] = (2k)! / (2^k k!) = 1 \cdot 3 \cdot 5 \cdots (2k - 1)$. So $\mathbb{E}[Z^2] = 1$ and $\mathbb{E}[Z^4] = 3$.
3. For $X \sim \operatorname{Poisson}(\lambda)$, $M_X'(t) = \lambda e^t M_X(t)$ and $M_X''(t) = (\lambda e^t + \lambda^2 e^{2t}) M_X(t)$. At 0 these give $\mathbb{E}[X] = \lambda$ and $\mathbb{E}[X^2] = \lambda + \lambda^2$, so $\operatorname{Var}(X) = \lambda$, as in @thm:poisson-mean-variance.
:::

::: figure fig:gf-mgf-moments {fig=p1-mgf-moments width=1}
The mgf $1/(1 - t)$ of $\operatorname{Exp}(1)$ near $t = 0$, with the tangent $1 + t$ and the parabola $1 + t + t^2$. The slope at 0 is the mean $\mathbb{E}[X] = 1$, and the coefficient of $t^2$ is $\mathbb{E}[X^2]/2! = 1$.
:::

## Sums of independent variables

The product rule of @thm:pgf-sum-independent holds for mgfs with the same proof.

::: theorem thm:mgf-sum-independent (The mgf of a sum)
Let $X$ and $Y$ be independent random variables. Then $M_{X+Y}(t) = M_X(t) \, M_Y(t)$ for each $t$ where both $M_X(t)$ and $M_Y(t)$ are finite. For independent $X_1, \ldots, X_n$, the mgf of $X_1 + \cdots + X_n$ is the product of the $n$ mgfs.
:::

::: proof
By @prop:jd-functions-independent, $e^{tX}$ and $e^{tY}$ are independent. Their expectations are finite, so @thm:expectation-product-independent gives $\mathbb{E}[e^{tX} e^{tY}] = \mathbb{E}[e^{tX}] \, \mathbb{E}[e^{tY}]$, and $e^{tX} e^{tY} = e^{t(X+Y)}$. For $n$ variables, the sum $X_1 + \cdots + X_{n-1}$ is independent of $X_n$, so induction on $n$ gives the second claim.
:::

::: lean thm:mgf-sum-independent
:::

For example, let $X_1$ and $X_2$ be independent with the law $\operatorname{Exp}(1)$. The mgf of $X_1 + X_2$ is $1/(1 - t)^2$ for $t < 1$, the mgf of $\operatorname{Gamma}(2, 1)$ (@fig:gf-mgf-sum). The next section shows that this fact fixes the law of the sum.

::: figure fig:gf-mgf-sum {fig=p1-mgf-sum width=1}
The sum of two independent $\operatorname{Exp}(1)$ variables. (a) The density $e^{-x}$ of $\operatorname{Exp}(1)$ and the density $x e^{-x}$ of $\operatorname{Gamma}(2, 1)$. (b) Their mgfs $1/(1 - t)$ and $1/(1 - t)^2$ on $(-1, 0.6)$. The second curve is the square of the first.
:::

::: pitfall pit:gf-mgf-infinite (The mgf can be infinite)
Not every law has an mgf near 0. For the standard Cauchy law (@def:cauchy-law) and $t > 0$, the integrand $e^{tx} / (\pi (1 + x^2))$ tends to $\infty$ as $x \to \infty$, so $M_X(t) = \infty$. The same holds for $t < 0$. Here the interval $D$ is $\{0\}$, and @thm:mgf-moments says nothing. A law with all moments finite can also have $M_X(t) = \infty$ for each $t > 0$, as @sec:gf-uniqueness shows.
:::

::: check chk:gf-mgf
1. Find the mgf of the law with $\mathbb{P}(X = -1) = \mathbb{P}(X = 1) = \frac12$, and use it to find $\mathbb{E}[X^4]$.
2. Let $X \sim \mathcal{N}(0, 4)$. Find $M_X(t)$ and $\mathbb{E}[X^2]$.
3. Let $M_X(t) = (1 - 2t)^{-3}$ for $t < \frac12$. Find $\mathbb{E}[X]$.
:::
