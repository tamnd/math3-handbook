---
title: "Itô diffusions and their generators"
---

This chapter uses the equations of Chapter 5 whose coefficients do not depend on time.

::: definition def:fkac-ito-diffusion (Itô diffusion)
Let $b : \mathbb{R}^d \to \mathbb{R}^d$ and $\sigma : \mathbb{R}^d \to \mathbb{R}^{d \times m}$ satisfy @eq:ssde-lipschitz with coefficients that do not depend on $t$. For $x \in \mathbb{R}^d$ let $X^x$ be the strong solution (@def:ssde-strong-solution, @thm:ssde-existence) of
$$ dX_t = b(X_t) \, dt + \sigma(X_t) \, dB_t , \qquad X_0 = x . $$ {#eq:fkac-sde}
The family $(X^x)_{x \in \mathbb{R}^d}$ is the **Itô diffusion** with the drift $b$ and the diffusion matrix $a = \sigma \sigma^T$. We write $\mathbb{E}_x F(X)$ for $\mathbb{E} F(X^x)$ and $\mathbb{P}_x$ for the law of $X^x$.
:::

::: definition def:fkac-generator (Generator)
The **generator of a diffusion** with the drift $b$ and the diffusion matrix $a$ is the operator
$$ \begin{aligned} \mathcal{L} f &= \sum_i b_i \partial_i f + \frac12 \sum_{i, j} a_{ij} \partial_{ij} f \\ &= b \cdot \nabla f + \tfrac12 \operatorname{tr}(a \nabla^2 f) \end{aligned} $$ {#eq:fkac-generator}
on functions $f \in C^2(\mathbb{R}^d)$.
:::

This is the operator of @eq:ssde-generator. Itô's formula writes $f(X_t)$ as $f(x) + \int_0^t \mathcal{L} f(X_s) \, ds$ plus a stochastic integral, so $\mathbb{E}_x f(X_h) = f(x) + h \, \mathcal{L} f(x) + o(h)$ when the integral is a martingale. In a step of length $h$ the drift moves the path by about $b(x) h$, and the noise spreads it with the covariance $a(x) h$ (@fig:fkac-generator).

::: figure fig:fkac-generator {fig=p6-fkac-generator width=0.75}
One path of the Ornstein-Uhlenbeck equation $dX = -X \, dt + dB$ from $1.5$ on $[0, 2]$. At the time $0.5$ the arrow is the drift $-X_{0.5} h$ of one step of length $h = 0.25$. The curve on its right is the normal density of the step $X_{0.5} - X_{0.5} h + \sqrt h \, Z$, with the mean at the tip of the arrow and the standard deviation $\sqrt h = 0.5$.
:::

Part 2 of Dynkin's formula, with time in the function, is the form that Sections 12.3 and 12.4 need.

::: theorem thm:fkac-dynkin (Dynkin's formula)
Let $X$ be an Itô diffusion from $x$.

1. Let $f \in C^2_c(\mathbb{R}^d)$, and let $\tau$ be a stopping time with $\mathbb{E}_x \tau < \infty$. Then
$$ \mathbb{E}_x f(X_\tau) = f(x) + \mathbb{E}_x \int_0^\tau \mathcal{L} f(X_s) \, ds . $$ {#eq:fkac-dynkin}
2. Let $f \in C^{1,2}(\mathbb{R} \times \mathbb{R}^d)$ with $f(s, y) = 0$ for all $s$ and all $\lvert y \rvert \ge R$, for some $R$. Let $\tau \le T$ be a bounded stopping time. Then
$$ \begin{aligned} \mathbb{E}_x f(\tau, X_\tau) &= f(0, x) \\ &\quad + \mathbb{E}_x \int_0^\tau (\partial_s + \mathcal{L}) f(s, X_s) \, ds . \end{aligned} $$ {#eq:fkac-dynkin-time}
:::

::: proof
*Part 2.* The brackets of $X$ are $d\langle X^i, X^j \rangle_s = a_{ij}(X_s) \, ds$. Itô's formula with time (@cor:itof-time) gives, almost surely for all $t$,
$$ \begin{aligned} f(t, X_t) &= f(0, x) + \int_0^t (\partial_s + \mathcal{L}) f(s, X_s) \, ds + M_t , \\ M_t &= \int_0^t \nabla_y f(s, X_s) \, \sigma(X_s) \, dB_s . \end{aligned} $$
The derivatives of $f$ vanish for $\lvert y \rvert \ge R$, so they are bounded on $[0, T] \times \mathbb{R}^d$, and $b$, $\sigma$, $a$ are bounded on $\lvert y \rvert \le R$. So the integrand of $M$ and $(\partial_s + \mathcal{L}) f$ are bounded, and $M$ is a square integrable martingale on $[0, T]$ (@thm:itoi-integral, @cor:itoi-isometry). Optional stopping (@thm:ctm-optional-stopping) gives $\mathbb{E} M_\tau = 0$. Put $t = \tau$ and take means.

*Part 1.* Apply part 2 to the function $f$, which does not depend on $s$, and the bounded time $\tau \wedge n$:
$$ \begin{aligned} \mathbb{E}_x f(X_{\tau \wedge n}) &= f(x) \\ &\quad + \mathbb{E}_x \int_0^{\tau \wedge n} \mathcal{L} f(X_s) \, ds . \end{aligned} $$
The absolute value of the $ds$ integral is at most $\tau \sup \lvert \mathcal{L} f \rvert$, which has a finite mean. As $\tau < \infty$ almost surely, $X_{\tau \wedge n} \to X_\tau$, and dominated convergence (@thm:mct-dominated) as $n \to \infty$ gives @eq:fkac-dynkin.
:::

For $b = 0$ and $\sigma = I$ the generator is $\frac12 \Delta$, and part 1 is Dynkin's formula for Brownian motion (@thm:ctm-dynkin), which P4 proved with the heat semigroup.

::: example ex:fkac-generators (Two generators)
Geometric Brownian motion $dX = \mu X \, dt + \sigma X \, dB$ (@eq:ssde-gbm-equation) has $b(x) = \mu x$ and $a(x) = \sigma^2 x^2$, so
$$ \mathcal{L} f(x) = \mu x f'(x) + \tfrac12 \sigma^2 x^2 f''(x) . $$
The Ornstein-Uhlenbeck process $dX = -\theta X \, dt + \sigma \, dB$ (@prop:ssde-ou) has
$$ \mathcal{L} f(x) = -\theta x f'(x) + \tfrac12 \sigma^2 f''(x) . $$
For $f(x) = x^2$ the second generator gives $\mathcal{L} f = -2 \theta x^2 + \sigma^2$. It is negative for $x^2 > \sigma^2/(2\theta)$, the stationary variance of @prop:ssde-ou: far out, the drift pulls $X^2$ down faster than the noise pushes it up.
:::

::: check chk:fkac-generator
1. Write the generator of the planar diffusion $dX = dB^1$, $dY = X \, dB^2$ for two independent Brownian motions, and apply it to $f(x, y) = x^2 y^2$.
2. Why does part 1 of @thm:fkac-dynkin fail for $f(x) = x$, $X = B$ and $\tau = \inf\{t : B_t = 1\}$? Which hypotheses are missing?
:::
