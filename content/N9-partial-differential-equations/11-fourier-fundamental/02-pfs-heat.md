---
title: Heat
---

## One flash of heat

Let the body $\mathbb{R}^n$ be cold up to the time $0$. At this time one unit of heat appears at the point $0$. The temperature is then $K_t(x)$, with the [[heat-kernel|heat kernel]] $K_t(x) = (4\pi t)^{-n/2} e^{-|x|^2/(4t)}$ of @prop:pht-kernel. In space and time this is one function
$$ E(x, t) = K_t(x) \ \text{ for } t > 0 , \qquad E(x, t) = 0 \ \text{ for } t \le 0 . $$ {#eq:pfs-heat}
Since $\int K_t \, dx = 1$ for each $t > 0$, the integral of $E$ over $\mathbb{R}^n \times (-T, T)$ is $T$. So $E$ is locally integrable and defines a tempered distribution.

::: proposition prop:pfs-heat (The fundamental solution of the heat operator)
1. The function $E$ of @eq:pfs-heat satisfies $(\partial_t - \Delta)E = \delta$ on $\mathbb{R}^n \times \mathbb{R}$.
2. For $f \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$ the function
$$ (E * f)(x, t) = \int_{-\infty}^t \int_{\mathbb{R}^n} K_{t-s}(x - y) \, f(y, s) \, dy \, ds $$ {#eq:pfs-heat-source}
is smooth and solves $u_t = \Delta u + f$.
:::

Part 2 follows from part 1 and @prop:lcvx-solve. For part 1 we must show that $\langle E, -\varphi_t - \Delta\varphi \rangle = \varphi(0, 0)$ for each test function $\varphi$. After the transform in $x$ this is one integration by parts in $t$ for each $\xi$. @exr:pfs-heat-proof asks for the steps. On the line N7 has it with an integral over $t > \varepsilon$ (@exr:lcvx-heat).

If $f = 0$ for $t < 0$, then @eq:pfs-heat-source is Duhamel's formula @eq:pht-duhamel. Chapter 5 added up starts at the times $s$. Now one statement, $(\partial_t - \Delta)E = \delta$, contains the principle: the source $f$ is a sum of flashes at the points $(y, s)$, and each flash has the effect $E(x - y, t - s)$. An initial temperature $g$ is a source too, one that acts at the time $0$ only. For continuous bounded $g$ let $u = K_t * g$ for $t > 0$ and $u = 0$ for $t \le 0$. Then $u_t - \Delta u$ is the distribution $\varphi \mapsto \int g(x) \varphi(x, 0) \, dx$ on $\mathbb{R}^n \times \mathbb{R}$. To see this, integrate by parts over $t > \varepsilon$ and let $\varepsilon \to 0$.

::: example ex:pfs-heat-transform (The heat kernel by a transform in all variables)
We find $E$ from the division, with the dual variables $(\xi, \tau)$ of $(x, t)$. The symbol of $\partial_t - \Delta$ is $2\pi i \tau + 4\pi^2|\xi|^2$, and its only real zero is $(0, 0)$. The reciprocal is integrable near this point. For $|\xi| \le 1$ and $|\tau| \le 1$ we have $|2\pi i\tau + 4\pi^2|\xi|^2| \ge |\tau| + |\xi|^2$ up to a constant factor. The integral of the reciprocal over $\tau$ is at most a constant times $1 + \log\frac{1}{|\xi|}$, which is integrable over $\xi$. For large $(\xi, \tau)$ the reciprocal is bounded. So it is a tempered distribution, and it is the transform of a tempered fundamental solution.

Which one? For $\xi \ne 0$
$$ \frac{1}{2\pi i \tau + 4\pi^2|\xi|^2} = \int_0^\infty e^{-4\pi^2 t|\xi|^2} \, e^{-2\pi i t\tau} \, dt . $$
This is the transform in $t$ of the function that is $e^{-4\pi^2 t|\xi|^2}$ for $t > 0$ and $0$ for $t \le 0$. By @thm:ftr-gaussian, with $4\pi t$ in place of $\delta$, the function $K_t$ has the transform $e^{-4\pi^2 t|\xi|^2}$ in $x$. So the inverse transform in both variables is $E$. The past of $E$ is empty because the zero of $2\pi i\tau + 4\pi^2|\xi|^2$ in $\tau$ lies on one side of the real line.
:::

## Is there only one?

A fundamental solution of an evolution equation should have no past.

::: definition def:pfs-forward (Forward fundamental solution)
Let $L$ be a differential operator with constant coefficients on $\mathbb{R}^n \times \mathbb{R}$. A **forward fundamental solution** of $L$ is a distribution $E$ with $LE = \delta$ and with support in the half-space $\{ (x, t) : t \ge 0 \}$.
:::

For the heat operator this does not determine $E$. Tychonoff's function (@thm:pht-tychonoff) solves $u_t = u_{xx}$, is smooth on $\mathbb{R}^2$, is $0$ for $t \le 0$ and is not $0$ for $t > 0$. So $E + u$ is another forward fundamental solution. It is not tempered: $E$ is the only tempered one (@exr:pfs-difference). For the wave equation the situation is better.

::: check chk:pfs-heat
1. Which $E$ belongs to the operator $\partial_t - \kappa\Delta$ with $\kappa > 0$?
2. Give the fundamental solution of $-\partial_t - \Delta$ with support in $t \le 0$.
3. Where is $E$ of @eq:pfs-heat not continuous?
:::
