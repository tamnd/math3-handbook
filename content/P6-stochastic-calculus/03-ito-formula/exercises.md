---
title: Exercises
---

::: exercise exr:itof-cube {level=1}
Write $B_t^3$ by Itô's formula, for a Brownian motion $B$ in $\mathbb{R}$ from $0$. Deduce that $B_t^3 - 3 \int_0^t B_s \, ds$ is a continuous local martingale, and compare with the difference found in @exr:itoi-cube.
:::

::: exercise exr:itof-tb {level=1}
Write $t B_t$ by the product rule @eq:itof-product, and deduce $\int_0^t s \, dB_s = t B_t - \int_0^t B_s \, ds$, the identity of @exr:itoi-parts.
:::

::: exercise exr:itof-exp-b {level=1}
Write $e^{B_t}$ by Itô's formula. Show that $e^{B_t - t/2}$ is a continuous local martingale, once with @cor:itof-time and once with the product rule applied to $e^{B_t}$ and $e^{-t/2}$.
:::

::: exercise exr:itof-independent {level=1}
Let $(B^1, B^2)$ be a Brownian motion in $\mathbb{R}^2$ from $0$. Show that $B^1_t B^2_t = \int_0^t B^1_s \, dB^2_s + \int_0^t B^2_s \, dB^1_s$, with no bracket term, and that $\mathbb{E} (B^1_t B^2_t)^2 = t^2$ in two ways: from the independence of $B^1_t$ and $B^2_t$, and from the isometry.
:::

::: exercise exr:itof-heat-exp {level=2}
Let $g(t, x) = \exp(\theta x - \theta^2 t/2)$.

1. Show that $g$ solves the backward heat equation @eq:itof-backward-heat, and deduce from @prop:itof-heat that $\mathcal{E}(\theta B)$ is a continuous local martingale.
2. Show that $f(t, x) = \cos(\theta x) \, e^{\theta^2 t/2}$ also solves @eq:itof-backward-heat, and that $f(t, B_t)$ is a martingale. Deduce that $\mathbb{E} \cos(\theta B_t) = e^{-\theta^2 t/2}$ for $B_0 = 0$, the characteristic function of $B_t$.
:::

::: exercise exr:itof-hermite-four {level=2}
Let $H_4(t, x) = x^4 - 6t x^2 + 3t^2$.

1. Check that $H_4$ solves @eq:itof-backward-heat, and write $H_4(t, B_t) = \int_0^t (4 B_s^3 - 12 s B_s) \, dB_s$ for $B_0 = 0$.
2. Show with @prop:itof-moments that the four space-time polynomials $H_n(t, B_t)$, $n = 1, \dots, 4$, are martingales, and that $\mathbb{E} H_4(t, B_t)^2 = 24 t^4$.
:::

::: exercise exr:itof-even-moments {level=2}
Prove $\mathbb{E} B_t^{2k} = (2k - 1)!! \, t^k$ a second way: expand both sides of $\mathbb{E} e^{\theta B_t} = e^{\theta^2 t/2}$, from @prop:itof-moments (2), in powers of $\theta$, and justify the exchange of the mean and the sum.
:::

::: exercise exr:itof-exp-bounded {level=2}
Let $H$ be progressive with $\lvert H \rvert \le c$ for a constant $c$, and let $Z = \mathcal{E}(H \cdot B)$ for a Brownian motion $B$ in $\mathbb{R}$.

1. Show that $Z_t^2 \le e^{c^2 t} \, \mathcal{E}(2 H \cdot B)_t$, and deduce $\mathbb{E} Z_t^2 \le e^{c^2 t}$.
2. Deduce that $Z = 1 + \int Z H \, dB$ is a martingale.
:::

::: exercise exr:itof-squared-bessel {level=2}
Let $R$ be a Bessel process of dimension $d \ge 2$ from $r > 0$, so that $dR = dW + \frac{d - 1}{2R} \, dt$ with $\langle W \rangle_t = t$. Derive @eq:itof-squared-bessel for $Z = R^2$ from this equation by Itô's formula, without going back to $B$.
:::

::: exercise exr:itof-bessel-mean {level=2}
Let $B$ be a Brownian motion in $\mathbb{R}^d$ from $x$, and $R = \lvert B \rvert$. Show that $R_t^2 - dt$ is a continuous local martingale, and that it is a martingale. Deduce $\mathbb{E} R_t^2 = \lvert x \rvert^2 + dt$, and compare with $\mathbb{E} R_1^2 = 4.0277$, standard error $0.0504$, which the test `TestBesselMean` of `examples/P6/itoformula` finds for $d = 3$ and $\lvert x \rvert = 1$.
:::

::: exercise exr:itof-annulus-rd {level=2}
Write @eq:itof-annulus explicitly for $d = 2$ and for $d \ge 3$. Let $b \to \infty$ and find the probability that $B$ from $x$ ever reaches the sphere of radius $a < \lvert x \rvert$. Compare with @prop:ctm-recurrence, and give the value for $d = 3$, $a = 1/2$ and $\lvert x \rvert = 1$.
:::

::: exercise exr:itof-log {level=2}
Let $B$ be a Brownian motion in $\mathbb{R}^2$ from $x \ne 0$. Show that $\ln \lvert B_t \rvert$ is a continuous local martingale. Show that $\mathbb{E} \ln \lvert B_t \rvert - \frac12 \ln t \to \mathbb{E} \ln \lvert Z \rvert$ as $t \to \infty$, for a standard normal $Z$ in $\mathbb{R}^2$, and conclude that $\ln \lvert B \rvert$ is not a martingale.
:::

::: exercise exr:itof-inverse-l2 {level=3}
Let $B$ be a Brownian motion in $\mathbb{R}^3$ from $x$ with $\lvert x \rvert = 1$, and $N = 1/\lvert B \rvert$. Show that $\sup_{t \ge 0} \mathbb{E} N_t^2 < \infty$, so that $N$ is uniformly integrable. Since $N$ is not a martingale by @prop:itof-inverse-strict, a uniformly integrable continuous local martingale need not be a martingale.
:::

::: exercise exr:itof-exp-sup {level=3}
Let $B$ be a Brownian motion in $\mathbb{R}$ from $0$, and $Z = \mathcal{E}(B)$. Show that $Z_t \to 0$ almost surely as $t \to \infty$, and that $\mathbb{P}(\sup_{t \ge 0} Z_t \ge a) = 1/a$ for $a \ge 1$. Use the time $T_a$ at which $Z$ first reaches $a$ and the bounded martingale $Z^{T_a}$.
:::

::: exercise exr:itof-taylor {level=3}
Let $f \in C^2(\mathbb{R})$ with $f''$ bounded, and let $B$ be a Brownian motion in $\mathbb{R}$. Prove @eq:itof-one from Taylor's formula along partitions of $[0, t]$ with mesh tending to $0$: the first order sums converge by @prop:itoi-riemann, the second order sums with $(\Delta B)^2$ replaced by $\Delta t$ make an error that tends to $0$ in $L^2$, and the remainder is controlled by the modulus of continuity of $f''$ on the range of the path.
:::

::: exercise exr:itof-c1 {level=4}
Let $f \in C^1(\mathbb{R})$ have an absolutely continuous derivative $f'$ whose derivative $f''$, defined almost everywhere, is bounded. Show that @eq:itof-one holds for a Brownian motion $B$ in $\mathbb{R}$, with any version of $f''$. Apply it to $f(x) = x \lvert x \rvert / 2$.
:::

::: exercise exr:itof-moments-mc {level=2 compute=true}
Estimate $\mathbb{E} B_1^4$ and $\mathbb{E} B_1^6$ from $n = 10^3$, $10^4$, $10^5$ and $10^6$ standard normals, with standard errors. Compare the standard errors with the values $\sqrt{96/n}$ and $\sqrt{10170/n}$ that @prop:itof-moments predicts, and the means with $3$ and $15$.
:::

::: exercise exr:itof-discrete-product {level=2 lean=true}
For sequences $x_0, x_1, \dots$ and $y_0, y_1, \dots$ of reals, prove in Lean with Mathlib the discrete product rule
$$ x_n y_n - x_0 y_0 = \sum_{k < n} \bigl( x_k (y_{k+1} - y_k) + y_k (x_{k+1} - x_k) + (x_{k+1} - x_k)(y_{k+1} - y_k) \bigr) . $$
:::

## Talk about it

- The rule $(dB)^2 = dt$ is often the first thing a student of finance learns about Itô's formula. What is lost if it is read as a statement about one increment, and not about sums of many?
- A stock that follows $\mathcal{E}(\sigma B)$ has mean $1$ at all times, yet almost every path tends to $0$. How would you explain this to someone who holds the stock for a long time?
- Brownian motion in the plane never hits a given point, yet it comes arbitrarily close to it. Which functions of @sec:itof-bessel show each of these facts?
- Project: with `BesselPath` of `examples/P6/itoformula`, estimate $\mathbb{E} R_t^{-1}$ for the Bessel process of dimension $3$ from $1$ at several times, and compare with the formula for the mean of $1/\lvert B_t \rvert$ in @eq:qvs-inverse-norm-mean.
