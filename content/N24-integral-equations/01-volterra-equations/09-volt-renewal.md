---
title: The renewal theorem for a density
---

We return to the lamps, now with any life that has a density and a finite mean. In this section $f$ is a measurable function on $(0, \infty)$ with
$$ f \ge 0 , \qquad \int_0^\infty f(t) \, dt = 1 , \qquad \mu = \int_0^\infty t f(t) \, dt < \infty . $$ {#eq:volt-life}
So $\mu > 0$ is the mean life.

::: definition def:volt-renewal-density (Renewal density) {lean="none: Mathlib has no renewal theory"}
The **renewal density** of $f$ is the resolvent $h$ of $f$, the only function in $L^1_{\mathrm{loc}}$ with $h = f + f * h$.
:::

The iteration in the proof of @prop:volt-convolution-resolvent gives $h = f + f * f + f * f * f + \cdots$, with convergence in $L^1(0, T)$ for each $T$. The term $f^{*n}$ is the density of the sum of $n$ independent lives, so of the time of replacement number $n$. The integral of $h$ over an interval is the mean number of replacements in it.

We want the limit of $h$. The theorem of Paley and Wiener does not apply to $f$, since $1 - \hat f(0) = 1 - \int f = 0$. This must be so: a function $h$ with the limit $\frac1\mu$ is not integrable. The idea is to divide the zero out. Let
$$ G(t) = \int_t^\infty f(s) \, ds , \qquad t \ge 0 . $$ {#eq:volt-tail}
This is the probability that a bulb lives longer than $t$. By Tonelli's theorem $\int_0^\infty G(t) \, dt = \int_0^\infty s f(s) \, ds = \mu$. So $G \in L^1$, and this is the place where the finite mean is used.

::: theorem thm:volt-renewal (Renewal theorem for a density) {lean="none: Mathlib has no renewal theory"}
Let $f$ satisfy @eq:volt-life, and let $h$ be its renewal density.

1. There is a function $p \in L^1(0, \infty)$ with $\int_0^\infty p(t) \, dt = \frac1\mu$ and
$$ h(t) = p(t) + \int_0^t p(s) \, ds \quad \text{for almost every } t > 0 . $$ {#eq:volt-renewal}
2. For each $\ell > 0$, $\int_t^{t + \ell} h(s) \, ds \to \frac{\ell}{\mu}$ as $t \to \infty$.
3. Let $f$ be bounded, and take the version of $h$ for which $h = f + f * h$ holds at every $t > 0$. Then $h(t) - f(t) \to \frac1\mu$ as $t \to \infty$. So $h(t) \to \frac1\mu$ if and only if $f(t) \to 0$.
:::

::: proof
*A kernel without the zero.* For $\operatorname{Re} z \ge 0$ and $z \ne 0$, Fubini's theorem gives
$$ \hat G(z) = \int_0^\infty f(s) \int_0^s e^{-zt} \, dt \, ds = \int_0^\infty f(s) \, \frac{1 - e^{-zs}}{z} \, ds = \frac{1 - \hat f(z)}{z} . $$
So $z \hat G(z) = 1 - \hat f(z)$, and this is true for $z = 0$ too. Let $c = f - G$. This is a function in $L^1$, and
$$ 1 - \hat c(z) = 1 - \hat f(z) + \hat G(z) = (1 + z) \, \hat G(z) \qquad (\operatorname{Re} z \ge 0) . $$ {#eq:volt-renewal-factor}

*There is no zero.* We have $1 + z \ne 0$ and $\hat G(0) = \mu > 0$. Let $\operatorname{Re} z \ge 0$, $z \ne 0$ and $\hat G(z) = 0$. Then $\hat f(z) = 1$, and the real part of this equation is
$$ \int_0^\infty f(t) \, \big( 1 - \operatorname{Re} e^{-zt} \big) \, dt = 0 . $$
The integrand is not negative, because $|e^{-zt}| \le 1$. So $f(t) = 0$ for almost every $t$ with $\operatorname{Re} e^{-zt} \ne 1$. Let $z = x + iy$. The equation $e^{-xt} \cos yt = 1$ with $t > 0$ needs $x = 0$ and $yt \in 2\pi\mathbb{Z}$. For $z \ne 0$ this is true for a countable set of $t$ at most. So $f = 0$ almost everywhere, and this contradicts $\int f = 1$.

*The function $p$.* By @thm:volt-paley-wiener the resolvent $q$ of $c$ is in $L^1$, and $(1 - \hat c)(1 + \hat q) = 1$ for $\operatorname{Re} z \ge 0$. Let $p = f + f * q \in L^1$. Then
$$ \hat p(z) = \hat f(z) \, (1 + \hat q(z)) = \frac{\hat f(z)}{(1 + z) \, \hat G(z)} . $$ {#eq:volt-renewal-p}
At $z = 0$ this says $\int_0^\infty p = \hat p(0) = \frac1\mu$.

*Part 1.* Let $H(t) = p(t) + \int_0^t p(s) \, ds$. For $\operatorname{Re} z > 0$ the transform of $\int_0^t p = (1 * p)(t)$ is $\frac{\hat p(z)}{z}$. So
$$ \hat H(z) = \frac{1 + z}{z} \, \hat p(z) = \frac{\hat f(z)}{z \, \hat G(z)} = \frac{\hat f(z)}{1 - \hat f(z)} . $$
For $c_0 > 0$ we have $\int_0^\infty e^{-c_0 t} f(t) \, dt < 1$. So part 3 of @prop:volt-convolution-resolvent says that $\hat h = \hat f / (1 - \hat f)$ for $\operatorname{Re} z \ge c_0$. The two transforms are equal, and therefore $h = H$ almost everywhere.

*Part 2.* Let $P(t) = \int_0^t p(s) \, ds$, so $P(t) \to \frac1\mu$. Then $\int_t^{t+\ell} h = P(t + \ell) - P(t) + \int_t^{t + \ell} P(s) \, ds$. The difference tends to 0, and the last integral tends to $\frac\ell\mu$.

*Part 3.* First we show that $f * q$ is continuous and tends to 0. Let $\varepsilon > 0$, and let $q_0$ be a step function that is 0 outside $(0, A)$ with $\lVert q - q_0 \rVert_1 < \varepsilon$. Then
$$ |(f * q)(t)| \le \varepsilon \sup f + \sup |q_0| \int_{t - A}^t f(s) \, ds \qquad (t > A) , $$
and the last integral tends to 0 since $f$ is integrable. So $f * q \to 0$. In the same way $f * q_0$ is continuous, since $\int_0^t f$ is, and $f * q$ is the uniform limit of such functions. Let $H = f + f * q + P$ at every $t > 0$. The functions $H - f = f * q + P$ and $f * H$ are continuous, and they are equal almost everywhere, since $H = h$ almost everywhere and $h = f + f * h$. So $H = f + f * H$ at every $t$, and $H$ is the version in the claim. Now $H(t) - f(t) = (f * q)(t) + P(t) \to \frac1\mu$.
:::

The condition $f(t) \to 0$ in part 3 cannot be dropped, because $h \ge f$. A bounded density need not tend to 0. For example, $f$ can have the value 1 on short intervals near $1, 2, 3, \dots$ whose lengths have a small sum. Then $h$ has a peak at each of them, and it has no limit. The integrals in part 2 do not see such peaks.

::: example ex:volt-renewal-lamps (All steps for the lamps)
Let $f(t) = t e^{-t}$, with $\mu = 2$. Then $G(t) = (1 + t) e^{-t}$ and $\hat G(z) = \frac{1}{1 + z} + \frac{1}{(1 + z)^2} = \frac{2 + z}{(1 + z)^2}$. So $1 - \hat c(z) = \frac{2 + z}{1 + z}$, with no zero for $\operatorname{Re} z \ge 0$. Its reciprocal is $1 - \frac{1}{2 + z}$, so $q(t) = -e^{-2t}$. By @eq:volt-renewal-p
$$ \hat p(z) = \frac{1}{(1 + z)(2 + z)} , \qquad p(t) = e^{-t} - e^{-2t} , \qquad \int_0^\infty p(t) \, dt = 1 - \frac12 = \frac12 . $$
Now $h(t) = p(t) + \int_0^t p = \big( e^{-t} - e^{-2t} \big) + \big( \frac12 - e^{-t} + \frac12 e^{-2t} \big) = \frac12 (1 - e^{-2t})$. These are the numbers of the table in @sec:volt-opening.
:::

@fig:volt-renewal shows three laws with the same mean. The last one is close to a constant life, and its rate has strong waves at first. The limit is the same for all three.

::: figure fig:volt-renewal {fig=n24-volt-renewal width=0.8}
The renewal density $h$ for a life that is the sum of $n$ independent exponential times with the rate $\frac n2$. The mean is 2 for each $n$. For $n = 1$ the rate is constant (dashed). For $n = 12$ the first replacements are nearly together at the time 2, and it takes some time until the bulbs forget it.
:::

*Laws without a density.* A life that is always 2 has no renewal density, and its replacements never spread. More generally, let all values of the life lie on a lattice $\{d, 2d, 3d, \dots\}$. Then all replacements lie on it too. *Blackwell's theorem*, stated here and in P4 (@thm:renw-blackwell), says that this is the only exception. For each other law with the mean $\mu \le \infty$, the mean number of replacements in $(t, t + \ell]$ tends to $\frac\ell\mu$, where $\frac{1}{\infty} = 0$. Part 2 above is the case of a density with a finite mean.

::: check chk:volt-renewal
1. Let $f(t) = \lambda e^{-\lambda t}$ with $\lambda > 0$. Compute $G$, $c$, $q$ and $p$ for $\lambda = 1$, and $h$ for each $\lambda$.
2. Where does the proof use that the life has a density? What happens to $\hat f(z) = 1$ if the life is always 2 and $\hat f(z)$ is replaced by $e^{-2z}$?
3. A bulb lives between 1 and 3 units of time, with the density $\frac12$ there. What is the limit of $h$?
:::
