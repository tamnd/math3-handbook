---
title: The cumulant generating function and its Legendre transform
---

In @ex:lln-chernoff-coin the exponent of the Chernoff bound was $\sup_t \big(ta - \log M(t)\big)$. This section gives the two parts of that formula their names and their properties, and computes them for four common laws.

## A worked example

Let $X$ have the Poisson law with the mean $1$. Its moment generating function is $M(\theta) = \sum_k e^{\theta k} e^{-1}/k! = e^{e^\theta - 1}$, so $\log M(\theta) = e^\theta - 1$. For $x = 2$, the function
$$ g(\theta) = 2\theta - (e^\theta - 1) $$
has the derivative $2 - e^\theta$, which is $0$ at $\theta = \log 2$. There $g$ has its maximum $2 \log 2 - 1 = 0.386294$. The Go function `Rate` finds the same maximum $0.386294$ at $\theta = 0.693147$ by a numerical search. For $x = 0.5$ the maximum is at $\theta = -\log 2$, with the value $\frac12 - \frac12 \log 2 = 0.153426$.

@fig:ldev-legendre shows what the maximum means. The number $g(\theta) = \theta x - \log M(\theta)$ is the height of the line $\theta \mapsto \theta x$ above the graph of $\log M$. The largest height is at the point where the graph has the slope $x$, the slope of the line.

::: figure fig:ldev-legendre {fig=p3-ldev-legendre width=1.0 panels=2}
The Legendre transform for the Poisson law with the mean $1$. (a) The convex function $\Lambda(\theta) = e^\theta - 1$ and the line $\theta \mapsto 2\theta$. The largest gap between them is at $\theta = \log 2$, where $\Lambda$ has the slope $2$, and its size is $I(2) = 0.386$. (b) The function $I(x) = x \log x - x + 1$, which is $0$ at the mean $1$, with the point $(2, I(2))$.
:::

## The cumulant generating function

::: definition def:ldev-cumulant (Cumulant generating function)
Let $X$ be a real random variable. Its **cumulant generating function** is
$$ \Lambda(\theta) = \log \mathbb{E}\big[e^{\theta X}\big] , \qquad \theta \in \mathbb{R} , $$
with values in $(-\infty, \infty]$. Its domain is $D_\Lambda = \{\theta : \Lambda(\theta) < \infty\}$.
:::

::: lean def:ldev-cumulant
:::

So $\Lambda = \log M$ where $M$ is the moment generating function of @def:mgf, and $\Lambda(\theta) = \infty$ where $M$ is infinite. For independent $X$ and $Y$, $\Lambda_{X + Y} = \Lambda_X + \Lambda_Y$ by @thm:mgf-sum-independent, so a sum $S_n$ of $n$ independent copies of $X$ has the cumulant generating function $n \Lambda$. The name comes from the Taylor series at $0$: its coefficients are the cumulants, and the first two are the mean and the variance.

::: proposition prop:ldev-convex (Convexity of the cumulant generating function)
Let $\Lambda$ be the cumulant generating function of $X$.

1. $\Lambda(0) = 0$ and $\Lambda(\theta) > -\infty$ for each $\theta$.
2. $\Lambda$ is convex: $\Lambda(a\theta_1 + (1 - a)\theta_2) \le a\Lambda(\theta_1) + (1 - a)\Lambda(\theta_2)$ for $0 < a < 1$. So $D_\Lambda$ is an interval that contains $0$.
3. If $0$ is an interior point of $D_\Lambda$, then $X$ has moments of all orders, $\Lambda$ has derivatives of all orders in the interior of $D_\Lambda$, $\Lambda'(0) = \mathbb{E} X$ and $\Lambda''(0) = \operatorname{Var} X$.
4. If $X$ is integrable, then $\Lambda(\theta) \ge \theta \, \mathbb{E} X$ for each $\theta$.
:::

::: proof
1. $\mathbb{E}[e^{0 \cdot X}] = 1$, and $\mathbb{E}[e^{\theta X}] > 0$ since $e^{\theta X} > 0$.
2. Let $p = 1/a$ and $q = 1/(1 - a)$, which are conjugate exponents. Hölder's inequality (@thm:lsp-holder) with $f = e^{a\theta_1 X}$ and $g = e^{(1 - a)\theta_2 X}$ gives
$$ \mathbb{E}\big[e^{(a\theta_1 + (1 - a)\theta_2) X}\big] \le \big(\mathbb{E}[e^{\theta_1 X}]\big)^{a} \big(\mathbb{E}[e^{\theta_2 X}]\big)^{1 - a} . $$
Take logarithms. If $\theta_1$ and $\theta_2$ are in $D_\Lambda$, the right side is finite, so each point between them is in $D_\Lambda$.
3. The moments and the derivatives at $0$ come from @thm:mgf-moments: $M'(0) = \mathbb{E} X$ and $M''(0) = \mathbb{E} X^2$, so $\Lambda'(0) = M'(0)/M(0) = \mathbb{E} X$ and $\Lambda''(0) = M''(0) - M'(0)^2 = \operatorname{Var} X$. Let $\theta_0$ be another interior point of $D_\Lambda$. The law $\nu(dx) = e^{\theta_0 x} \mu_X(dx) / M(\theta_0)$ has the moment generating function $t \mapsto M(\theta_0 + t)/M(\theta_0)$, which is finite near $t = 0$. The same theorem applied to $\nu$ shows that $M$ has derivatives of all orders at $\theta_0$, and so has $\Lambda = \log M$.
4. The function $e^{\theta x}$ is convex in $x$, so Jensen's inequality (@thm:jensen) gives $\mathbb{E}[e^{\theta X}] \ge e^{\theta \mathbb{E} X}$.
:::

::: lean prop:ldev-convex
:::

A law with $D_\Lambda = \{0\}$, such as the Cauchy law, has no exponential bounds of this kind. In the rest of the chapter we mostly assume that $0$ is an interior point of $D_\Lambda$, that is, that $\mathbb{E}[e^{\theta X}] < \infty$ for all $\theta$ in some interval $(-h, h)$. This holds when $X$ is bounded, and for the Poisson, normal, exponential and gamma laws.

## The Legendre transform

::: definition def:ldev-rate (Legendre transform and rate function)
Let $\Lambda$ be the cumulant generating function of $X$. Its **Legendre transform** is
$$ I(x) = \sup_{\theta \in \mathbb{R}} \big( \theta x - \Lambda(\theta) \big) , \qquad x \in \mathbb{R} , $$ {#eq:ldev-rate}
with values in $[0, \infty]$. We call $I$ the **rate function** of $X$, or of its law.
:::

::: lean def:ldev-rate
:::

Since $\Lambda(\theta) = \infty$ outside $D_\Lambda$, the supremum is in effect over $D_\Lambda$. The P1 exponent $-\log \inf_{t \ge 0} e^{-ta} M(t)$ is $\sup_{t \ge 0} (ta - \Lambda(t))$, the same supremum over $t \ge 0$ only. Part 3 of the next proposition shows that the two agree when $a$ is above the mean.

::: proposition prop:ldev-rate-properties (Properties of the rate function)
Let $X$ have the cumulant generating function $\Lambda$, with $0$ in the interior of $D_\Lambda$, and let $m = \mathbb{E} X$.

1. $I$ is convex and lower semicontinuous: $I(x) \le \liminf_k I(x_k)$ when $x_k \to x$. Also $I \ge 0$.
2. $I(m) = 0$, and $I(x) > 0$ for $x \ne m$.
3. For $x \ge m$, $I(x) = \sup_{\theta \ge 0} (\theta x - \Lambda(\theta))$, and $I$ is nondecreasing on $[m, \infty)$. For $x \le m$, $I(x) = \sup_{\theta \le 0} (\theta x - \Lambda(\theta))$, and $I$ is nonincreasing on $(-\infty, m]$.
4. If $\theta$ is an interior point of $D_\Lambda$ and $\Lambda'(\theta) = x$, then $I(x) = \theta x - \Lambda(\theta)$.
:::

::: proof
1. For each $\theta \in D_\Lambda$, the function $x \mapsto \theta x - \Lambda(\theta)$ is affine. A supremum of affine functions is convex, and it is lower semicontinuous: if $x_k \to x$, then $\liminf_k I(x_k) \ge \lim_k (\theta x_k - \Lambda(\theta)) = \theta x - \Lambda(\theta)$ for each $\theta$, and we take the supremum over $\theta$. The choice $\theta = 0$ gives $I \ge 0$.
2. By part 4 of @prop:ldev-convex, $\theta m - \Lambda(\theta) \le 0$ for each $\theta$, so $I(m) \le 0$, and $I(m) = 0$. Let $x > m$. Since $\Lambda(0) = 0$ and $\Lambda'(0) = m$, we have $\Lambda(\theta) = \theta m + o(\theta)$, so $\theta x - \Lambda(\theta) = \theta (x - m) + o(\theta) > 0$ for small $\theta > 0$. The case $x < m$ uses small $\theta < 0$.
3. Let $x \ge m$ and $\theta < 0$. Then $\theta x - \Lambda(\theta) \le \theta m - \Lambda(\theta) \le 0$, so the negative $\theta$ do not raise the supremum above the value $0$ at $\theta = 0$. For $m \le x \le y$ and $\theta \ge 0$, $\theta x - \Lambda(\theta) \le \theta y - \Lambda(\theta)$, so $I(x) \le I(y)$. The case $x \le m$ is the same with the signs turned.
4. The function $\theta \mapsto \theta x - \Lambda(\theta)$ is concave by @prop:ldev-convex, and its derivative is $0$ at the interior point $\theta$. A concave function on an interval has its maximum where its derivative is $0$, so the supremum is attained at $\theta$.
:::

::: lean prop:ldev-rate-properties
:::

Part 4 is the method for computing $I$: solve $\Lambda'(\theta) = x$ for $\theta$. Part 3 shows that the exponent of the Chernoff bound is $I(a)$ for $a \ge m$.

## Four rate functions

::: proposition prop:ldev-rate-table (Rate functions of common laws)
The following laws have the cumulant generating function $\Lambda$ and the rate function $I$ shown. Outside the ranges given, $I = \infty$.

| law | $\Lambda(\theta)$ | $I(x)$ | range of $x$ |
| --- | --- | --- | --- |
| Bernoulli with $\mathbb{P}(X = 1) = p$ | $\log(1 - p + p e^\theta)$ | $x \log \frac{x}{p} + (1 - x) \log \frac{1 - x}{1 - p}$ | $0 \le x \le 1$ |
| Poisson, mean $\lambda$ | $\lambda (e^\theta - 1)$ | $x \log \frac{x}{\lambda} - x + \lambda$ | $x \ge 0$ |
| normal, mean $m$, variance $\sigma^2$ | $m\theta + \sigma^2 \theta^2 / 2$ | $(x - m)^2 / (2\sigma^2)$ | $x \in \mathbb{R}$ |
| exponential, rate $\lambda$ | $-\log(1 - \theta/\lambda)$ for $\theta < \lambda$ | $\lambda x - 1 - \log(\lambda x)$ | $x > 0$ |

Here $0 \log 0 = 0$, and the exponential law has $\Lambda(\theta) = \infty$ for $\theta \ge \lambda$.
:::

::: proof
The moment generating functions are $1 - p + pe^\theta$, $e^{\lambda(e^\theta - 1)}$, $e^{m\theta + \sigma^2\theta^2/2}$ and $\lambda/(\lambda - \theta)$ for $\theta < \lambda$ (@def:mgf). For $x$ inside each range, solve $\Lambda'(\theta) = x$ and use part 4 of @prop:ldev-rate-properties.

- Bernoulli, $0 < x < 1$: $pe^\theta/(1 - p + pe^\theta) = x$ gives $e^\theta = \frac{x(1 - p)}{p(1 - x)}$ and $1 - p + pe^\theta = \frac{1 - p}{1 - x}$, as in @ex:lln-chernoff-coin.
- Poisson, $x > 0$: $\lambda e^\theta = x$ gives $\theta = \log(x/\lambda)$, and $\theta x - \lambda(e^\theta - 1) = x \log(x/\lambda) - x + \lambda$.
- Normal: $m + \sigma^2\theta = x$ gives $\theta = (x - m)/\sigma^2$, and $\theta x - \Lambda(\theta) = (x - m)^2/(2\sigma^2)$.
- Exponential, $x > 0$: $1/(\lambda - \theta) = x$ gives $\theta = \lambda - 1/x$, and $\theta x + \log(1 - \theta/\lambda) = \lambda x - 1 - \log(\lambda x)$.

At the ends of the ranges, compute the supremum as a limit. For the Bernoulli law and $x = 1$, $\theta - \log(1 - p + pe^\theta)$ increases to $-\log p$ as $\theta \to \infty$, which is the formula at $x = 1$. The case $x = 0$ is the same with $\theta \to -\infty$, and the Poisson law at $x = 0$ gives $\lambda$ in the limit. Outside the ranges, the variable lies on one side of $x$. If $X \le c < x$ almost surely, then $\theta x - \Lambda(\theta) \ge \theta (x - c) \to \infty$ as $\theta \to \infty$. The case $X \ge c > x$ is the same. For the exponential law and $x = 0$, there is no such $c$, but $-\Lambda(\theta) = \log(1 - \theta/\lambda) \to \infty$ as $\theta \to -\infty$, so again $I(0) = \infty$.
:::

::: lean prop:ldev-rate-table
:::

@fig:ldev-rates draws the four rate functions for laws with the mean $1$ and the variance $1$. The Bernoulli law is moved to the values $0$ and $2$, so that its rate is $I(x/2)$ with $p = \frac12$. All four curves have the form $(x - 1)^2/2$ near $x = 1$. By part 4 of @prop:ldev-rate-properties, $I(\Lambda'(\theta)) = \theta \Lambda'(\theta) - \Lambda(\theta)$. Differentiate in $\theta$: $I'(\Lambda'(\theta)) = \theta$, so $I''(\Lambda'(\theta)) = 1/\Lambda''(\theta)$, and $I''(m) = 1/\sigma^2 = 1$ for each of them. Away from the mean they differ: the bounded law has $I = \infty$ beyond its range, and the exponential law has a slowly growing right tail, of the order $x$ and not $x^2$.

::: figure fig:ldev-rates {fig=p3-ldev-rates width=1.0}
The rate functions of four laws with the mean $1$ and the variance $1$. They are the normal law, the Poisson law with the mean $1$, the exponential law with the rate $1$, and the law with the values $0$ and $2$, each with the probability $\frac12$. They agree to the second order at $x = 1$.
:::

The Go function `Rate` computes $I(x)$ for any $\Lambda$ that a program can evaluate. The map $\theta \mapsto \theta x - \Lambda(\theta)$ is concave, so a golden section search on an interval $[\theta_{\min}, \theta_{\max}]$ finds its maximum. The search keeps four points $a < c < d < b$ and drops the end next to the lower of the two inner values.

::: algorithm alg:ldev-rate (The rate function by a golden section search) {lean="none: checked by the Go tests"}
```go file=examples/P3/largedev/largedev.go region=rate
// Rate returns I(x) = sup over theta in [lo, hi] of theta x - cgf(theta), and
// the theta that attains it. The map theta -> theta x - cgf(theta) is concave,
// so a golden section search finds its maximum. cgf may return +Inf.
func Rate(cgf func(float64) float64, x, lo, hi float64) (float64, float64) {
    g := func(t float64) float64 { return t*x - cgf(t) }
    r := (math.Sqrt(5) - 1) / 2
    a, b := lo, hi
    c, d := b-r*(b-a), a+r*(b-a)
    gc, gd := g(c), g(d)
    for i := 0; i < 200 && b-a > 1e-13; i++ {
        if gc >= gd {
            b, d, gd = d, c, gc
            c = b - r*(b-a)
            gc = g(c)
        } else {
            a, c, gc = c, d, gd
            d = a + r*(b-a)
            gd = g(d)
        }
    }
    t := (a + b) / 2
    return g(t), t
}

```
:::

The tests compare `Rate` with the table for the four laws at several points, and the two agree to $10^{-9}$. The search needs an interval that contains the maximizing $\theta$. For the exponential law the interval must end at $\lambda$, since `CGFExponential` returns $+\infty$ there.

::: check chk:ldev-legendre
1. Let $X$ be uniform on $\{-1, 1\}$. Find $\Lambda$, and show that $I(x) = \frac{1 + x}{2} \log(1 + x) + \frac{1 - x}{2} \log(1 - x)$ for $\lvert x \rvert \le 1$.
2. Let $Y = aX + b$ with $a > 0$. Express $\Lambda_Y$ and $I_Y$ through $\Lambda_X$ and $I_X$.
3. Is $I$ always continuous? Look at the Bernoulli law at $x = 1$.
:::
