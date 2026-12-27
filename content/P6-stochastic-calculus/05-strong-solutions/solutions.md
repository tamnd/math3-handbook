---
title: Solutions
---

## Check yourself

::: answer chk:ssde-opening
1. $S_1 > 100 e^{0.05}$ means $0.03 + 0.2 B_1 > 0.05$, that is $B_1 > 0.1$. So the probability is $1 - \Phi(0.1) = 0.4602$, less than one half.
2. The median grows at the rate $\mu - \frac12 \sigma^2$, which is $0$ for $\sigma = \sqrt{0.1} = 0.3162$.
:::

::: answer chk:ssde-definitions
1. Itô's formula gives $d e^{B_t} = e^{B_t} \, dB_t + \frac12 e^{B_t} \, dt$, so $b(x) = x/2$ and $\sigma(x) = x$.
2. The equality holds for all rational $t$ at once outside a null set, as a countable union of null sets is null. Both processes are continuous, so they then agree at every $t$.
:::

::: answer chk:ssde-lipschitz
1. Yes, with $K = 2$. Both $\sin$ and $\sqrt{1 + x^2}$ have derivatives bounded by $1$, and $\lvert \sin x \rvert + \sqrt{1 + x^2} \le 2 + \lvert x \rvert \le 2 (1 + \lvert x \rvert)$.
2. A continuous path is bounded on $[0, T]$, so $\tau_N > T$ for large $N$, and $\tau_N \to \infty$. Continuity also gives $\lvert X_{t \wedge \tau_N} \rvert \le N$ for $\lvert \xi \rvert < N$, which makes $g$ bounded.
:::

::: answer chk:ssde-flows
1. By the Itô isometry the integral over $[s, t]$ has the second moment $\mathbb{E} \int_s^t \lvert \sigma \rvert^2 \, dr$, of order $t - s$, so its size is of order $\sqrt{t - s}$, as for $B_t - B_s$.
2. The proof needs $p > 2(d + 1) = 4$, so every $p > 4$ works.
:::

::: answer chk:ssde-markov
1. Here $X^x_s = x + B_s$, so $P_s f(x) = \int_{\mathbb{R}} f(x + \sqrt s \, z) \, (2\pi)^{-1/2} e^{-z^2/2} \, dz$.
2. Step 2 needs the shifted process to solve the same equation as the original one. With coefficients that depend on $t$ it solves the equation with $b(t + u, \cdot)$ and $\sigma(t + u, \cdot)$. The proof then gives $\mathbb{E}[f(X_{t + s}) \mid \mathcal{F}_t] = P_{t, t + s} f(X_t)$, where $P_{t, t + s} f(y)$ is the mean of $f$ at the time $t + s$ for the solution that starts from $y$ at the time $t$.
:::

::: answer chk:ssde-linear
1. $d(e^{-t} X_t) = e^{-t} \, dB_t$, so $X_t = \int_0^t e^{t - s} \, dB_s$, with the variance $\int_0^t e^{2(t - s)} \, ds = (e^{2t} - 1)/2$.
2. The drift $-x/(1 - t)$ has the Lipschitz constant $1/(1 - t)$ at the time $t$. It is bounded on $[0, T]$ for $T < 1$, and it is unbounded on $[0, 1)$.
:::

::: answer chk:ssde-explosion
1. No. For $x_0 < 0$ the denominator $1 - x_0 t = 1 + \lvert x_0 \rvert t$ never vanishes, and $x(t) \to 0$.
2. $\mathcal{L} V(x) = \frac12 x^2 \cdot 2 + x \cdot 2x = 3 x^2 \le 3 (1 + x^2)$. A constant $c < 3$ fails for large $\lvert x \rvert$, so the least $c$ is $3$.
:::

::: answer chk:ssde-yamada
1. Yes. Since $u \log^2(1/u) \to 0$ as $u \downarrow 0$, the integrand $1/(u^2 \log^2(1/u))$ is at least $1/u$ near $0$, whose integral diverges.
2. Every mean in the proof is of a process stopped at $\tau$, which stays in $[-N, N]$, and $\tau = 0$ where $\lvert X_0 \rvert \ge N$. So all the means are finite whatever the law of $X_0$.
:::

::: answer chk:ssde-euler
1. The leading term gives $3.033 \sqrt h = 0.01$, so $h = 1.1 \cdot 10^{-5}$, about $92000$ steps. Among powers of two, $2^{-17}$ is the first that suffices.
2. The scheme adds $b h + \sigma \Delta B$ in each step, so $X^h_{t_k} = \xi + b t_k + \sigma B_{t_k}$, which is the exact solution at the grid points. By @eq:ssde-em-continuous it is exact at all times.
:::

## Exercises

::: solution exr:ssde-ou-solve
By the product rule, $d(e^t X_t) = e^t X_t \, dt + e^t (-X_t \, dt + dB_t) = e^t \, dB_t$. So $X_t = e^{-t} x + \int_0^t e^{-(t - s)} \, dB_s$. The integrand is deterministic and in $L^2$, so the integral has the mean $0$, and $\mathbb{E} X_t = e^{-t} x$.
:::

::: solution exr:ssde-gbm-median
The value $S_t = s \exp((\mu - \frac12 \sigma^2) t + \sigma B_t)$ is a monotone function of $B_t$, whose median is $0$. So the median of $S_t$ is the value at $B_t = 0$, which is $s e^{(\mu - \sigma^2/2) t}$. By @prop:ssde-gbm, $\mathbb{E} S_t = s e^{\mu t}$, and $S_t > \mathbb{E} S_t$ means $\sigma B_t > \frac12 \sigma^2 t$. With $B_t = \sqrt t \, Z$ this has the probability $\mathbb{P}(Z > \frac12 \lvert \sigma \rvert \sqrt t)$, which tends to $0$.
:::

::: solution exr:ssde-ou-variance
By @eq:ssde-ou, $X_s - \mathbb{E} X_s = \sigma \int_0^s e^{-\theta (s - r)} \, dB_r$, and similarly for $t$. By @eq:itoi-wiener-covariance,
$$ \operatorname{Cov}(X_s, X_t) = \sigma^2 \int_0^s e^{-\theta (s - r)} e^{-\theta (t - r)} \, dr = \frac{\sigma^2}{2\theta} \big( e^{-\theta (t - s)} - e^{-\theta (t + s)} \big) . $$
For $s = t$ this is the variance of @prop:ssde-ou. As $s \to \infty$ with $t - s$ fixed, the second term tends to $0$.
:::

::: solution exr:ssde-bridge-half
By the isometry, $\operatorname{Var} X_t = (1 - t)^2 \int_0^t (1 - s)^{-2} \, ds = (1 - t)^2 \big( \frac{1}{1 - t} - 1 \big) = t (1 - t)$. At $t = \frac12$ this is $\frac14$, and the covariance $\min(s, t) - st$ of @def:gpr-bridge at $s = t = \frac12$ is $\frac12 - \frac14$ too.
:::

::: solution exr:ssde-linear-gronwall
The difference $\Delta$ solves $d\Delta = \alpha \Delta \, dt + \gamma \Delta \, dB$ with $\Delta_0 = 0$. By Itô's formula,
$$ d(\Delta^2) = 2 \Delta \, d\Delta + \gamma^2 \Delta^2 \, dt = (2\alpha + \gamma^2) \Delta^2 \, dt + 2 \gamma \Delta^2 \, dB . $$
Let $\tau_N = \inf \{ t : \lvert \Delta_t \rvert \ge N \}$ and $g(t) = \mathbb{E} \Delta^2_{t \wedge \tau_N} \le N^2$. Stopped at $\tau_N$, the integrand $2\gamma \Delta^2$ is bounded by $2 \lvert \gamma \rvert N^2$, so the stochastic integral has the mean $0$. Hence
$$ g(t) = (2\alpha + \gamma^2) \, \mathbb{E} \int_0^{t \wedge \tau_N} \Delta_s^2 \, ds \le \lvert 2\alpha + \gamma^2 \rvert \int_0^t g(s) \, ds , $$
since $\Delta_s^2 \le \Delta^2_{s \wedge \tau_N}$ for $s \le \tau_N$. @lem:ssde-gronwall with $a = 0$ gives $g = 0$. So $\Delta = 0$ on $[0, \tau_N]$, and $\tau_N \to \infty$ because the paths are continuous.
:::

::: solution exr:ssde-picard-hermite
The iteration is $X^0 = 1$ and $X^{n + 1}_t = 1 + \int_0^t X^n_s \, dB_s$, so $X^1_t = 1 + B_t$ and $X^2_t = 1 + B_t + \frac12 (B_t^2 - t)$ since $\int_0^t B_s \, dB_s = \frac12 (B_t^2 - t)$ by Itô's formula.

Differentiating @eq:itof-space-time in $x$ gives $\sum_n \theta^{n + 1} H_n/n! = \sum_n \theta^n \partial_x H_n/n!$, and comparing the coefficients of $\theta^{k + 1}$ gives $\partial_x H_{k + 1} = (k + 1) H_k$. Each $H_{k + 1}$ solves the backward heat equation, and $H_{k + 1}(0, 0) = 0$, since the left side of @eq:itof-space-time is $1$ at $t = x = 0$. So @cor:itof-time gives
$$ H_{k + 1}(t, B_t) = \int_0^t \partial_x H_{k + 1}(s, B_s) \, dB_s = (k + 1) \int_0^t H_k(s, B_s) \, dB_s . $$
If $X^n = \sum_{k \le n} H_k/k!$, then $X^{n + 1} = 1 + \sum_{k \le n} H_{k + 1}/(k + 1)! = \sum_{k \le n + 1} H_k/k!$, which is the induction step. By @eq:itof-space-time with $\theta = 1$ the limit is $e^{B_t - t/2}$, the stochastic exponential of $B$ (@thm:itof-exponential), and it solves $dX = X \, dB$.
:::

::: solution exr:ssde-linear-noise
Let $V_t = \xi + (\beta - \gamma\delta) \int_0^t U_s^{-1} \, ds + \delta \int_0^t U_s^{-1} \, dB_s$ and $X = U V$. Since $dU = U (\alpha \, dt + \gamma \, dB)$, the bracket is $d\langle U, V \rangle = \gamma U \cdot \delta U^{-1} \, dt = \gamma \delta \, dt$. The product rule gives
$$ dX = V \, dU + U \, dV + d\langle U, V \rangle = X (\alpha \, dt + \gamma \, dB) + (\beta - \gamma\delta) \, dt + \delta \, dB + \gamma\delta \, dt , $$
which is @eq:ssde-linear. The solution is unique by @thm:ssde-existence. The term $-\gamma\delta$ cancels the bracket of $U$ with the new stochastic integral in $V$.
:::

::: solution exr:ssde-cir-moments
Let $m(t) = \mathbb{E} X_t$. The integrand $\sigma \sqrt{X}$ is in $L^2$ on $[0, t]$ by the assumption, so the stochastic integral has the mean $0$, and $m(t) = x + \kappa \int_0^t (\theta - m(s)) \, ds$. Hence $m' = \kappa (\theta - m)$ and
$$ \mathbb{E} X_t = \theta + (x - \theta) e^{-\kappa t} \to \theta . $$
By Itô's formula, $d(X^2) = \big( (2\kappa\theta + \sigma^2) X - 2\kappa X^2 \big) \, dt + 2\sigma X^{3/2} \, dB$. Stop at $\tau_N = \inf \{ t : X_t \ge N \}$, where the stochastic integral has the mean $0$, and let $N \to \infty$: both sides converge by dominated convergence with the bound $\sup_{s \le t} (X_s + X_s^2)$. So $v(t) = \mathbb{E} X_t^2$ satisfies $v' = (2\kappa\theta + \sigma^2) m - 2\kappa v$ with $v(0) = x^2$, and
$$ v(t) = x^2 e^{-2\kappa t} + (2\kappa\theta + \sigma^2) \Big( \frac{\theta}{2\kappa} (1 - e^{-2\kappa t}) + \frac{x - \theta}{\kappa} (e^{-\kappa t} - e^{-2\kappa t}) \Big) . $$
As $t \to \infty$, $v(t) \to \theta^2 + \sigma^2 \theta/(2\kappa)$, so the variance tends to $\sigma^2 \theta/(2\kappa)$.
:::

::: solution exr:ssde-cubic
The coefficients are locally Lipschitz. With $V(x) = 1 + x^2$, $\mathcal{L} V(x) = 1 - 2x^4 \le 1 \le V(x)$, so @thm:ssde-khasminskii applies with $c = 1$, and there is no explosion. For the drift $+x^3$, $\mathcal{L} V = 1 + 2x^4$ is not bounded by any $c V$, and the test fails. In fact that solution explodes with positive probability. From $x = 3$, let $Y = X - B$, so $Y' = (Y + B)^3$. On the event that $\lvert B_t \rvert \le 1$ for $t \le 1$, $z = Y - 1$ satisfies $z' \ge z^3$ with $z(0) = 2$, so it is at least the solution of $z' = z^3$, which explodes at the time $\frac18$.
:::

::: solution exr:ssde-flow-constant
For $dX = b \, dt + dB$, $X^x_t = x + b t + B_t$, a translation of $\mathbb{R}$. For $dX = -X \, dt + dB$, @eq:ssde-ou gives $X^x_t = e^{-t} x + I_t$ with $I_t = \int_0^t e^{-(t - s)} \, dB_s$. The product rule gives $I_t = B_t - \int_0^t e^{-(t - s)} B_s \, ds$, which is defined and continuous in $t$ for every $\omega$. So $x \mapsto e^{-t} x + I_t(\omega)$ is an affine bijection of $\mathbb{R}$ with an affine inverse, a homeomorphism.
:::

::: solution exr:ssde-em-gbm-formula
Each step multiplies by $1 + \mu h + \sigma \Delta B_k$, which gives the product. The increments $\Delta B_k$ are independent, and $S_T = S_0 \prod_k e^{(\mu - \sigma^2/2) h + \sigma \Delta B_k}$, so all three means in $\mathbb{E} (S_T - S^h_T)^2$ factor over $k$. First, $\mathbb{E} S_T^2 = S_0^2 e^{(2\mu + \sigma^2) T}$. Next, for $Z$ normal with mean $0$ and variance $h$, $\mathbb{E} [Z e^{\sigma Z - \sigma^2 h/2}] = \sigma h$, so
$$ \mathbb{E} \big[ e^{(\mu - \sigma^2/2) h + \sigma Z} (1 + \mu h + \sigma Z) \big] = e^{\mu h} (1 + \mu h + \sigma^2 h) . $$
Finally $\mathbb{E} (1 + \mu h + \sigma Z)^2 = (1 + \mu h)^2 + \sigma^2 h$. Multiplying over the $n$ steps gives the formula.

For the expansion, $n \log (1 + (\mu + \sigma^2) h) = (\mu + \sigma^2) T - \frac12 (\mu + \sigma^2)^2 T h + O(h^2)$ and $n \log ((1 + \mu h)^2 + \sigma^2 h) = (2\mu + \sigma^2) T + (\mu^2 - \frac12 (2\mu + \sigma^2)^2) T h + O(h^2)$. With $E = e^{(2\mu + \sigma^2) T}$, the bracket is
$$ E \Big( 1 - 2 + (\mu + \sigma^2)^2 T h + 1 + \big( \mu^2 - \tfrac12 (2\mu + \sigma^2)^2 \big) T h \Big) + O(h^2) = E \, \frac{\sigma^4}{2} \, T h + O(h^2) . $$
The square root is $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2} \, (1 + O(h))$.
:::

::: solution exr:ssde-lamperti
Here $F' = 1/\sigma$ and $F'' = -\sigma'/\sigma^2$. Itô's formula gives
$$ dY = \frac{b(X)}{\sigma(X)} \, dt + dB - \frac12 \frac{\sigma'(X)}{\sigma(X)^2} \sigma(X)^2 \, dt = \Big( \frac{b}{\sigma} - \frac{\sigma'}{2} \Big) (F^{-1}(Y)) \, dt + dB . $$
For geometric Brownian motion, $b(x) = \mu x$ and $\sigma(x) = \sigma x$ on $(0, \infty)$, where $S$ lives. Then $b/\sigma - \sigma'/2 = \mu/\sigma - \sigma/2$ is constant, so $Y = (\log S)/\sigma$ is a Brownian motion with the drift $\mu/\sigma - \sigma/2$. This is @eq:ssde-gbm-solution again.
:::

::: solution exr:ssde-cube
$X = 0$ solves the equation, as both sides vanish. For $X = B^3$ the real cube root gives $X^{1/3} = B$ and $X^{2/3} = B^2$, and Itô's formula gives $d(B^3) = 3B^2 \, dB + 3B \, dt = 3 X^{1/3} \, dt + 3 X^{2/3} \, dB$. The diffusion coefficient satisfies the hypothesis of @thm:ssde-yamada: $\lvert x^{2/3} - y^{2/3} \rvert \le \lvert x - y \rvert^{2/3}$, and $h(u) = 3 u^{2/3}$ satisfies @eq:ssde-osgood, as $\frac23 \ge \frac12$. The drift $3 x^{1/3}$ is not Lipschitz at $0$, and this is the hypothesis that fails.
:::

::: solution exr:ssde-cir-feller
Let $T = T_a \wedge T_b$. On $[a, b]$ the generator is $\mathcal{L} f = \frac12 \sigma^2 y f'' + \kappa (\theta - y) f'$. For $g(y) = e^{\lambda y}$ with $\lambda > 0$, $\mathcal{L} g \ge e^{\lambda a} (\frac12 \sigma^2 a \lambda^2 - \kappa b \lambda) \ge 1$ on $[a, b]$ for $\lambda$ large. Then $g(X_{t \wedge T}) - \int_0^{t \wedge T} \mathcal{L} g(X_s) \, ds$ is a martingale, since the integrand of its stochastic integral is bounded, and $\mathbb{E}(t \wedge T) \le \mathbb{E} g(X_{t \wedge T}) \le e^{\lambda b}$. By monotone convergence $\mathbb{E} T \le e^{\lambda b}$, so $T < \infty$ almost surely.

Replace $s$ outside $[a/2, 2b]$ by a function that makes it $C^2$ on $\mathbb{R}$. Then $\mathcal{L} s = 0$ on $[a, b]$, so $s(X_{t \wedge T})$ is a bounded martingale, and as $t \to \infty$, $s(x) = \mathbb{E} s(X_T) = s(a) p + s(b) (1 - p)$ with $p = \mathbb{P}(T_a < T_b)$. This gives the formula.

For $\nu \ge 1$, $s'(y) \ge y^{-\nu}$ on $(0, 1]$, so $s(a) \to -\infty$ as $a \downarrow 0$. Let $T_0$ be the hitting time of $0$. A continuous path from $x$ passes $a$ before $0$, so $\mathbb{P}(T_0 < T_b) \le \mathbb{P}(T_a < T_b) \to 0$ as $a \downarrow 0$. Since the paths are continuous, $T_b \to \infty$ as $b \to \infty$, and $\mathbb{P}(T_0 < \infty) = 0$.
:::

::: solution exr:ssde-ou-markov
By @eq:ssde-ou at the times $t + s$ and $t$,
$$ X_{t + s} = e^{-\theta s} X_t + \sigma \int_t^{t + s} e^{-\theta (t + s - r)} \, dB_r . $$
The integral $I$ is a limit of sums of $e^{-\theta(t + s - r_k)} (B_{r_{k + 1}} - B_{r_k})$ with $r_k \ge t$, so it is independent of $\mathcal{F}_t$, and it is Gaussian with mean $0$ and the variance $v_s = \sigma^2 (1 - e^{-2\theta s})/(2\theta)$. For $A \in \mathcal{F}_t$ and bounded Borel $f$, independence and Fubini's theorem give $\mathbb{E}[f(e^{-\theta s} X_t + I) ; A] = \mathbb{E}[P_s f(X_t) ; A]$ with
$$ P_s f(x) = \int_{\mathbb{R}} f \big( e^{-\theta s} x + \sqrt{v_s} \, z \big) \, (2\pi)^{-1/2} e^{-z^2/2} \, dz . $$
So $\mathbb{E}[f(X_{t + s}) \mid \mathcal{F}_t] = P_s f(X_t)$.
:::

::: solution exr:ssde-holder-alpha
1. For $0 < \alpha \le 1$, $\lvert \lvert x \rvert^\alpha - \lvert y \rvert^\alpha \rvert \le \lvert x - y \rvert^\alpha$, and $h(u) = u^\alpha$ satisfies @eq:ssde-osgood exactly when $2\alpha \ge 1$. So for $\alpha \ge \frac12$, @thm:ssde-yamada with $b = 0$ gives pathwise uniqueness. Since $0$ is a solution, every solution from $0$ is $0$.
2. Since $\mathbb{E} \lvert Z \rvert^{-2\alpha} < \infty$ for a standard normal $Z$ and $2\alpha < 1$, $\mathbb{E} A_t = \mathbb{E} \lvert Z \rvert^{-2\alpha} \int_0^t s^{-\alpha} \, ds < \infty$, so $A$ is finite. Its integrand is positive, so $A$ is continuous and strictly increasing. By scaling, $A_t$ has the law of $t^{1 - \alpha} A_1$, so $\mathbb{P}(A_t \le M) \to 0$ as $t \to \infty$ for every $M$, and $A_\infty = \infty$. So the inverse $\gamma = A^{-1}$ is defined on $[0, \infty)$, continuous and strictly increasing. Each $\gamma_t$ is a stopping time, as $\{ \gamma_t \le u \} = \{ A_u \ge t \}$. Let $\mathcal{G}_t = \mathcal{F}_{\gamma_t}$. For each $n$ the martingales $W_{u \wedge n}$ and $W_{u \wedge n}^2 - u \wedge n$ are closed by their values at $u = n$, so optional stopping at the times $\gamma_t$ shows that $W_{\gamma_t \wedge n}$ and $W_{\gamma_t \wedge n}^2 - \gamma_t \wedge n$ are $(\mathcal{G}_t)$ martingales. They are $X = W_\gamma$ and $X^2 - \gamma$ stopped at $A_n$, which is a $(\mathcal{G}_t)$ stopping time, as $\gamma_t \ge n$ exactly when $t \ge A_n$. As $A_n \to \infty$, $X$ is a continuous local martingale with $\langle X \rangle = \gamma$. The substitution $u = A_r$ gives
$$ \int_0^t \lvert X_u \rvert^{2\alpha} \, du = \int_0^{\gamma_t} \lvert W_r \rvert^{2\alpha} \lvert W_r \rvert^{-2\alpha} \, dr = \gamma_t , $$
since $W$ spends the time $0$ at $0$. In the same way $\int_0^t \mathbf{1}_{X_u = 0} \, du = \int_0^{\gamma_t} \mathbf{1}_{W_r = 0} \, dA_r = 0$. So $\beta$ has $\langle \beta \rangle_t = \int_0^t \mathbf{1}_{X_u \ne 0} \, du = t$, and it is a Brownian motion by @thm:bdg-levy. Finally $\int_0^t \lvert X \rvert^\alpha \, d\beta = X_t - \int_0^t \mathbf{1}_{X = 0} \, dX$, and the last integral has the bracket $\int_0^t \mathbf{1}_{X_u = 0} \lvert X_u \rvert^{2\alpha} \, du = 0$. So $X$ solves the equation driven by $\beta$, and so does $0$. Since $\langle X \rangle_t = \gamma_t > 0$ for $t > 0$, the two differ, and pathwise uniqueness fails.
:::

::: solution exr:ssde-em-gbm-mc
The test of `examples/P6/sde` calls `GBMErrors(NewSource(6), 1, 1, 1, 1, ks, 4000)` with $k = 4, \dots, 10$ and compares with `EulerGBMError(1, 1, 1, 1, 1<<k)`.

| $h$ | Euler, sample | Euler, exact | Milstein, sample |
| --- | --- | --- | --- |
| $2^{-4}$ | $0.8252$ | $0.8805$ | $0.4335$ |
| $2^{-5}$ | $0.5392$ | $0.5988$ | $0.2265$ |
| $2^{-6}$ | $0.3675$ | $0.4114$ | $0.1132$ |
| $2^{-7}$ | $0.2668$ | $0.2858$ | $0.0595$ |
| $2^{-8}$ | $0.2097$ | $0.2002$ | $0.0284$ |
| $2^{-9}$ | $0.1363$ | $0.1408$ | $0.0146$ |
| $2^{-10}$ | $0.0940$ | $0.0993$ | $0.0072$ |

The fitted slopes are $0.506$ for Euler and Maruyama and $0.988$ for Milstein. The leading term of @exr:ssde-em-gbm-formula is $e^{1.5} \sqrt{h/2} = 3.169 \sqrt h$, which gives $0.0990$ at $h = 2^{-10}$. The sample errors stay within $11$ percent of the exact ones, a wider band than in @ex:ssde-em-gbm. With $\sigma = 1$ the squared error has heavy tails, as $S_1$ is log-normal with the variance $\sigma^2 = 1$ of its logarithm, and $4000$ paths see few of the large values.
:::

::: solution exr:ssde-gronwall-lean
The lemma `norm_le_gronwallBound_of_norm_deriv_right_le` bounds $\lvert f(t) \rvert$ by `gronwallBound δ K ε (t - a)` when $\lvert f(a) \rvert \le \delta$ and $\lvert f'(t) \rvert \le K \lvert f(t) \rvert + \varepsilon$. With $\delta = \lvert f(0) \rvert$, $\varepsilon = 0$ and $a = 0$, `gronwallBound_ε0` reduces the bound to $\delta e^{K t}$.

```lean
import Mathlib

example (f f' : ℝ → ℝ) (K T : ℝ) (hf : ∀ t, HasDerivAt f (f' t) t)
    (hK : ∀ t, |f' t| ≤ K * |f t|) :
    ∀ t ∈ Set.Icc (0 : ℝ) T, |f t| ≤ |f 0| * Real.exp (K * t) := by
  intro t ht
  have h := norm_le_gronwallBound_of_norm_deriv_right_le (f := f) (f' := f')
    (δ := |f 0|) (K := K) (ε := 0) (a := 0) (b := T)
    (fun x _ => (hf x).continuousAt.continuousWithinAt)
    (fun x _ => (hf x).hasDerivWithinAt)
    (by simp [Real.norm_eq_abs])
    (fun x _ => by simpa [Real.norm_eq_abs] using hK x) t ht
  rw [gronwallBound_ε0, sub_zero] at h
  simpa [Real.norm_eq_abs] using h
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
