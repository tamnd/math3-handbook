---
title: The pendulum and a general series
---

## A period as a series

A pendulum swings between the angles $-\theta_0$ and $\theta_0$. Its angle satisfies $\theta'' = -\frac gL \sin \theta$, and small swings have the period $T_0 = 2\pi \sqrt{L/g}$. For larger swings N5 found the exact period from the energy (@eq:ell-pendulum):
$$ \frac{T}{T_0} = \frac2\pi \, K \Big( \sin \frac{\theta_0}{2} \Big) , \qquad K(k) = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2 \varphi}} \quad (0 \le k < 1) . $$ {#eq:hygf-pendulum}
In this chapter the argument of $K$ is always the *modulus* $k$. Many tables and programs use the parameter $m = k^2$ in its place.

We compute $K$ by a series. The binomial series (@prop:cps-binomial) gives
$$ \frac{1}{\sqrt{1 - k^2 \sin^2 \varphi}} = \sum_{n=0}^{\infty} \frac{(\frac12)_n}{n!} \, k^{2n} \sin^{2n} \varphi , $$
with the Pochhammer symbol $(a)_n = a(a + 1) \cdots (a + n - 1)$ of @eq:gmfn-pochhammer. For $k < 1$ the series converges uniformly in $\varphi$, so we can integrate each term. With $t = \sin^2 \varphi$ and @prop:gz-beta-gamma,
$$ \int_0^{\pi/2} \sin^{2n} \varphi \, d\varphi = \frac12 \int_0^1 t^{n - 1/2} (1 - t)^{-1/2} \, dt = \frac{\Gamma(n + \frac12) \, \Gamma(\frac12)}{2 \, \Gamma(n + 1)} = \frac\pi2 \cdot \frac{(\frac12)_n}{n!} . $$
The result is
$$ \frac2\pi \, K(k) = \sum_{n=0}^{\infty} \bigg( \frac{(\frac12)_n}{n!} \bigg)^2 k^{2n} = 1 + \frac{k^2}{4} + \frac{9 k^4}{64} + \frac{25 k^6}{256} + \cdots , \qquad 0 \le k < 1 . $$ {#eq:hygf-k-series}
All terms are positive, so each partial sum is too small. @fig:hygf-pendulum shows two of them.

::: figure fig:hygf-pendulum {fig=n23-hygf-pendulum width=0.8}
The ratio $T/T_0$ as a function of the amplitude $\theta_0$ from $0^\circ$ to $175^\circ$ (thick). Below it are the partial sums $1 + \frac{k^2}{4}$ and $1 + \frac{k^2}{4} + \frac{9k^4}{64}$ of @eq:hygf-k-series with $k = \sin \frac{\theta_0}{2}$. The dot is the value $1.1803$ at $90^\circ$.
:::

::: example ex:hygf-period (The period at 90 degrees)
For $\theta_0 = 90^\circ$ we have $k^2 = \sin^2 45^\circ = \frac12$. The exact value is $T/T_0 = 1.1803405990$. Two terms of the series give $1 + \frac18 = 1.125$, and three terms give $1.160156$. For small swings $\sin^2 \frac{\theta_0}{2} \approx \frac{\theta_0^2}{4}$, and the series becomes the well-known rule $T/T_0 \approx 1 + \frac{\theta_0^2}{16}$. At $\theta_0 = \frac\pi2$ the rule gives $1.154213$, and its error (rule minus value) is $-0.0261$.

The term with $k^{2n}$ is close to $\frac{2^{-n}}{\pi n}$ here, and 31 terms give an error below $10^{-11}$. For $\theta_0 = 175^\circ$ we have $k^2 = 0.998097$, and the series needs thousands of terms. @sec:hygf-connection finds a better formula for this case.
:::

## The quotient of two terms

What kind of series is @eq:hygf-k-series? The quotient of two neighboring terms is
$$ \frac{\text{term } n + 1}{\text{term } n} = \frac{(n + \frac12)(n + \frac12)}{(n + 1)(n + 1)} \, k^2 . $$
This is a rational function of $n$, times a fixed number. Other series that we know have the same property.

| Function | Series | Quotient of the terms $n + 1$ and $n$ |
| --- | --- | --- |
| $\frac1z \operatorname{Log}(1 + z)$ | $\sum \frac{(-1)^n z^n}{n + 1}$ | $\frac{(n + 1)(n + 1)}{(n + 2)(n + 1)} \cdot (-z)$ |
| $\frac1z \arcsin z$ | $\sum \frac{(1/2)_n}{n!} \cdot \frac{z^{2n}}{2n + 1}$ | $\frac{(n + 1/2)(n + 1/2)}{(n + 3/2)(n + 1)} \cdot z^2$ |
| $(1 - z)^{-a}$ | $\sum \frac{(a)_n}{n!} \, z^n$ | $\frac{(n + a)(n + b)}{(n + b)(n + 1)} \cdot z$ |

In the last row $b$ is any number that is not in $\{0, -1, -2, \dots\}$. One pattern contains the pendulum and the three rows: with three parameters $a$, $b$, $c$ the quotient is
$$ \frac{(n + a)(n + b)}{(n + c)(n + 1)} \cdot z . $$ {#eq:hygf-quotient}
The variable $z$ stands for $k^2$, $-z$, $z^2$ or $z$. If the first term is 1, then the quotients determine the whole series. This gives a function of three parameters and one variable. A theorem about this function is a theorem about logarithms, inverse sines, powers, elliptic integrals and many polynomials at once.

The exponential series has the quotient $\frac{z}{n + 1}$. It has no factor in the numerator, so it is a limit case, and so are the Bessel functions. @sec:hygf-confluent treats a family between the two.

::: check chk:hygf-opening
1. Compute $T/T_0$ for $\theta_0 = 60^\circ$ with three terms of @eq:hygf-k-series.
2. Which $a$, $b$, $c$ belong to the series $\sum_{n \ge 0} \frac{z^n}{2n + 1}$?
3. Is $\sum_{n \ge 0} \frac{z^n}{n^2 + 1}$ a series with a quotient of the form @eq:hygf-quotient? Allow complex parameters and a further factor.
:::
