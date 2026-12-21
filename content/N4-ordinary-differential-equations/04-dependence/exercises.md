---
title: Exercises
---

::: exercise exr:dep-gronwall-2u {level=1}
Let $u$ be continuous on $[0, 1]$ with $u(t) \le 1 + \int_0^t 2u(s) \, ds$. Show that $u(t) \le e^{2t}$. Find a function for which equality holds, and a function $u \ge 0$ that satisfies the hypothesis with $u(1) = 0$.
:::

::: exercise exr:dep-variational-square {level=1}
Write down the variational equation of $x' = x^2$ along the solution with $x(0) = \xi$, solve it, and compare the result with the derivative of $\varphi_t(\xi) = \xi/(1 - t\xi)$ in $\xi$.
:::

::: exercise exr:dep-divergence {level=1}
Compute the divergence of each field, and decide whether its flow keeps area.

1. $x' = y$, $y' = -x^3$.
2. $x' = x - xy$, $y' = -y + xy$.
3. $x' = -x + y^2$, $y' = -2y$.
:::

::: exercise exr:dep-linear-lambda {level=2}
Consider $x' = -x$, $y' = \lambda y$ with $(x, y)(0) = (\xi, \eta)$. Find the solution, its derivative with respect to $(\xi, \eta)$ and its derivative with respect to $\lambda$. Check that the derivative in $\lambda$ solves @eq:dep-parameter-variational.
:::

::: exercise exr:dep-initial-time {level=2}
Let $\mathbf{f}$ be of class $C^1$, and let $\mathbf{x}(t; t_0, \boldsymbol{\xi})$ be the solution with $\mathbf{x}(t_0) = \boldsymbol{\xi}$. Prove that $\partial \mathbf{x} / \partial t_0 = -X(t)\, \mathbf{f}(t_0, \boldsymbol{\xi})$, where $X$ solves the variational equation with $X(t_0) = I$. Check the formula for $x' = tx$.
:::

::: exercise exr:dep-volume-rate {level=2}
Let $\mathbf{f}$ be of class $C^1$ on $W$, and let $D$ be as in @prop:dep-volume. Prove that $\frac{d}{dt} \operatorname{vol} \varphi_t(D) = \int_{\varphi_t(D)} \operatorname{div} \mathbf{f}$.
:::

::: exercise exr:dep-rk4-lipschitz {level=2}
Let $\mathbf{f}$ satisfy a Lipschitz condition in $\mathbf{y}$ with the constant $L$. Show that the increment function of the classical Runge-Kutta method satisfies one with the constant $\Lambda = L\big(1 + \tfrac12 hL + \tfrac16 h^2L^2 + \tfrac1{24} h^3L^3\big)$.
:::

::: exercise exr:dep-euler-local {level=2}
For Euler's method on $y' = y$, $y(0) = 1$, find the local error $\tau(t, h)$ exactly. Show that the global error at $t = 1$ with $h = 1/N$ is $e - (1 + h)^{1/h}$, and that it is about $\tfrac12 e h$ for small $h$. Compare with @thm:dep-global-error.
:::

::: exercise exr:dep-heun-global {level=2}
For Heun's method on $y' = -y$, $y(0) = 1$, on $[0, 1]$: find $\boldsymbol{\Phi}$ and $\Lambda$, show that the local error is at most $\tfrac16 h^3$, and give the bound of @thm:dep-global-error for $h = 0.1$. Compute the true error at $t = 1$ for $h = 0.1$.
:::

::: exercise exr:dep-damped {level=2}
For $x'' + cx' + kx = 0$, written as a system for $(x, x')$, find $\det D\varphi_t$. A disc of initial states of area $1$ is moved by the flow with $c = 0.5$. What is its area at $t = 4$? Does the answer depend on $k$?
:::

::: exercise exr:dep-second-variation {level=2}
Let $f$ be of class $C^2$ on $\mathbb{R}$, let $x(t; \xi)$ solve $x' = f(x)$, $x(0) = \xi$, and let $X = \partial x/\partial \xi$. Show that $Y = \partial^2 x/\partial \xi^2$ solves $Y' = f'(x) Y + f''(x) X^2$ with $Y(0) = 0$. Check this for $f(x) = x^2$ with @exr:dep-variational-square.
:::

::: exercise exr:dep-order-compute {level=2 compute=true}
Use @alg:dep-order (the function `Order`) to measure the order of the classical Runge-Kutta method for the pendulum on $[0, 10]$ from $(1, 0)$, with $n = 50, 100, 200, 400$. Then measure it for $y' = \sqrt{t}$, $y(0) = 0$ on $[0, 1]$, and explain the result.
:::

::: exercise exr:dep-lean {level=2 lean=true}
In Lean with Mathlib, prove that a function $f$ on $[0, b]$ with $\lVert f(0) \rVert \le 1$ and $\lVert f'(x) \rVert \le 2 \lVert f(x) \rVert$ satisfies $\lVert f(x) \rVert \le e^{2x}$, from `norm_le_gronwallBound_of_norm_deriv_right_le`. Then prove from `discrete_gronwall` that $u_{n+1} \le (1 + h) u_n + C$ with $u_0 = 0$ gives $u_n \le nCe^{nh}$.
:::

::: lean exr:dep-lean
:::

::: exercise exr:dep-gronwall-zero {level=3}
Let $u \ge 0$ be continuous on $[a, b]$ with $u(t) \le \int_a^t \beta(s) u(s) \, ds$, where $\beta \ge 0$ is continuous. Show that $u = 0$. Use this to give a proof of the uniqueness of solutions of $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ for a locally Lipschitz $\mathbf{f}$ that does not use the contraction principle.
:::

::: exercise exr:dep-abel {level=3}
Let $y_1$ and $y_2$ solve $y'' + p(t) y' + q(t) y = 0$ with continuous $p$ and $q$. Show with @lem:dep-det that the Wronskian $w = y_1 y_2' - y_1' y_2$ satisfies $w(t) = w(t_0) \exp\big(-\int_{t_0}^t p\big)$. Deduce that $w$ is either never $0$ or always $0$.
:::

::: exercise exr:dep-variable-steps {level=3}
Let a method of order $p$ with the constants $C$ and $\Lambda$ of @thm:dep-global-error be used with variable steps $h_k = t_{k+1} - t_k \le h$, and with an exact start. Prove that $\lVert \mathbf{y}_k - \mathbf{x}(t_k) \rVert \le (C h^p / \Lambda)\big(e^{\Lambda(t_k - t_0)} - 1\big)$.
:::

::: exercise exr:dep-gronwall-paper {level=4 source=gronwall1919}
Grönwall's note [@gronwall1919] uses the following lemma. If $z$ is continuous on $[x_0, x_0 + h]$ and $0 \le z(x) \le \int_{x_0}^x \big( M z(s) + A \big) \, ds$ with constants $M, A \ge 0$, then $0 \le z(x) \le A h e^{Mh}$. Derive the lemma from @cor:dep-gronwall-affine, and show that the corollary gives a better bound. Then explain how such a lemma bounds the difference quotient $\big(\mathbf{x}(t; \mu + \Delta\mu) - \mathbf{x}(t; \mu)\big)/\Delta\mu$ that the note studies.
:::

::: exercise exr:dep-order-three {level=4 source=hairer1993}
A method with three slopes has $c = (0, \tfrac13, \tfrac23)$, $a_{21} = \tfrac13$, $a_{31} = 0$, $a_{32} = \tfrac23$ and $b = (\tfrac14, 0, \tfrac34)$. Using the conditions of @prop:dep-rk4-order and [@hairer1993, Section II.2], show that it has the order $3$ and not the order $4$. Then apply it to $y' = \lambda y$ and compare $R(z)$ with the Taylor polynomial of $e^z$.
:::
