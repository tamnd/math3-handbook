---
title: Solutions
---

## Check yourself

::: answer chk:hjb-opening
1. $\pi^* = 0.06/(4 \cdot 0.04) = 0.375$. A more cautious investor holds half as much stock.
2. The wealth @eq:hjb-wealth is a geometric Brownian motion for every $\pi$, so it stays positive, and $\pi > 1$ is allowed. It means that the investor holds stock worth more than her wealth and finances the difference by a negative bond position, that is, by borrowing at the rate $r$. For $\gamma = 2$ such a fraction is worse than $0.75$, but every $\pi \in (0, 1.5)$ still beats a portfolio of bonds only.
:::

::: answer chk:hjb-controlled
1. $X_s = s + B_s$, so $\mathbb{E}(X_s^2 + 1) = s^2 + s + 1$, and $J(0, 0; u) = \frac13 + \frac12 + 1 = \frac{11}{6}$.
2. No. The coefficient $(s, y) \mapsto \operatorname{sgn}(y)$ is not continuous at $y = 0$, so it is not Lipschitz, and @eq:ssde-lipschitz fails.
:::

::: answer chk:hjb-dpp
1. $\partial_t w + \frac12 \partial_{xx} w + \min_{\lvert u \rvert \le 1} u \, \partial_x w + x^2 = \partial_t w + \frac12 \partial_{xx} w - \lvert \partial_x w \rvert + x^2 = 0$ with $w(T, \cdot) = 0$. The minimizing control is $u = -\operatorname{sgn}(\partial_x w)$, and every $u$ minimizes where $\partial_x w = 0$.
2. By @eq:hjb-dpp the left side of @eq:hjb-derivation-step is at least $0$ for every control, so any control gives a lower bound, and a constant control tests one value $u$ at a time. The upper bound needs a control that makes the left side small, and @eq:hjb-dpp only provides one as a near minimizer of the infimum, which may change with $h$.
:::

::: answer chk:hjb-verification
1. With $u = -1$, $X_T = x - (T - t) + B_T - B_t$, so $J = (T - t) + x - (T - t) = x$, which exceeds $v(t, x) = x - (T - t)/4$ by $(T - t)/4$.
2. The function $w$ is only assumed $C^{1, 2}$ on $[0, T) \times \mathbb{R}^n$. At the time $T$ it is only continuous, since $g$ may have corners, and its derivatives may blow up as $s \to T$. Itô's formula is used where the derivatives are bounded, and the time $T$ is reached by continuity and dominated convergence.
:::

::: answer chk:hjb-lqr
1. The equation is $p' = p^2$ with $p(T) = 1$, so $p(t) = 1/(1 + T - t)$ and $v(t, x) = x^2/(1 + T - t) + \sigma^2 \log(1 + T - t)$.
2. $p'(T) = -q < 0$, so $p(t) > 0$ for $t$ slightly below $T$. If $p(t_0) = 0$ for some $t_0 < T$, then $p'(t_0) = -q < 0$, and $p < 0$ shortly after $t_0$, which contradicts $p \ge 0$.
:::

::: answer chk:hjb-merton
1. For $\mu = r$. The stock then earns on average no more than the bond, and any holding only adds risk, which the investor dislikes.
2. For $\gamma < 1$ the bound $\Psi(X_T) \le \Psi(x) Z_T e^{\lambda (T - t)}$ has a positive factor $\Psi(x)$, so $\mathbb{E} Z_T \le 1$ is enough. For $\gamma > 1$ the factor $\Psi(x)$ is negative, and an upper bound for $\Psi(x) \, \mathbb{E} Z_T$ needs a lower bound for $\mathbb{E} Z_T$.
:::

::: answer chk:hjb-stopping
1. $\gamma = 0.16/0.16 = 1$, $x^* = K/2 = 0.5$ and $V(x^*) = K - x^* = 0.5$.
2. In the limit $m \to \infty$: on $\{\tau = \infty\}$ the term $e^{-r (\tau \wedge \tau_m)} w(X_{\tau \wedge \tau_m})$ tends to $0$ because $w$ is bounded and $r > 0$, and the bound $\sup \lvert w \rvert$ allows dominated convergence. The bound also makes the stopped stochastic integral harmless.
:::

::: answer chk:hjb-viscosity
1. No. The test function $\varphi = 1 + x^2$ touches $w$ from above at $0$, and $1 - \lvert \varphi'(0) \rvert = 1 > 0$, so $w$ is not a subsolution. The sign of the equation matters.
2. For $-\lvert x \rvert$ the steps of @ex:hjb-kink apply at $0$, and away from $0$ the function is smooth with $\lvert w' \rvert = 1$. For $\lvert x \rvert$, the test function $-x^2$ touches from below at $0$ and $\lvert \varphi'(0) \rvert - 1 = -1 < 0$.
:::

## Exercises

::: solution exr:hjb-merton-number
$\pi^* = 0.07/(3 \cdot 0.0625) = 0.3733$ and $\lambda = (1 - 3)(0.03 + 0.0049/0.375) = -0.0861$. The fraction is smaller than $0.75$: the excess return $0.07$ is larger than $0.06$, but the risk aversion $3$ and the variance $0.0625$ are larger than $2$ and $0.04$, and they win. `TestConstants` in `examples/P6/control` checks $0.3733$.
:::

::: solution exr:hjb-write-equation
The equation is $\partial_t w + \frac12 \partial_{xx} w + \min_u (u \, \partial_x w + u^2) + x^2 = 0$ with $w(T, \cdot) = 0$, and the minimum is $-\frac14 (\partial_x w)^2$, at $u = -\frac12 \partial_x w$. This is @eq:hjb-lqr-problem with $a = 0$, $b = q = r = \sigma = 1$ and $g_T = 0$. The Riccati equation $p' = p^2 - 1$, $p(T) = 0$, has the solution $p(t) = \tanh(T - t)$, since $\frac{d}{dt} \tanh(T - t) = \tanh^2(T - t) - 1$. So $v(t, x) = \tanh(T - t) \, x^2 + \log \cosh(T - t)$, and the optimal feedback is $u = -\tanh(T - s) X_s$.
:::

::: solution exr:hjb-put-level
$\gamma = 0.06/0.09 = \frac23$ and $x^* = \frac23 \cdot 100 / \frac53 = 40$. Then $V(100) = 60 \cdot 2.5^{-2/3} = 32.57$.
:::

::: solution exr:hjb-smooth-fit
$w''(x^*-) = 0$, and $w''(x^*+) = \gamma (\gamma + 1)(K - x^*)/(x^*)^2 = (\gamma + 1)/x^* > 0$ by $\gamma (K - x^*) = x^*$. So $w''$ jumps at $x^*$. For the level $\ell$, the derivative from the left is $-1$ and from the right $-\gamma (K - \ell)/\ell$. They agree only when $\gamma (K - \ell) = \ell$, that is, $\ell = x^*$.
:::

::: solution exr:hjb-finite-regulator
Here $p' = p^2$, and $c(s) = \log(1 + T - s)$ has $c' = -p$. Itô's formula (@cor:itof-time) gives
$$ d\big( p X^2 + c \big) = \big( p^2 X^2 + 2 p X u + p - p \big) \, ds + 2 p X \, dB = \big( (u + p X)^2 - u^2 \big) \, ds + 2 p X \, dB . $$
Integrate from $t$ to $T$, with $p(T) = 1$ and $c(T) = 0$. The stochastic integral has the mean $0$, since $\mathbb{E} \int_t^T X_s^2 \, ds < \infty$. So $\mathbb{E}[X_T^2] - p(t) x^2 - c(t) = \mathbb{E} \int_t^T (u + p X)^2 \, ds - \mathbb{E} \int_t^T u^2 \, ds$, which is the claim. The last term is at least $0$, and it vanishes for the feedback $u = -p(s) X_s$, which is admissible by @prop:hjb-state (2) and has a finite cost. So $v(t, x) = x^2/(1 + T - t) + \log(1 + T - t)$.
:::

::: solution exr:hjb-sigma
The Riccati equation and its final value do not contain $\sigma$, so neither do $p$ and the feedback $-(b/r) p x$. By @thm:hjb-lqr the cost of this feedback is $v(t, x) = p(t) x^2 + \sigma^2 \int_t^T p(s) \, ds$, and with $\sigma = 0$ it is $p(t) x^2$. The difference is $\sigma^2 \int_t^T p$. Every control costs at least $v(t, x)$, so no control removes the extra term. In words, the noise of the future has not happened yet, and no feedback can cancel it; each increment adds the variance $\sigma^2 \, ds$ to the state, which costs $p(s)$ per unit.
:::

::: solution exr:hjb-log-utility
By the proof of @thm:hjb-merton, $\log X_T = \log x + \int_t^T G_1(\pi_s) \, ds + N_T$ with $N_T = \int_t^T \pi_s \sigma \, dB_s$, and $\mathbb{E} N_T = 0$ because $\pi$ is bounded (@thm:itoi-integral). The function $G_1$ is a concave parabola with its maximum $r + (\mu - r)^2/(2 \sigma^2)$ at $\pi = (\mu - r)/\sigma^2$. So $\mathbb{E} \log X_T \le \log x + (r + (\mu - r)^2/(2\sigma^2))(T - t)$, with equality for the constant fraction $(\mu - r)/\sigma^2$, and this is the value. It is the limit of $(\mu - r)/(\gamma \sigma^2)$ as $\gamma \to 1$.
:::

::: solution exr:hjb-consumption
With $w = A \log x + B$, $w' = A/x$ and $w'' = -A/x^2$. The supremum over $c$ of $\log c - c A/x$ is at $c = x/A$, with the value $\log(x/A) - 1$. The supremum over $\pi$ of $A (r + \pi (\mu - r) - \frac12 \pi^2 \sigma^2)$ is at $\pi = (\mu - r)/\sigma^2$, with the value $A (r + \theta^2/2)$, where $\theta = (\mu - r)/\sigma$. The equation becomes
$$ \rho A \log x + \rho B = \log x - \log A - 1 + A \Big( r + \frac{\theta^2}{2} \Big) . $$
So $A = 1/\rho$ and $B = (\log \rho - 1)/\rho + (r + \theta^2/2)/\rho^2$. The candidate rule is $c = \rho X$ and $\pi = (\mu - r)/\sigma^2$. The rate of consumption $\rho$ does not depend on $\mu$, $r$ or $\sigma$. A full proof needs a verification on an infinite horizon, as in @ex:hjb-golden.
:::

::: solution exr:hjb-perpetual-call
The process $e^{-r t} X_t = x \, \mathcal{E}(\sigma B)_t$ is a positive martingale with the mean $x$ (@prop:ssde-gbm). For a stopping time $\tau$, the stopped process at the bounded time $\tau \wedge n$ has the mean $x$ (@thm:itoi-integral, @prop:itoi-stopping (3), with $\mathbb{E} \, \mathcal{E}(\sigma B)_s^2 = e^{\sigma^2 s}$), and Fatou's lemma (@thm:mct-fatou) gives $\mathbb{E}[e^{-r \tau} X_\tau \mathbf{1}_{\tau < \infty}] \le x$. Since $(X - K)^+ < X$, the reward of $\tau$ is less than $x$ if $\mathbb{P}(\tau < \infty) > 0$, and it is $0$ otherwise. So no stopping time attains $x$, and $V \le x$. For $\tau = n$, the reward is at least $\mathbb{E}[e^{-r n}(X_n - K)] = x - K e^{-r n} \to x$. So $V(x) = x$. The theorem needs a bounded $g$ and a bounded $w$; here $w(x) = x$ is unbounded, and $e^{-r t} w(X_t)$ does not tend to $0$ in mean on the event of never stopping.
:::

::: solution exr:hjb-zigzag
For $\lvert x \rvert \le \frac12$, $z(x) = \lvert x \rvert$, so $z$ has a corner that points down at $0$, and corners that point up at $\pm \frac12$; elsewhere it is linear with the slope $\pm 1$, and $z(\pm 1) = 0$. The test function $-x^2$ touches $z$ from below at $0$, and $\lvert 0 \rvert - 1 < 0$, so $z$ is not a supersolution.

Now let $y$ be in the class. At a corner where the slope changes from $-1$ to $+1$, the function $y(c) - (x - c)^2$ touches from below, and $y$ fails as above. So every corner changes the slope from $+1$ to $-1$, and there is at most one corner. A constant slope cannot vanish at both ends, so there is exactly one corner $c$, the slope is $+1$ on $[-1, c]$ and $-1$ on $[c, 1]$, and $0 = y(1) = (c + 1) - (1 - c)$ gives $c = 0$. So $y = 1 - \lvert x \rvert$, which is a viscosity solution by @ex:hjb-kink.
:::

::: solution exr:hjb-classical
Take $\varphi = w$. Then $w - \varphi = 0$ has both a local maximum and a local minimum at every point, so $F(z, w, Dw, D^2 w) \le 0$ and $\ge 0$, that is, $= 0$. For @eq:hjb-hjb-viscosity the function $w$ itself is an allowed test function in $C^{1, 2}$, and the same argument applies.
:::

::: solution exr:hjb-cole-hopf
With $\psi = e^{-v/\varepsilon}$, $\partial_s \psi = -\psi \, \partial_s v/\varepsilon$, $\nabla \psi = -\psi \nabla v/\varepsilon$ and $\Delta \psi = \psi (\lvert \nabla v \rvert^2/\varepsilon^2 - \Delta v/\varepsilon)$. So
$$ \partial_s \psi + \frac{\varepsilon}{2} \Delta \psi = -\frac{\psi}{\varepsilon} \Big( \partial_s v + \frac{\varepsilon}{2} \Delta v - \frac12 \lvert \nabla v \rvert^2 \Big) , $$
and $\psi > 0$. For $g = \frac{k}{2} y^2$, the variable $Y = x + \sqrt{\varepsilon} B_t$ is normal with the mean $x$ and the variance $\varepsilon t$, and a Gaussian integral gives $\mathbb{E} e^{-k Y^2/(2\varepsilon)} = (1 + k t)^{-1/2} \exp(-k x^2/(2 \varepsilon (1 + k t)))$. So
$$ v_\varepsilon = \frac{k x^2}{2 (1 + k t)} + \frac{\varepsilon}{2} \log(1 + k t) . $$
In @thm:hjb-lqr the Riccati equation is $p' = 2 p^2$ with $p(T) = k/2$, so $1/p$ decreases at the rate $2$, and $p(s) = k/(2(1 + k t))$ with $t = T - s$. Then $\sigma^2 \int_s^T p = \frac{\varepsilon}{2} \log(1 + k t)$. The two answers agree.
:::

::: solution exr:hjb-dpp-inequality
Run the proof of @thm:hjb-verification with the end time $t + h < T$ in the place of $T$, and with $\tau_k \wedge (t + h)$ in the place of $\tau_k$. The function $w$ is $C^{1, 2}$ on $[0, t + h] \times \mathbb{R}^n$, so no limit at the time $T$ is needed. The localization in space and in $\int \lvert \sigma \rvert^2$ and the dominated convergence are as before, with the bound $\mathbb{E} \sup_s \lvert w(s, X_s) \rvert < \infty$ from the growth of $w$. Hypothesis 1 gives $w(t, x) \le \mathbb{E}[\int_t^{t + h} f(X_s, u_s) \, ds + w(t + h, X_{t + h})]$, and hypothesis 2 gives equality for $u^*$. With $w = v$, the infimum of the right side over the admissible controls of finite cost is at least $v(t, x)$, and $u^*$ attains $v(t, x)$. This is @eq:hjb-dpp for these controls.

No selection is needed because one Markov control $\alpha^*$ is optimal from every start at once: after the time $t + h$ the feedback continues from whatever state was reached. Without a smooth $v$ and an optimal feedback, the proof of "$\le$" in @eq:hjb-dpp must attach to each state $X_{t + h}(\omega)$ a nearly optimal control from that state. The map from the state to the control must be measurable, or the glued process is not a control.
:::

::: solution exr:hjb-matrix-riccati
Let $w = x^{\top} P(t) x + c(t)$ with $c(t) = \int_t^T \operatorname{tr}(\Sigma \Sigma^{\top} P)$. Then $\nabla w = 2 P x$ and $D^2 w = 2 P$, and for every $u$
$$ \partial_t w + \mathcal{L}^u w + x^{\top} Q x + u^{\top} R u = x^{\top} (P' + A^{\top} P + P A + Q) x + c' + \operatorname{tr}(\Sigma \Sigma^{\top} P) + 2 u^{\top} C^{\top} P x + u^{\top} R u . $$
By the Riccati equation and $c' = -\operatorname{tr}(\Sigma \Sigma^{\top} P)$, the right side is $x^{\top} P C R^{-1} C^{\top} P x + 2 u^{\top} C^{\top} P x + u^{\top} R u = (u + R^{-1} C^{\top} P x)^{\top} R \, (u + R^{-1} C^{\top} P x) \ge 0$, with equality exactly at the feedback. The function $w$ grows like $\lvert x \rvert^2$, the coefficients satisfy @eq:hjb-lipschitz, and the feedback is linear in $x$ with a continuous coefficient, so it is admissible by @prop:hjb-state (2) and has a finite cost. @thm:hjb-verification gives the claim.
:::

::: solution exr:hjb-put-convex
1. By the proof of @prop:hjb-perpetual-put, $\mathcal{L} x^{-\gamma} - r x^{-\gamma} = 0$, so Itô's formula gives $dM = -\gamma \sigma M \, dB$. For $s < \tau_\ell$, $X_s > \ell$ and $M_s \le \ell^{-\gamma}$, so the stopped integral has a bounded integrand and $\mathbb{E} M_{t \wedge \tau_\ell} = x^{-\gamma}$. As $t \to \infty$, $M_{t \wedge \tau_\ell} \to e^{-r \tau_\ell} \ell^{-\gamma}$ on $\{\tau_\ell < \infty\}$ and $\to 0$ on $\{\tau_\ell = \infty\}$, with the bound $\ell^{-\gamma}$. Dominated convergence gives $\ell^{-\gamma} \, \mathbb{E}[e^{-r \tau_\ell} \mathbf{1}_{\tau_\ell < \infty}] = x^{-\gamma}$. (The process $M$ is also a martingale on all of $[0, \infty)$, since $M = x^{-\gamma} \exp(-\gamma \sigma B_t - \gamma^2 \sigma^2 t/2)$, but the proof needs only the stopped process.)
2. The logarithm of $f(\ell) = (K - \ell)(x/\ell)^{-\gamma}$ has the derivative $-1/(K - \ell) + \gamma/\ell$, which decreases strictly and vanishes at $\ell = x^*$. So $x^*$ is the only maximum on $(0, K)$, and it lies in $(0, x]$ when $x \ge x^*$.
3. $V' = -1$ on $(0, x^*]$ and $V'(x) = -\gamma (K - x^*) (x^*)^{\gamma} x^{-\gamma - 1}$ on $[x^*, \infty)$, which increases from $-1$ to $0$. So $V'$ is continuous, negative and increasing, and $V$ is convex and decreasing.
:::

::: solution exr:hjb-noisy-exit
1. For $x > 0$, $v_\varepsilon' = -1 + e^{-2x/\varepsilon} \in (-1, 0]$ and $v_\varepsilon'' = -\frac{2}{\varepsilon} e^{-2x/\varepsilon}$. So $\frac{\varepsilon}{2} v_\varepsilon'' - \lvert v_\varepsilon' \rvert + 1 = -e^{-2x/\varepsilon} - 1 + e^{-2x/\varepsilon} + 1 = 0$. The function is even, $v_\varepsilon'(0\pm) = 0$ and $v_\varepsilon''(0\pm) = -2/\varepsilon$, so the formula defines a $C^2$ function on $\mathbb{R}$. At $x = \pm 1$, $1 - \lvert x \rvert = 0$ and the two exponentials are equal, so $v_\varepsilon(\pm 1) = 0$, and $v_\varepsilon \ge 0$ on $[-1, 1]$, since it decreases in $\lvert x \rvert$.
2. Itô's formula gives $v_\varepsilon(X_{\tau \wedge t}) = v_\varepsilon(x) + \int_0^{\tau \wedge t} (u_s v_\varepsilon' + \frac{\varepsilon}{2} v_\varepsilon'')(X_s) \, ds + \sqrt{\varepsilon} \int_0^{\tau \wedge t} v_\varepsilon'(X_s) \, dB_s$. The integrand of the drift is at least $-\lvert v_\varepsilon' \rvert + \frac{\varepsilon}{2} v_\varepsilon'' = -1$, and the stochastic integral has a bounded integrand and the mean $0$. So $\mathbb{E} v_\varepsilon(X_{\tau \wedge t}) \ge v_\varepsilon(x) - \mathbb{E}(\tau \wedge t)$. If $\mathbb{E} \tau = \infty$ there is nothing to prove. Otherwise $\tau < \infty$ almost surely, $v_\varepsilon(X_\tau) = 0$, and $t \to \infty$ with bounded convergence gives $0 \ge v_\varepsilon(x) - \mathbb{E} \tau$.
3. The function $\alpha_\delta$ is Lipschitz, so the feedback equation has a strong solution (@thm:ssde-existence). For $\lvert x \rvert \ge \delta$, $\alpha_\delta(x) v_\varepsilon'(x) = -\lvert v_\varepsilon'(x) \rvert$, and the drift integrand is $-1$. For $\lvert x \rvert < \delta$, $\alpha_\delta v_\varepsilon' = -(\lvert x \rvert/\delta) \lvert v_\varepsilon' \rvert \le 0$, and the integrand is $\lvert v_\varepsilon' \rvert (1 - \lvert x \rvert/\delta) - 1 \le \lvert v_\varepsilon'(x) \rvert - 1 \le 2\delta/\varepsilon - 1$, since $1 - e^{-y} \le y$. So $\mathbb{E} v_\varepsilon(X_{\tau \wedge t}) \le v_\varepsilon(x) - (1 - 2\delta/\varepsilon) \mathbb{E}(\tau \wedge t)$, and $v_\varepsilon \ge 0$ gives $\mathbb{E}(\tau \wedge t) \le v_\varepsilon(x)/(1 - 2\delta/\varepsilon)$. Monotone convergence (@thm:mct-monotone) gives the bound for $\mathbb{E} \tau$. With part 2, the least mean exit time lies between $v_\varepsilon(x)$ and $v_\varepsilon(x)/(1 - 2\delta/\varepsilon)$ for every $\delta$, so it is $v_\varepsilon(x)$.
4. $(1 - \lvert x \rvert) - v_\varepsilon(x) = \frac{\varepsilon}{2} (e^{-2\lvert x \rvert/\varepsilon} - e^{-2/\varepsilon})$, which lies in $[0, \varepsilon/2]$ for $\lvert x \rvert \le 1$.
:::

::: solution exr:hjb-compute
`TestPutStop` in `examples/P6/control` gives on our test machine:

| level $\ell$ | formula | exact up to $50$ | simulated | standard error |
| --- | --- | --- | --- | --- |
| $60$ | $11.1542$ | $11.1138$ | $11.0954$ | $0.1007$ |
| $65$ | $11.9221$ | $11.8899$ | $11.9152$ | $0.0946$ |
| $70$ | $12.2989$ | $12.2745$ | $12.3167$ | $0.0855$ |
| $75$ | $12.1785$ | $12.1610$ | $12.1654$ | $0.0733$ |
| $80$ | $11.4487$ | $11.4372$ | $11.4308$ | $0.0587$ |
| $85$ | $9.9917$ | $9.9851$ | $9.9781$ | $0.0425$ |

The exact values up to the horizon $50$ integrate the density of the first passage time. They are below the formula by $0.04$ at most, since the price rarely reaches a low level for the first time after $50$ years. Each simulated value is within one standard error of the exact value up to $50$. Both the formula and the simulation rank $70$ first among the six levels, in line with the best level $x^* = 71.43$. The simulation by itself separates $70$ from $75$ by $0.15$, about twice the single standard errors ($0.0855$ and $0.0733$). All levels use the same paths, so the difference of two estimates is more accurate than the single errors suggest, but a firm ranking of $65$, $70$ and $75$ would need more paths.
:::

::: solution exr:hjb-lean
Clearing the denominator, the inequality says $(a u^2 + b (x + u)^2)(a + b) - a b x^2 \ge 0$, and the left side is the square $((a + b) u + b x)^2$. The equality is an identity of rational functions.

```lean
import Mathlib

/-- One step of a regulator: the cost `a u^2 + b (x + u)^2` is at least
`a b x^2 / (a + b)`. -/
theorem step_cost_ge (a b x u : ℝ) (ha : 0 < a) (hb : 0 < b) :
    a * b * x ^ 2 / (a + b) ≤ a * u ^ 2 + b * (x + u) ^ 2 := by
  have hab : 0 < a + b := by linarith
  rw [div_le_iff₀ hab]
  have key : (a * u ^ 2 + b * (x + u) ^ 2) * (a + b) - a * b * x ^ 2
      = ((a + b) * u + b * x) ^ 2 := by ring
  nlinarith [sq_nonneg ((a + b) * u + b * x)]

/-- The bound is attained at `u = -b x / (a + b)`. -/
theorem step_cost_eq (a b x : ℝ) (ha : 0 < a) (hb : 0 < b) :
    a * (-b * x / (a + b)) ^ 2 + b * (x + -b * x / (a + b)) ^ 2
      = a * b * x ^ 2 / (a + b) := by
  have hab : a + b ≠ 0 := by positivity
  field_simp
  ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
