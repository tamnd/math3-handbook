---
title: Waves that cancel
---

## Two integrals

Compare two phases on $[-1, 1]$. For the phase $x$ we can integrate:
$$ \int_{-1}^1 e^{i\lambda x} \, dx = \frac{2 \sin\lambda}{\lambda} . $$ {#eq:hos-linear}
The wave has the length $\frac{2\pi}{\lambda}$ everywhere, and each full wave has the integral $0$. Only the ends of the interval remain, and they give the size $\frac1\lambda$.

For the phase $x^2$ let $F(u) = \int_0^u e^{it^2} \, dt$. The change of variables $t = \sqrt\lambda \, x$ gives
$$ I(\lambda) = \int_{-1}^1 e^{i\lambda x^2} \, dx = \frac{2}{\sqrt\lambda} \, F(\sqrt\lambda) . $$ {#eq:hos-fresnel}
So we must know $F(u)$ for large $u$. Here is a first case of the integration by parts that we use in the whole chapter. For $0 < u < v$
$$ \int_u^v e^{it^2} \, dt = \int_u^v \frac{1}{2it} \, \frac{d}{dt} \big( e^{it^2} \big) \, dt = \Big[ \frac{e^{it^2}}{2it} \Big]_u^v + \int_u^v \frac{e^{it^2}}{2it^2} \, dt . $$
The modulus of the right side is at most $\frac{1}{2u} + \frac{1}{2v} + \frac12 \big( \frac1u - \frac1v \big) = \frac1u$. So $F(v)$ has a limit $F(\infty)$ for $v \to \infty$, and $|F(\infty) - F(u)| \le \frac1u$. By @prop:res-fresnel the limit is $\sqrt{\frac\pi8} \, (1 + i) = \frac{\sqrt\pi}{2} \, e^{i\pi/4}$. We have proved
$$ \big| I(\lambda) - \sqrt{\pi/\lambda} \, e^{i\pi/4} \big| \le \frac2\lambda \qquad (\lambda > 0) . $$ {#eq:hos-fresnel-size}

The integral of $e^{i\lambda x^2}$ has the size $\lambda^{-1/2}$, and this is much larger than $\frac1\lambda$. @fig:hos-cancel shows the reason. At $x = 0$ the phase $x^2$ has the derivative $0$, so the wave is long there. For $|x| \le \lambda^{-1/2}$ the phase $\lambda x^2$ changes by at most $1$, and the numbers $e^{i\lambda x^2}$ point in almost one direction. Farther out the waves become short and cancel.

::: figure fig:hos-cancel {fig=n13-hos-cancel width=0.9}
The real part of $e^{i\lambda x^2}$ on $[-1, 1]$ for $\lambda = 50$. In the zone $|x| \le \lambda^{-1/2} = 0.141$ (shaded) the phase changes by at most $1$. Outside this zone the positive and the negative waves cancel.
:::

::: example ex:hos-size (Three sizes)
1. For $\lambda = 100$ the main term of @eq:hos-fresnel-size has the modulus $\sqrt{\frac{\pi}{100}} = 0.1772$. The integral in @eq:hos-linear has the modulus $\frac{2 |{\sin 100}|}{100} = 0.0101$.
2. The rule of the zone predicts sizes. For the phase $x^k$ with $k \ge 2$ the zone where $\lambda |x|^k \le 1$ has the length $2 \lambda^{-1/k}$, and the integral has this order (@exr:hos-quartic).
3. For $a \ne 0$ the phase $(x - a)^2 = x^2 - 2ax + a^2$ has its zone at $x = a$. So the place of the zone is given by the derivative of the phase, and not by its size.
:::

## Integrals that converge only as limits

The function $e^{it^2}$ is not integrable on $\mathbb{R}$, because its modulus is $1$. The number $F(\infty)$ is an *improper integral*: it is the limit of the integrals over $[0, v]$ for $v \to \infty$. In the same way
$$ \int_{-\infty}^\infty e^{i\lambda x^2} \, dx = \lim_{u, v \to \infty} \int_{-u}^v e^{i\lambda x^2} \, dx = \sqrt{\pi/\lambda} \, e^{i\pi/4} . $$ {#eq:hos-improper}
The rules for absolutely convergent integrals, such as dominated convergence, do not hold for improper integrals. So we work with finite intervals or with amplitudes of compact support, prove bounds that do not depend on the interval, and take the limit at the end. When $\lambda$ also tends to infinity, the limit in the interval comes first, for fixed $\lambda$.

::: check chk:hos-opening
1. For which $x$ does the phase $\lambda x^2$ differ from its value at $x = 1$ by at most $1$, for large $\lambda$? Compare the length of this zone with $\lambda^{-1/2}$.
2. Use @eq:hos-improper to find $\int_{-\infty}^\infty e^{i\lambda (x^2 + 2x)} \, dx$ as an improper integral.
3. Why does @eq:hos-fresnel-size say nothing for small $\lambda$?
:::
