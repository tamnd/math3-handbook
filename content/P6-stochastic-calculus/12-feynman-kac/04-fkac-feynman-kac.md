---
title: "The formula of Feynman and Kac"
---

Let $X$ be an Itô diffusion with the generator $\mathcal{L}$, and let $V$ be a function on $\mathbb{R}^d$, the potential. Along a path we write
$$ Z_s = \exp\Big( -\int_0^s V(X_r) \, dr \Big) . $$ {#eq:fkac-weight}
It is continuous, adapted and of finite variation, with $dZ_s = -V(X_s) Z_s \, ds$. A function $g$ has polynomial growth if $\lvert g(x) \rvert \le C (1 + \lvert x \rvert^p)$ for constants $C$ and $p$.

::: theorem thm:fkac-feynman-kac (The formula of Feynman and Kac)
Let $V$ be continuous with $V \ge -c$ for a constant $c \ge 0$, and let $f$ be continuous with polynomial growth. Let $u$ be continuous on $[0, \infty) \times \mathbb{R}^d$, in $C^{1,2}((0, \infty) \times \mathbb{R}^d)$, with
$$ \begin{gathered} \partial_t u = \mathcal{L} u - V u \quad \text{on } (0, \infty) \times \mathbb{R}^d , \\ u(0, \cdot) = f , \end{gathered} $$ {#eq:fkac-fk-equation}
and assume that for each $T$ there are $C_T$ and $p$ with $\lvert u(t, x) \rvert \le C_T (1 + \lvert x \rvert^p)$ on $[0, T] \times \mathbb{R}^d$. Then
$$ u(t, x) = \mathbb{E}_x \Big[ \exp\Big( -\int_0^t V(X_s) \, ds \Big) f(X_t) \Big] . $$ {#eq:fkac-fk}
:::

This is the **Feynman-Kac formula**. For $V = 0$ it extends @thm:fkac-backward to solutions of polynomial growth.

::: proof
Fix $t > 0$ and $x$, and let $0 < \varepsilon < t$. Let $v(s, y) = u(t - s, y)$, and let $g = \chi \psi_R v$ with the cut-offs of the proof of @thm:fkac-backward. Let $\tau_R = \inf\{s : \lvert X_s \rvert \ge R\}$ and $\tau = (t - \varepsilon) \wedge \tau_R$. As $Z$ has finite variation, Itô's formula with time (@cor:itof-time) and the product rule (@thm:itof-product) give
$$ \begin{aligned} d\big( Z_s \, g(s, X_s) \big) &= Z_s (\partial_s + \mathcal{L} - V) g(s, X_s) \, ds \\ &\quad + Z_s \nabla_y g(s, X_s) \, \sigma(X_s) \, dB_s . \end{aligned} $$
For $s \le \tau$, $g = v$ near $(s, X_s)$, and $(\partial_s + \mathcal{L} - V) v = 0$ there. As $0 < Z_s \le e^{ct}$ and $\nabla_y g \, \sigma$ is bounded, the $dB$ integral is a martingale, and optional stopping at $\tau$ gives
$$ \mathbb{E}_x \big[ Z_\tau \, v(\tau, X_\tau) \big] = v(0, x) = u(t, x) . $$
It remains to let $R \to \infty$ and then $\varepsilon \to 0$, and for this we bound a moment. We may take $p \ge 1$. Let $H(y) = 1 + \lvert y \rvert^2$ and $h = H^p$. Then $\nabla h = 2p H^{p - 1} y$ and
$$ \nabla^2 h = 2p H^{p - 1} I + 4p (p - 1) H^{p - 2} \, y y^T . $$
Let $K$ be the constant of @eq:ssde-lipschitz. Then $\lvert b(y) \rvert \lvert y \rvert \le 2K H(y)$, $\operatorname{tr} a = \lvert \sigma \rvert^2 \le 2K^2 H$ and $y^T a y \le \lvert \sigma \rvert^2 \lvert y \rvert^2 \le 2K^2 H^2$. So
$$ \begin{aligned} \mathcal{L} h &= 2p H^{p - 1} \, b \cdot y + p H^{p - 1} \operatorname{tr} a \\ &\quad + 2p (p - 1) H^{p - 2} \, y^T a y \le C h , \end{aligned} $$
with $C = 4pK + 2pK^2 + 4p(p - 1) K^2$. By @cor:itof-time, $d(e^{-Cs} h(X_s)) = e^{-Cs} (\mathcal{L} h - C h)(X_s) \, ds + e^{-Cs} \nabla h(X_s) \, \sigma(X_s) \, dB_s$. Up to $\tau_R$ the $dB$ integrand is bounded, so the stopped integral is a martingale (@thm:itoi-integral), and the $ds$ term is at most $0$. As $e^{-C(s \wedge \tau_R)} \ge e^{-Cs}$, we get $\mathbb{E}_x h(X_{s \wedge \tau_R}) \le e^{Cs} h(x)$ for $s \ge 0$, and by Fatou's lemma $\mathbb{E}_x h(X_s) \le e^{Cs} h(x)$. The same argument, with optional stopping at a stopping time $\sigma \le t \wedge \tau_R$, gives $\mathbb{E}_x h(X_\sigma) \le e^{Ct} h(x)$ for every such $\sigma$.

Let $R = n$ and $\tau = (t - \varepsilon) \wedge \tau_n$. As $1 + \lvert y \rvert^p \le 2 h(y)^{1/2}$, the variables $Y_n = Z_\tau v(\tau, X_\tau)$ satisfy $\lvert Y_n \rvert \le 2 e^{ct} C_t \, h(X_\tau)^{1/2}$, so $\mathbb{E}_x Y_n^2 \le 4 e^{2ct} C_t^2 \, e^{Ct} h(x)$ for all $n$, by the bound for $\mathbb{E}_x h(X_\sigma)$ with $\sigma = \tau$. A sequence bounded in $L^2$ is uniformly integrable, since $\mathbb{E}[\lvert Y \rvert ; \lvert Y \rvert > M] \le \mathbb{E} Y^2 / M$. The paths are continuous, so $\tau = t - \varepsilon$ for large $n$, and Vitali's theorem (@thm:mct-vitali) gives $u(t, x) = \mathbb{E}_x [Z_{t - \varepsilon} \, u(\varepsilon, X_{t - \varepsilon})]$. Now let $\varepsilon = 1/n \to 0$. The integrand tends to $Z_t f(X_t)$, since $u$ is continuous, and it is bounded in $L^2$ by the same estimate with $\mathbb{E}_x h(X_{t - \varepsilon}) \le e^{Ct} h(x)$. Vitali's theorem again gives @eq:fkac-fk.
:::

For $V \ge 0$ the formula reads as killing. Let the path die at $\zeta = \inf\{s : \int_0^s V(X_r) \, dr > e\}$ for an exponential time $e$ with mean $1$, independent of $B$. Then $\mathbb{P}(\zeta > t \mid X) = Z_t$, and @eq:fkac-fk is $\mathbb{E}_x[f(X_t) ; \zeta > t]$, the mean over the paths alive at $t$ (@fig:fkac-killing). For a constant $V = r$ the weight is the discount $e^{-rt}$, the form that Chapter 11 uses for the equation of Black and Scholes.

::: figure fig:fkac-killing {fig=p6-fkac-killing width=0.95 panels=2}
(a) The first $20$ paths of @ex:fkac-quadratic, Brownian paths from $0$ on $[0, 1]$, each with a darkness equal to its weight $\exp(-\int_0^1 B_s^2 \, ds)$. The paths near $0$ are dark, and the paths that wander far are faint. (b) A histogram of the $10000$ weights, with the exact mean $0.6776$ as a dashed line.
:::

@thm:fkac-feynman-kac assumes a solution. For Brownian motion and smooth bounded data the mean is one.

::: theorem thm:fkac-existence (The mean solves the equation)
Let $X = x + B$ with $B$ a Brownian motion in $\mathbb{R}^d$, so $\mathcal{L} = \frac12 \Delta$. Let $V, f \in C^2_b(\mathbb{R}^d)$. Then
$$ u(t, x) = \mathbb{E} \Big[ \exp\Big( -\int_0^t V(x + B_s) \, ds \Big) f(x + B_t) \Big] $$
is bounded, in $C^{1,2}([0, \infty) \times \mathbb{R}^d)$, and solves $\partial_t u = \frac12 \Delta u - V u$ with $u(0, \cdot) = f$.
:::

::: proof
Fix $T > 0$, and write $I(t, x) = \int_0^t V(x + B_s) \, ds$ and $F(t, x) = e^{-I(t, x)} f(x + B_t)$, so $u = \mathbb{E} F$.

*Step 1: the derivatives in $x$.* By differentiation under the integral (@thm:mct-parameter-derivative), $\partial_i I = \int_0^t \partial_i V(x + B_s) \, ds$ and $\partial_{ij} I = \int_0^t \partial_{ij} V(x + B_s) \, ds$. By the product and chain rules, $F$, $\partial_i F$ and $\partial_{ij} F$ are sums of products of $e^{-I}$, these integrals, and $f$ and its derivatives at $x + B_t$. So they are bounded by one constant for $t \le T$, all $x$ and all paths, and continuous in $(t, x)$. Two more uses of @thm:mct-parameter-derivative and dominated convergence give $u(t, \cdot) \in C^2$, with $\partial_{ij} u = \mathbb{E} \, \partial_{ij} F$ bounded and continuous in $(t, x)$.

*Step 2: one step of the Markov property.* Let $h > 0$ and $Z_h = e^{-I(h, x)}$. By @thm:ctm-strong-markov at the time $h$, $W_s = B_{h + s} - B_h$ is a Brownian motion independent of $\mathcal{F}_h$, and $F(t + h, x) = Z_h \, G(x + B_h, W)$ with
$$ G(y, w) = \exp\Big( -\int_0^t V(y + w_s) \, ds \Big) f(y + w_t) . $$
As $(Z_h, B_h)$ is $\mathcal{F}_h$-measurable, Fubini's theorem lets us freeze $y$, and $\mathbb{E} \, G(y, W) = u(t, y)$. So
$$ u(t + h, x) = \mathbb{E} \big[ Z_h \, u(t, x + B_h) \big] . $$ {#eq:fkac-markov-step}

*Step 3: the derivative in $t$.* Let $w = \frac12 \Delta u - V u$, bounded and continuous by Step 1, and $q = u(t, \cdot)$. By Itô's formula and the product rule, $Z_h \, q(x + B_h) - q(x)$ is
$$ \begin{aligned} &\int_0^h Z_s \big( \tfrac12 \Delta q - V q \big)(x + B_s) \, ds \\ &\quad + \int_0^h Z_s \nabla q(x + B_s) \, dB_s , \end{aligned} $$
and the last integral has mean $0$. With @eq:fkac-markov-step and Fubini's theorem,
$$ \begin{aligned} &\frac{u(t + h, x) - u(t, x)}{h} \\ &\qquad = \frac1h \int_0^h \mathbb{E} \big[ Z_s \, w(t, x + B_s) \big] \, ds . \end{aligned} $$
The integrand is bounded and tends to $w(t, x)$, so the right derivative at $t$ is $w(t, x)$. For the left derivative, the same identity at $t - h$ has $w(t - h, \cdot)$ in the integrand, and $\sup_{s \le h} \lvert Z_s \, w(t - h, x + B_s) - w(t, x) \rvert \to 0$ for each path by the joint continuity of $w$. So $\partial_t u = w$ is continuous, $u \in C^{1,2}$, and $u(0, \cdot) = f$.
:::

::: corollary cor:fkac-source (A source term)
In the setting of @thm:fkac-feynman-kac, let $g$ be continuous with polynomial growth, and let $v$ satisfy the same hypotheses as $u$ with $\partial_t v = \mathcal{L} v - V v + g$ and $v(0, \cdot) = f$. Then
$$ v(t, x) = \mathbb{E}_x \Big[ Z_t \, f(X_t) + \int_0^t Z_s \, g(X_s) \, ds \Big] . $$ {#eq:fkac-source}
:::

::: proof
In the proof of @thm:fkac-feynman-kac with $v$ in place of $u$, the $ds$ term up to $\tau$ is now $-Z_s \, g(X_s)$. So $\mathbb{E}_x[Z_\tau v(\tau, X_\tau)] = v(t, x) - \mathbb{E}_x \int_0^\tau Z_s g(X_s) \, ds$, and $\lvert \int_0^\tau Z_s g(X_s) \, ds \rvert \le e^{ct} C_g \int_0^t (1 + \lvert X_s \rvert^p) \, ds$, where $\lvert g(x) \rvert \le C_g (1 + \lvert x \rvert^p)$, with $p$ taken as the larger of the two exponents for $g$ and $v$. The right side does not depend on $R$ or $\varepsilon$, and its mean is at most $2 e^{ct} C_g \, t \, e^{Ct/2} h(x)^{1/2}$ by the moment bound of that proof. So dominated convergence for this term and the same two limits for the other give @eq:fkac-source.
:::

::: example ex:fkac-quadratic (A quadratic potential)
Let $d = 1$, $X = x + B$, $V(x) = \lambda x^2$ with $\lambda > 0$, and $f = 1$. Guess $u(t, x) = \exp(-\frac12 \alpha(t) x^2 - \gamma(t))$ with $\alpha(0) = \gamma(0) = 0$. Then $\partial_t u = (-\frac12 \alpha' x^2 - \gamma') u$ and $\partial_{xx} u = (\alpha^2 x^2 - \alpha) u$, and the equation $\partial_t u = \frac12 \partial_{xx} u - \lambda x^2 u$ becomes
$$ \alpha' = 2 \lambda - \alpha^2 , \qquad \gamma' = \tfrac12 \alpha . $$
With $\kappa = \sqrt{2\lambda}$ the solutions are $\alpha = \kappa \tanh(\kappa t)$ and $\gamma = \frac12 \log \cosh(\kappa t)$. So
$$ u(t, x) = (\cosh \kappa t)^{-1/2} \, e^{-\kappa \tanh(\kappa t) \, x^2 / 2} . $$
This $u$ is smooth and bounded, so @thm:fkac-feynman-kac gives
$$ \begin{aligned} \mathbb{E} \exp\Big( -\lambda \int_0^1 B_s^2 \, ds \Big) &= u(1, 0) \\ &= \big( \cosh \sqrt{2 \lambda} \big)^{-1/2} . \end{aligned} $$ {#eq:fkac-quadratic}
For $\lambda = 1$ this is $(\cosh \sqrt 2)^{-1/2} = 0.6776$. For $\lambda = \frac12$ it is $(\cosh 1)^{-1/2} = 0.8050$, the value that @eq:girs-quadratic found by a change of measure. Here an equation of Riccati does the work of Girsanov's theorem.

`FeynmanKacMC` with the seed $122$, $10000$ paths and $1000$ steps gives $0.6826$ with the standard error $0.0024$. `Implicit` on $[-6, 6]$ with $u = 0$ at the ends, $1200$ intervals in $x$ and $2000$ steps in $t$ gives $0.67760$, within $3.5 \cdot 10^{-5}$ of the exact value.
:::

::: algorithm alg:fkac-monte-carlo (The formula by simulation)
`FeynmanKacMC` runs the scheme of Euler and Maruyama, sums $V$ by the trapezoid rule, and takes the mean of the weights.

```go file=examples/P6/feynmankac/feynmankac.go region=fkmc
x, integral := x0, 0.0
for k := 0; k < n; k++ {
    y := x + b(x)*h + sigma(x)*sq*src.Normal()
    integral += 0.5 * h * (V(x) + V(y))
    x = y
}
w := math.Exp(-integral) * f(x)
```
:::

::: algorithm alg:fkac-implicit (The implicit scheme)
`Implicit` uses central differences in $x$ and the implicit rule $(u^{\text{new}} - u^{\text{old}})/\Delta t = \frac12 D^2 u^{\text{new}} - V u^{\text{new}}$ in $t$. With $r = \Delta t/(2 \Delta x^2)$ each step solves a tridiagonal system by the algorithm of Thomas.

```go file=examples/P6/feynmankac/feynmankac.go region=implicit
for j := 1; j <= m; j++ {
    diag := 1 + 2*r + dt*V(xs[j])
    if j == 1 {
        c[0], d[0] = -r/diag, u[1]/diag
        continue
    }
    den := diag + r*c[j-2]
    c[j-1] = -r / den
    d[j-1] = (u[j] + r*d[j-2]) / den
}
u[m] = d[m-1]
for j := m - 1; j >= 1; j-- {
    u[j] = d[j-1] - c[j-1]*u[j+1]
}
```
:::

For $V \ge 0$ the implicit rule is stable for every $\Delta t$: at a point $j$ where $\lvert u^{\text{new}}_j \rvert$ is largest, row $j$ gives $(1 + 2r) \lvert u^{\text{new}}_j \rvert \le \lvert u^{\text{old}}_j \rvert + 2r \lvert u^{\text{new}}_j \rvert$, so $\max_j \lvert u^{\text{new}}_j \rvert \le \max_j \lvert u^{\text{old}}_j \rvert$. The simulation works in any dimension, with an error like $n^{-1/2}$ in the number $n$ of paths. The grid grows fast with the dimension.

::: check chk:fkac-feynman-kac
1. Let $V = r$ be a constant. Check that $u(t, x) = e^{-rt} P_t f(x)$ solves @eq:fkac-fk-equation when $P_t f$ solves @eq:fkac-backward, and that @eq:fkac-fk gives the same function.
2. In @ex:fkac-quadratic, what is $u(t, x)$ as $t \to \infty$? Explain the limit with the killing reading.
:::
