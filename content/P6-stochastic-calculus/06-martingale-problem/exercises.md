---
title: Exercises
---

::: exercise exr:wsol-sgn-start {level=1}
Let $X$ be a Brownian motion from $x \ne 0$ and $B = \int \operatorname{sgn}(X) \, dX$. Show that $(X, B)$ solves $dX_t = \operatorname{sgn}(X_t) \, dB_t$ from $x$, and that every solution from $x$ has the law of $x + W$ with $W$ a Brownian motion from $0$.
:::

::: exercise exr:wsol-reflect-later {level=1}
Let $(X, B)$ solve @eq:wsol-tanaka, and let $\tau = \inf \{ t \ge 1 : X_t = 0 \}$. Show that $Y_t = X_t$ for $t \le \tau$ and $Y_t = -X_t$ for $t > \tau$ is again a solution with the same $B$. So there are infinitely many solutions on one space.
:::

::: exercise exr:wsol-drift-bm {level=1}
Let $\mu \in \mathbb{R}$. Show that the law of $x + \mu t + B_t$ solves the martingale problem for $a = 1$ and $b = \mu$. Then let $\mathbb{P}$ be any solution, and use $f(y) = y$ and $f(y) = y^2$ on $\{\lvert y \rvert \le R\}$ with @thm:wsol-equivalence to find the mean and the variance of $X_t$ under $\mathbb{P}$.
:::

::: exercise exr:wsol-ou-generator {level=1}
For $dX_t = -\theta X_t \, dt + \sigma \, dB_t$ write $\mathcal{L}$, and compute $\mathcal{L} f$ for $f(y) = y^2$ and $f(y) = e^{i u y}$. Use the martingale $M^f$ for $f(y) = y^2$, after a stopping argument, to show that $v(t) = \mathbb{E} X_t^2$ satisfies $v' = -2 \theta v + \sigma^2$, and compare with @prop:ssde-ou.
:::

::: exercise exr:wsol-lipschitz-law {level=2}
Let $b$ and $\sigma$ be Lipschitz. Prove uniqueness in law directly, without @thm:wsol-yamada-watanabe. Show that the Picard iterates of @thm:ssde-existence are $X^{(n)} = F_n(B)$ for Borel maps $F_n \colon C^m \to C^d$ that do not depend on the space, that a limit $F$ exists $\mathbb{W}$-almost surely, and that every weak solution is $F(B)$.
:::

::: exercise exr:wsol-drift-bracket {level=2}
Let $d = 1$ and let $\mathbb{P}$ solve the martingale problem for $(a, b)$. Without @thm:wsol-equivalence, show from $f(y) = y$ and $f(y) = y^2$, cut off outside $[-R, R]$, that $M = X - x - \int b(X) \, ds$ and $M^2 - \int a(X) \, ds$ are local martingales. Conclude that $\langle M \rangle = \int a(X) \, ds$.
:::

::: exercise exr:wsol-time-change {level=2}
Let $d = m = 1$ and let $\sigma$ be Borel with $c \le \sigma \le C$ for constants $c > 0$. Let $X$ solve $dX_t = \sigma(X_t) \, dB_t$ from $x$, and let $W$ be the Brownian motion of @thm:bdg-dds for $X - x$. Show that the clock @eq:bdg-clock of $X - x$ is $T_u = \int_0^u \sigma(x + W_r)^{-2} \, dr$ and that $X_t = x + W_{A_t}$ with $A = T^{-1}$. Conclude that uniqueness in law holds.
:::

::: exercise exr:wsol-kolmogorov-tightness {level=2}
Let $b$ and $\sigma$ be bounded and Borel, and let $X^h$ be the continuous scheme from $x$. Prove @eq:wsol-moment for these coefficients, with a constant that does not depend on $h$, and deduce with the proof of @thm:bmc-kolmogorov-chentsov and @thm:dnsk-tightness that the laws of $X^h$ on $C[0, 1]$ are tight.
:::

::: exercise exr:wsol-ou-laws {level=2}
For the process of @ex:wsol-ou-backward from $x$, use @eq:wsol-conditional to show that $(X_s, X_t)$ is Gaussian for $s < t$, and compute its covariance. Show that the finite-dimensional laws are those of the process of @prop:ssde-ou.
:::

::: exercise exr:wsol-indicator-family {level=2}
For $s \ge 0$ let $X_t = B_t - B_{t \wedge s}$. Show that $X$ solves the equation of @ex:wsol-indicator. Find the law of $X_1$, and conclude that the equation has infinitely many laws of solutions from $0$.
:::

::: exercise exr:wsol-gbm-markov {level=2}
Let $\mu \in \mathbb{R}$, $\nu > 0$, $a(y) = \nu^2 y^2$ and $b(y) = \mu y$ on $\mathbb{R}$. Show that the martingale problem for $(a, b)$ is well posed and that $x \mapsto \mathbb{P}_x(A)$ is Borel. For $\tau$ the first time at the level $2$ from $x = 1$, show with @thm:wsol-strong-markov that $\mathbb{P}(\tau < \infty, X_{\tau + 1} > 4 \mid \mathcal{C}_\tau)$ is a constant on $\{\tau < \infty\}$, and compute it.
:::

::: exercise exr:wsol-bounded-drift {level=2}
Let $d = m = 1$, $\sigma = 1$, and let $b$ be bounded and continuous. Follow the proof of @thm:wsol-existence for the scheme of @def:ssde-euler-maruyama, and show that Step 4 reduces to the fact that $X_t - x - \int_0^t b(X_s) \, ds$ is a Brownian motion. Which step fails if $b$ is only Borel?
:::

::: exercise exr:wsol-c2 {level=3}
Let $a$ and $b$ be bounded and let $\mathbb{P}$ solve the martingale problem. Show that $M^f$ is a martingale for every $f \in C^2(\mathbb{R}^d)$ with bounded first and second derivatives. Approximate $f$ by $f \varphi_R$ with cut-off functions $\varphi_R$, and control $\mathbb{E} \sup_{s \le t} \lvert X_s \rvert^2$.
:::

::: exercise exr:wsol-power {level=3}
Let $0 < \alpha < \frac12$ and $\sigma(y) = \lvert y \rvert^\alpha$. Show that $X = 0$ solves $dX_t = \sigma(X_t) \, dB_t$ from $0$. For a Brownian motion $W$ from $0$ let $T_u = \int_0^u \lvert W_r \rvert^{-2\alpha} \, dr$. Show that $\mathbb{E} T_u < \infty$, that $T$ is strictly increasing, and that $X_t = W_{A_t}$ with $A = T^{-1}$ is a second solution. So uniqueness in law fails.
:::

::: exercise exr:wsol-cir-law {level=3}
For the equation of @ex:ssde-cir, show that uniqueness in law holds by @thm:ssde-yamada and @thm:wsol-yamada-watanabe. Then use the martingale problem with $f(y) = y$, after a stopping argument, to show $\mathbb{E} X_t = \theta + (x - \theta) e^{-\kappa t}$ for every solution.
:::

::: exercise exr:wsol-engelbert-schmidt {level=4}
Let $d = m = 1$ and let $\sigma$ be Borel with $\sigma \ne 0$ and $\sigma^{-2}$ locally integrable. For a Brownian motion $W$ from $0$ let $T_u = \int_0^u \sigma(x + W_r)^{-2} \, dr$. Show that $T_u < \infty$ for all $u$ and that $T_u \to \infty$, and that $X_t = x + W_{A_t}$ with $A = T^{-1}$ is a weak solution of $dX_t = \sigma(X_t) \, dB_t$ with $B = \int \sigma(X)^{-1} \, dX$ [@engelbertschmidt1985].
:::

::: exercise exr:wsol-compute {level=2 compute=true}
Run the scheme for $dX_t = \sin(X_t) \, dt + (2 + \cos X_t) \, dB_t$ from $x = 1$ with $100000$ paths and $h = 2^{-2}, \dots, 2^{-8}$. Estimate $\mathbb{E} X_1$, $\mathbb{E} X_1^2$ and $\mathbb{P}(X_1 \le 1)$ with their standard errors. At which step do the changes fall below two standard errors? Which theorem says that the limit law exists and is unique?
:::

::: exercise exr:wsol-peano-lean {level=2 lean=true}
Prove in Lean with Mathlib that $x(t) = 0$ and $x(t) = t^2/4$ both satisfy $x'(t) = \sqrt{\lvert x(t) \rvert}$ for $t \ge 0$, with $x(0) = 0$. Why does `ODE_solution_unique` not apply?
:::

## Talk about it

- A solution that is a function of $B$ is a recipe that turns noise into a path. A weak solution is only a law. Which questions about a model, such as prices of options or long-run averages, need only the law?
- Tanaka's equation has one law, but no solution is adapted to the completed filtration of $B$. What does this say about simulating it with the scheme from a given path of $B$?
- The martingale problem replaces the equation by a family of martingales. Which other processes, such as Markov chains or jump processes, can be described in the same way?
- Project: change `Euler` in `examples/P6/weaksolutions` to $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$, and compare the law of $X_1$ for several steps with the stationary density $e^{-2 \lvert y \rvert}$.
