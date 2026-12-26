---
title: The Poisson kernel
---

The mean value property gives the value of a harmonic function at the centre of a disc from its values on the edge. A weighted mean gives the value at every point of the disc. We work on the unit disc $\mathbb{D} = D(0, 1)$; a change of variable $z \mapsto a + Rz$ moves the results to any disc $D(a, R)$.

## The kernel and its series

Let $u$ be harmonic on an open set that contains $\bar{\mathbb{D}}$, and let $c_n = \frac{1}{2\pi} \int_0^{2\pi} u(e^{it}) e^{-int} \, dt$ for $n \in \mathbb{Z}$. The proof of @thm:harm-poisson-formula below shows that
$$ u(re^{i\theta}) = \sum_{n \in \mathbb{Z}} c_n r^{|n|} e^{in\theta} \qquad (0 \le r < 1) . $$ {#eq:harm-series}
Put the integrals for $c_n$ into this sum, and sum under the integral. The weight that multiplies $u(e^{it})$ is a function of $r$ and $\theta - t$.

::: definition def:harm-poisson-kernel (Poisson kernel)
For $0 \le r < 1$ and $t \in \mathbb{R}$ the **Poisson kernel** is
$$ P_r(t) = \sum_{n \in \mathbb{Z}} r^{|n|} e^{int} = \frac{1 - r^2}{1 - 2r\cos t + r^2} . $$ {#eq:harm-kernel}
:::

::: lean def:harm-poisson-kernel
:::

The series converges absolutely, since $|r^{|n|} e^{int}| = r^{|n|}$. With $w = re^{it}$ it is $1 + 2 \operatorname{Re} \sum_{n \ge 1} w^n = \operatorname{Re} \frac{1 + w}{1 - w}$. Multiply the numerator and the denominator by $1 - \bar w$:
$$ \frac{1 + w}{1 - w} = \frac{1 - |w|^2 + w - \bar w}{|1 - w|^2} , \qquad \operatorname{Re} \frac{1 + w}{1 - w} = \frac{1 - r^2}{1 - 2r \cos t + r^2} . $$
So the two forms in @eq:harm-kernel agree. For $z = re^{i\theta}$ and $\zeta = e^{it}$ this reads
$$ P_r(\theta - t) = \operatorname{Re} \frac{\zeta + z}{\zeta - z} = \frac{1 - |z|^2}{|\zeta - z|^2} . $$ {#eq:harm-kernel-complex}

::: proposition prop:harm-kernel-properties (Properties of the kernel) {lean="none: this library has only the bounds of the kernel, not its integral and its limit"}
Let $0 \le r < 1$.

1. $P_r(t) > 0$, $P_r(-t) = P_r(t)$, and $\frac{1 - r}{1 + r} \le P_r(t) \le \frac{1 + r}{1 - r}$, with the bounds taken at $t = \pi$ and $t = 0$.
2. $\frac{1}{2\pi} \int_{-\pi}^{\pi} P_r(t) \, dt = 1$.
3. For each $\delta \in (0, \pi)$, $\max_{\delta \le |t| \le \pi} P_r(t) \to 0$ as $r \to 1$.
:::

::: proof
1. The numerator is positive, and the denominator is $|1 - re^{it}|^2 > 0$. The denominator lies between $(1 - r)^2$ and $(1 + r)^2$, and $1 - r^2 = (1 - r)(1 + r)$.

2. The series converges uniformly in $t$, so we may integrate term by term. Only the term $n = 0$ has a nonzero integral.

3. For $\delta \le |t| \le \pi$ we have $1 - 2r\cos t + r^2 = (1 - r)^2 + 2r(1 - \cos t) \ge 2r(1 - \cos \delta)$. So $P_r(t) \le (1 - r^2)/(2r(1 - \cos \delta))$, and this tends to $0$.
:::

@fig:harm-poisson-kernel shows the kernel. As $r \to 1$ it keeps the mean $1$ and gathers its mass near $t = 0$. Integrals against $P_r$ then pick out the value at $t = 0$, and this is the content of the next section.

::: figure fig:harm-poisson-kernel {fig=n5-harm-poisson-kernel width=0.6}
The Poisson kernel $P_r(t)$ for $-\pi \le t \le \pi$ and $r = 0.5$, $0.8$ and $0.95$. The peaks at $t = 0$ are $3$, $9$ and $39$. Each curve has the mean $1$, and away from $t = 0$ the curves fall towards $0$ as $r$ grows.
:::

## The Poisson formula

::: theorem thm:harm-poisson-formula (Poisson formula)
Let $u$ be harmonic on an open set that contains $\bar{\mathbb{D}}$. Then for $0 \le r < 1$ and $\theta \in \mathbb{R}$,
$$ u(re^{i\theta}) = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, u(e^{it}) \, dt . $$ {#eq:harm-poisson}
:::

::: proof
The open set contains a disc $D(0, R)$ with $R > 1$, since the closed disc is compact. On it $u = \operatorname{Re} f$ with $f$ holomorphic (@thm:harm-conjugate-exists), and $f(z) = \sum_{n \ge 0} a_n z^n$ for $|z| < R$. By @eq:cif-coefficients on the unit circle, $a_n = \frac{1}{2\pi} \int_0^{2\pi} f(e^{it}) e^{-int} \, dt$. For $n \ge 1$, Cauchy's theorem for the disc (@thm:cint-cauchy-disc) gives
$$ \frac{1}{2\pi} \int_0^{2\pi} f(e^{it}) e^{int} \, dt = \frac{1}{2\pi i} \oint_{|\zeta| = 1} f(\zeta) \zeta^{n - 1} \, d\zeta = 0 . $$
Now $u = (f + \bar f)/2$. So $c_n = a_n/2$ for $n \ge 1$, $c_0 = \operatorname{Re} a_0$ and $c_{-n} = \bar c_n$. Then
$$ u(re^{i\theta}) = \operatorname{Re} \sum_{n \ge 0} a_n r^n e^{in\theta} = \sum_{n \in \mathbb{Z}} c_n r^{|n|} e^{in\theta} , $$
which is @eq:harm-series. Put in the integrals for $c_n$:
$$ u(re^{i\theta}) = \sum_{n \in \mathbb{Z}} \frac{1}{2\pi} \int_0^{2\pi} r^{|n|} e^{in(\theta - t)} u(e^{it}) \, dt = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, u(e^{it}) \, dt . $$
The series for $P_r(\theta - t)$ converges uniformly in $t$, and $u$ is bounded on the circle, so the sum and the integral may be exchanged.
:::

::: lean thm:harm-poisson-formula
:::

At $r = 0$ the kernel is $1$, and the formula is the mean value property. For $r > 0$ the formula weights the values near $e^{i\theta}$ more and the far values less.

The right side of @eq:harm-poisson makes sense for any continuous function on the circle. We write a continuous function on the unit circle as a continuous function $g$ on $\mathbb{R}$ with the period $2\pi$, so that $g(t)$ is the value at $e^{it}$.

::: definition def:harm-poisson-integral (Poisson integral)
Let $g$ be continuous on $\mathbb{R}$ with the period $2\pi$. Its **Poisson integral** is the function on $\mathbb{D}$
$$ P[g](re^{i\theta}) = \frac{1}{2\pi} \int_0^{2\pi} P_r(\theta - t) \, g(t) \, dt . $$
:::

::: lean def:harm-poisson-integral
:::

So @thm:harm-poisson-formula says that $u = P[g]$ with $g(t) = u(e^{it})$. By @eq:harm-kernel-complex the Poisson integral is a real part:
$$ P[g](z) = \operatorname{Re} H[g](z) , \qquad H[g](z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{e^{it} + z}{e^{it} - z} \, g(t) \, dt . $$ {#eq:harm-herglotz}
The integrand is continuous in $(t, z)$ and holomorphic in $z \in \mathbb{D}$. By @prop:cif-integral-holomorphic, $H[g]$ is holomorphic on $\mathbb{D}$, and so $P[g]$ is harmonic on $\mathbb{D}$ by @thm:harm-real-part.

The exchange of sum and integral in the proof works for each continuous $g$. With $c_n = \frac{1}{2\pi} \int_0^{2\pi} g(t) e^{-int} \, dt$ it gives
$$ P[g](re^{i\theta}) = \sum_{n \in \mathbb{Z}} c_n r^{|n|} e^{in\theta} . $$ {#eq:harm-poisson-series}

::: example ex:harm-poisson-cos (Two Poisson integrals)
1. Let $g(t) = \cos t = \frac{1}{2}(e^{it} + e^{-it})$. In @eq:harm-poisson-series only $n = \pm 1$ remain, and $P[g](re^{i\theta}) = r\cos\theta = x$.
2. Let $g(t) = \cos^2 t = \frac{1}{2} + \frac{1}{4}(e^{2it} + e^{-2it})$. Then $P[g](re^{i\theta}) = \frac{1}{2} + \frac{1}{2} r^2 \cos 2\theta = \frac{1}{2} + \frac{1}{2}(x^2 - y^2)$.
:::

::: check chk:harm-poisson
1. Compute $P_{0.5}(0)$, $P_{0.5}(\pi/2)$ and $P_{0.5}(\pi)$.
2. Use @eq:harm-poisson with $u = 1$ to check part 2 of @prop:harm-kernel-properties again.
3. Let $u$ be harmonic near $\bar{\mathbb{D}}$ with $0 \le u \le 1$ on the circle. Show that $0 \le u \le 1$ on $\mathbb{D}$ in two ways: by the maximum principle and by the Poisson formula.
:::
