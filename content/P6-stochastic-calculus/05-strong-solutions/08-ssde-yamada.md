---
title: "Hölder coefficients"
---

Models of interest rates and of populations use the noise $\sigma \sqrt{X_t} \, dB_t$, whose size is the square root of the state. The function $\sqrt x$ is not Lipschitz at $0$, and Section 5.3 does not apply. For an ordinary equation this loss is serious: $x' = \sqrt{\lvert x \rvert}$ from $x(0) = 0$ has the solution $0$, and for each $c \ge 0$ also the solution $x_c(t) = (t - c)^2/4$ for $t \ge c$ and $0$ before, since $x_c' = (t - c)/2 = \sqrt{x_c}$ (@fig:ssde-sqrt). In the diffusion coefficient, and in dimension one, the square root does no such harm.

::: figure fig:ssde-sqrt {fig=p6-ssde-sqrt width=0.85}
Solutions of $x' = \sqrt{\lvert x \rvert}$ from $x(0) = 0$ on $[0, 3]$: the solution $0$ (thick) and the solutions $x_c$ that leave $0$ at the times $c = 0, 0.5, 1, 1.5, 2$ (thin). Every point $(t, y)$ with $0 \le y \le t^2/4$ lies on the solution $x_c$ with $c = t - 2\sqrt y$.
:::

::: theorem thm:ssde-yamada (Yamada and Watanabe)
Let $d = m = 1$. Suppose that $\lvert b(t, x) - b(t, y) \rvert \le K \lvert x - y \rvert$ and $\lvert \sigma(t, x) - \sigma(t, y) \rvert \le h(\lvert x - y \rvert)$ for all $t$, $x$ and $y$, where $h : [0, \infty) \to [0, \infty)$ is increasing with $h(0) = 0$ and
$$ \int_0^\varepsilon \frac{du}{h(u)^2} = \infty \quad \text{for every } \varepsilon > 0 . $$ {#eq:ssde-osgood}
Then pathwise uniqueness holds for @eq:ssde-sde.
:::

::: proof
First, $h(u) \to 0$ as $u \downarrow 0$, since otherwise $h \ge c > 0$ near $0$ and the integral @eq:ssde-osgood would be finite. So $\sigma$ is continuous in $x$.

*The functions $\varphi_k$.* Let $a_0 = 1$, and choose $a_1 > a_2 > \dots$ with $\int_{a_k}^{a_{k - 1}} h(u)^{-2} \, du = k$, which is possible by @eq:ssde-osgood. Then $a_k \downarrow 0$. Let $\psi_k$ be a continuous function with support in $(a_k, a_{k - 1})$, with $0 \le \psi_k(u) \le 2/(k h(u)^2)$ and $\int \psi_k = 1$. It exists, since the bound has the integral $2$ over the interval. Let
$$ \varphi_k(x) = \int_0^{\lvert x \rvert} \int_0^y \psi_k(u) \, du \, dy . $$
Then $\varphi_k$ is in $C^2$, with $\lvert \varphi_k' \rvert \le 1$ and $\varphi_k''(x) = \psi_k(\lvert x \rvert)$, and $\lvert x \rvert - a_{k - 1} \le \varphi_k(x) \le \lvert x \rvert$. So $\varphi_k(x) \to \lvert x \rvert$.

*The estimate.* Let $X$ and $X'$ be strong solutions with the same $B$ and the same start, let $\tau = \inf \{ t : \lvert X_t \rvert \ge N \text{ or } \lvert X'_t \rvert \ge N \}$, and let $\Delta_t = X_{t \wedge \tau} - X'_{t \wedge \tau}$. Write $\delta b_s = b(s, X_s) - b(s, X'_s)$ and $\delta \sigma_s = \sigma(s, X_s) - \sigma(s, X'_s)$. Itô's formula (@thm:itof-ito) for $\varphi_k(\Delta_t)$ gives
$$ \varphi_k(\Delta_t) = \int_0^{t \wedge \tau} \varphi_k'(\Delta_s) \, \delta b_s \, ds + \int_0^{t \wedge \tau} \varphi_k'(\Delta_s) \, \delta \sigma_s \, dB_s + \frac12 \int_0^{t \wedge \tau} \psi_k(\lvert \Delta_s \rvert) \, \delta \sigma_s^2 \, ds . $$
The middle integrand is bounded, since $\sigma$ is continuous and the paths stay in $[-N, N]$, so the middle term has mean $0$. In the last term $\delta \sigma_s^2 \le h(\lvert \Delta_s \rvert)^2$, so the integrand is at most $\frac12 \cdot 2/k = 1/k$. In the first term the integrand is at most $K \lvert \Delta_s \rvert$. Hence
$$ \mathbb{E} \varphi_k(\Delta_t) \le K \int_0^t \mathbb{E} \lvert \Delta_s \rvert \, ds + \frac{t}{k} . $$
As $k \to \infty$, $\mathbb{E} \lvert \Delta_t \rvert \le K \int_0^t \mathbb{E} \lvert \Delta_s \rvert \, ds$ by dominated convergence, since $\lvert \Delta \rvert \le 2N$. @lem:ssde-gronwall with $a = 0$ gives $\Delta = 0$, and as $N \to \infty$ the two solutions agree.
:::

The functions $\varphi_k$ smooth the absolute value, and the argument is special to dimension one. The function $h(u) = C u^\alpha$ satisfies @eq:ssde-osgood exactly when $\alpha \ge \frac12$, and @exr:ssde-holder-alpha shows that $\frac12$ is the right threshold. The drift must stay Lipschitz: the example $x' = \sqrt{\lvert x \rvert}$ above is the case $\sigma = 0$.

::: example ex:ssde-cir (The equation of Cox, Ingersoll and Ross)
Let $\kappa, \theta, \sigma > 0$, and consider
$$ dX_t = \kappa (\theta - X_t) \, dt + \sigma \sqrt{\lvert X_t \rvert} \, dB_t , \qquad X_0 = x \ge 0 . $$ {#eq:ssde-cir}
The drift is Lipschitz, and $\lvert \sigma \sqrt{\lvert x \rvert} - \sigma \sqrt{\lvert y \rvert} \rvert \le \sigma \sqrt{\lvert x - y \rvert}$, so @thm:ssde-yamada with $h(u) = \sigma \sqrt u$ gives pathwise uniqueness. Chapter 6 proves that a solution exists. It stays in $[0, \infty)$, which is stated here without proof. The squared Bessel process of @def:itof-bessel solves $dZ = d \, dt + 2 \sqrt Z \, dW$, with a constant drift, and the theorem with $h(u) = 2 \sqrt u$ makes it pathwise unique too.

Does the solution reach $0$? On $(0, \infty)$ look for a function $s$ with $\mathcal{L} s = 0$, that is $\frac12 \sigma^2 x \, s''(x) + \kappa(\theta - x) s'(x) = 0$. With $\nu = 2\kappa\theta/\sigma^2$ its solution is
$$ s'(x) = x^{-\nu} e^{2\kappa x/\sigma^2} . $$
By Itô's formula $s(X_t)$ is a local martingale while $X$ stays in an interval $[a, b]$ with $0 < a < x < b$, so the solution leaves the interval at $a$ with the probability $(s(b) - s(x))/(s(b) - s(a))$. As $a \downarrow 0$ this tends to $0$ if $s(0+) = -\infty$, that is, if $\int_0 x^{-\nu} \, dx = \infty$, which means $\nu \ge 1$, or $2 \kappa \theta \ge \sigma^2$. For $\kappa = \theta = 1$ the value $\sigma = 1$ gives $\nu = 2$, and the solution never reaches $0$. The value $\sigma = 2$ gives $\nu = \frac12$, and the solution touches $0$ again and again (@fig:ssde-cir). @exr:ssde-cir-feller completes the argument.
:::

::: figure fig:ssde-cir {fig=p6-ssde-cir width=0.95}
Paths of the equation of Cox, Ingersoll and Ross with $\kappa = \theta = 1$ from $1$ on $[0, 5]$, drawn from the exact transition law. (a) $\sigma = 1$, so $2\kappa\theta \ge \sigma^2$: the paths stay away from $0$. (b) $\sigma = 2$: the paths come down to $0$ and leave it again.
:::

::: check chk:ssde-yamada
1. Does $h(u) = u \log(1/u)$ for small $u$ satisfy @eq:ssde-osgood?
2. Why does the proof of @thm:ssde-yamada not need $\mathbb{E} \lvert X_0 \rvert^2 < \infty$?
:::
