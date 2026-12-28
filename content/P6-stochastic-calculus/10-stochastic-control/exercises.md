---
title: Exercises
---

::: exercise exr:hjb-merton-number {level=1}
For $\mu = 0.1$, $r = 0.03$, $\sigma = 0.25$ and $\gamma = 3$, find the optimal fraction $\pi^*$ and the rate $\lambda$ of @thm:hjb-merton. Is $\pi^*$ larger or smaller than $0.75$ of @ex:hjb-fraction, and why?
:::

::: exercise exr:hjb-write-equation {level=1}
Write @eq:hjb-hjb for $dX = u \, dt + dB$ with the cost $\mathbb{E} \int_t^T (X_s^2 + u_s^2) \, ds$, find the minimizing $u$ in terms of $\partial_x w$, and use @thm:hjb-lqr to find $v$ and the optimal feedback.
:::

::: exercise exr:hjb-put-level {level=1}
Find the exercise level $x^*$ and the value $V(100)$ of the perpetual American put with $r = 0.03$, $\sigma = 0.3$ and $K = 100$.
:::

::: exercise exr:hjb-smooth-fit {level=1}
For the function $w$ of @prop:hjb-perpetual-put, compute $w''(x^*-)$ and $w''(x^*+)$, and show that $w$ is not $C^2$. Then show that for a level $\ell \ne x^*$ in $(0, K)$, the function equal to $K - x$ on $(0, \ell]$ and to $(K - \ell)(x/\ell)^{-\gamma}$ on $(\ell, \infty)$ is not $C^1$ at $\ell$.
:::

::: exercise exr:hjb-finite-regulator {level=2}
Let $dX = u \, dt + dB$ on $[t, T]$ with the cost $J(t, x; u) = \mathbb{E}\big[ \int_t^T u_s^2 \, ds + X_T^2 \big]$, and let $p(s) = 1/(1 + T - s)$. Without @thm:hjb-verification, use Itô's formula for $p(s) X_s^2 + \log(1 + T - s)$ to show that $J(t, x; u) = p(t) x^2 + \log(1 + T - t) + \mathbb{E} \int_t^T (u_s + p(s) X_s)^2 \, ds$ for every admissible control of finite cost. Deduce the value and the optimal feedback.
:::

::: exercise exr:hjb-sigma {level=2}
In @thm:hjb-lqr, show that the optimal feedback is the same for all $\sigma$, and that for this feedback the cost from $(t, x)$ with the noise $\sigma$ exceeds the cost with $\sigma = 0$ by exactly $\sigma^2 \int_t^T p(s) \, ds$. Explain why the controller cannot reduce this extra cost.
:::

::: exercise exr:hjb-log-utility {level=2}
In the problem of Merton, replace $\Psi$ by $\log y$. Show directly from the formula for the wealth that $\mathbb{E} \log X_T = \log x + \mathbb{E} \int_t^T G_1(\pi_s) \, ds$ with $G_1(\pi) = r + \pi (\mu - r) - \frac12 \pi^2 \sigma^2$. Deduce that the optimal fraction is $(\mu - r)/\sigma^2$, the limit of $\pi^*$ as $\gamma \to 1$, and find the value.
:::

::: exercise exr:hjb-consumption {level=2}
An investor with the wealth $X$ consumes at the rate $c_s > 0$ and keeps the fraction $\pi_s$ in the stock, so $dX = (X (r + \pi (\mu - r)) - c) \, ds + X \pi \sigma \, dB$. She maximizes $\mathbb{E} \int_0^\infty e^{-\rho s} \log c_s \, ds$ with $\rho > 0$. Write the equation $\rho w = \sup_{c, \pi} (\log c + \mathcal{L}^{c, \pi} w)$ for a function $w(x)$, try $w = A \log x + B$, and find $A$, $B$ and the candidate rule. Show that she consumes the fixed fraction $\rho$ of her wealth per unit of time, whatever the market.
:::

::: exercise exr:hjb-perpetual-call {level=2}
Let $dX = r X \, dt + \sigma X \, dB$ with $r > 0$, and let $g(x) = (x - K)^+$ with $K > 0$. Show that the value $V(x) = \sup_\tau \mathbb{E}[e^{-r\tau} g(X^x_\tau) \mathbf{1}_{\tau < \infty}]$, the formula @eq:hjb-stopping-value read for this unbounded $g$, is $V(x) = x$, and that no stopping time attains it. Why does @thm:hjb-stopping-verification not apply?
:::

::: exercise exr:hjb-zigzag {level=2}
Let $z(x) = \frac12 - \big\lvert \lvert x \rvert - \frac12 \big\rvert$ on $(-1, 1)$. Show that $z$ solves $\lvert z' \rvert - 1 = 0$ except at three points and vanishes at $\pm 1$, but is not a viscosity solution. Then show that among the continuous functions on $[-1, 1]$ that are piecewise linear with finitely many corners, have the slopes $\pm 1$ and vanish at $\pm 1$, only $1 - \lvert x \rvert$ is a viscosity solution.
:::

::: exercise exr:hjb-classical {level=2}
Show that a viscosity solution $w \in C^2(O)$ of $F = 0$ is a classical solution. With test functions in $C^{1, 2}$, as in Section 10.8, show the same for a viscosity solution $w \in C^{1, 2}((0, T) \times \mathbb{R}^n)$ of @eq:hjb-hjb-viscosity.
:::

::: exercise exr:hjb-cole-hopf {level=2}
Let $v$ be a smooth function, $\varepsilon > 0$ and $\psi = e^{-v/\varepsilon}$. Show that $\partial_s v + \frac{\varepsilon}{2} \Delta v - \frac12 \lvert \nabla v \rvert^2 = 0$ holds exactly when $\partial_s \psi + \frac{\varepsilon}{2} \Delta \psi = 0$. For $n = 1$ and $g(y) = \frac{k}{2} y^2$ with $k \ge 0$, compute @eq:hjb-cole-hopf and compare it with @thm:hjb-lqr for $a = 0$, $b = 1$, $q = 0$, $r = \frac12$, $\sigma = \sqrt{\varepsilon}$ and $g_T = k/2$.
:::

::: exercise exr:hjb-dpp-inequality {level=3}
Let $w$ satisfy the hypotheses of both parts of @thm:hjb-verification, so that $w = v$. Show that for $0 < h < T - t$ and every admissible control $u$ of finite cost from $(t, x)$,
$$ v(t, x) \le \mathbb{E} \Big[ \int_t^{t + h} f(X_s, u_s) \, ds + v(t + h, X_{t + h}) \Big] , $$
with equality for the feedback $u^*$. Deduce @eq:hjb-dpp in this case. Explain why this proof needs no measurable selection, and why the proof of @thm:hjb-dpp needs one when nothing is known about $v$.
:::

::: exercise exr:hjb-matrix-riccati {level=3}
Let $dX = (A X + C u) \, dt + \Sigma \, dB$ in $\mathbb{R}^n$, with constant matrices, controls in $\mathbb{R}^k$, the running cost $x^{\top} Q x + u^{\top} R u$ and the final cost $x^{\top} G x$, where $Q$ and $G$ are symmetric and positive semidefinite and $R$ is symmetric and positive definite. Assume that the matrix Riccati equation $P' = -A^{\top} P - P A + P C R^{-1} C^{\top} P - Q$, $P(T) = G$, has a symmetric solution on $[0, T]$. Show that $v(t, x) = x^{\top} P(t) x + \int_t^T \operatorname{tr}(\Sigma \Sigma^{\top} P(s)) \, ds$ and that the feedback $u = -R^{-1} C^{\top} P(t) x$ is optimal.
:::

::: exercise exr:hjb-put-convex {level=3}
In the setting of @prop:hjb-perpetual-put, let $0 < \ell \le x$ and let $\tau_\ell$ be the first time that $X \le \ell$.

1. Show that $M_t = e^{-r t} X_t^{-\gamma}$ is a martingale, and deduce $\mathbb{E}[e^{-r \tau_\ell} \mathbf{1}_{\tau_\ell < \infty}] = (x/\ell)^{-\gamma}$.
2. For $x \ge x^*$, show that $\ell \mapsto (K - \ell)(x/\ell)^{-\gamma}$ has its only maximum on $(0, \min(x, K)]$ at $\ell = x^*$. So every other level gives less.
3. Show that $V$ is convex and decreasing.
:::

::: exercise exr:hjb-noisy-exit {level=4}
Let $\varepsilon > 0$. A control is a progressive process $u$ with $\lvert u \rvert \le 1$, the state is $X_s = x + \int_0^s u_r \, dr + \sqrt{\varepsilon} B_s$ with $x \in [-1, 1]$, and $\tau$ is the first time that $\lvert X \rvert = 1$. Let
$$ v_\varepsilon(x) = 1 - \lvert x \rvert - \frac{\varepsilon}{2} \big( e^{-2 \lvert x \rvert/\varepsilon} - e^{-2/\varepsilon} \big) . $$

1. Show that $v_\varepsilon \in C^2$, $v_\varepsilon(\pm 1) = 0$ and $\frac{\varepsilon}{2} v_\varepsilon'' - \lvert v_\varepsilon' \rvert + 1 = 0$ on $(-1, 1)$.
2. Show that $\mathbb{E} \tau \ge v_\varepsilon(x)$ for every control.
3. For $0 < \delta < \varepsilon/2$, let $\alpha_\delta(x) = \max(-1, \min(1, x/\delta))$. Show that the feedback $u = \alpha_\delta(X)$ gives $\mathbb{E} \tau \le v_\varepsilon(x)/(1 - 2\delta/\varepsilon)$. Deduce that $v_\varepsilon$ is the least mean exit time.
4. Show that $0 \le (1 - \lvert x \rvert) - v_\varepsilon(x) \le \varepsilon/2$, so $v_\varepsilon \to 1 - \lvert x \rvert$ uniformly.
:::

::: exercise exr:hjb-compute {level=2 compute=true}
With `PutStopSim` of `examples/P6/control` and the seed $1017$, estimate the mean discounted payoff of stopping the put of @ex:hjb-put at the levels $\ell = 60, 65, \dots, 85$, from $x = 100$. Use $20000$ paths of $5000$ steps up to the horizon $50$. Compare each estimate with the exact payoff up to the horizon $50$ and with the formula $(K - \ell)(x/\ell)^{-\gamma}$. Which level is best, and how sure can you be from the simulation only?
:::

::: exercise exr:hjb-lean {level=2 lean=true}
For reals $a > 0$, $b > 0$ and $x$, the least value of $a u^2 + b (x + u)^2$ over $u$ is the cost of one step of a regulator. Prove in Lean with Mathlib that $a u^2 + b (x + u)^2 \ge a b x^2/(a + b)$ for every real $u$, with equality at $u = -b x/(a + b)$.
:::

## Talk about it

- The verification theorem needs a guess and the dynamic programming principle needs measurable selection. Which of the two would you rather rely on for a new problem, and why?
- The optimal fraction of Merton does not depend on the horizon or on the wealth. Which features of the model make the rule so simple, and which real features would break it?
- Smooth fit says that the value of an American option meets its payoff with the same slope. Can you explain in words why a corner at the exercise level would leave money on the table?
- A viscosity solution is tested only from above at a peak and only from below at a pit. Why should a minimum of costs have peaks but no pits, as $1 - \lvert x \rvert$ has?
