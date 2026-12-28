---
title: "The linear quadratic regulator"
---

A controller keeps a noisy state near $0$. Pushing costs energy, and a large state costs too. The **linear quadratic regulator** is the problem with a linear state equation and quadratic costs. In one dimension let $n = m = 1$, $U = \mathbb{R}$, and
$$ dX_s = (a X_s + b u_s) \, ds + \sigma \, dB_s , \qquad f(x, u) = q x^2 + r u^2 , \qquad g(x) = g_T x^2 , $$ {#eq:hjb-lqr-problem}
with constants $a$, $\sigma$, $b \ne 0$, $q \ge 0$, $r > 0$ and $g_T \ge 0$. In this section $b$ is a constant and $r$ is the weight of the control, not an interest rate. The coefficients satisfy @eq:hjb-lipschitz with $K_M = \lvert a \rvert + \lvert b \rvert M + \lvert \sigma \rvert$, and every admissible control has a cost in $[0, \infty]$.

For a function $w$, the infimum in @eq:hjb-hjb is
$$ \inf_{u \in \mathbb{R}} \Big( (a x + b u) \partial_x w + r u^2 \Big) = a x \, \partial_x w - \frac{b^2}{4 r} (\partial_x w)^2 , \quad \text{attained at } u = -\frac{b}{2 r} \partial_x w . $$
The costs are quadratic, so we try $w(t, x) = p(t) x^2 + c(t)$. Then @eq:hjb-hjb reads $(p' + 2 a p - b^2 p^2 / r + q) x^2 + c' + \sigma^2 p = 0$ for all $x$, which holds when
$$ p'(t) = -2 a p(t) + \frac{b^2}{r} p(t)^2 - q , \quad p(T) = g_T , \qquad c(t) = \sigma^2 \int_t^T p(s) \, ds . $$ {#eq:hjb-riccati}
The first equation is a Riccati equation. The minimizing control is then $u = -(b/r) p(t) x$.

::: theorem thm:hjb-lqr (The regulator)
The equation @eq:hjb-riccati has a solution $p \ge 0$ on $[0, T]$, and only one. The value of the problem @eq:hjb-lqr-problem is
$$ v(t, x) = p(t) x^2 + \sigma^2 \int_t^T p(s) \, ds , $$ {#eq:hjb-lqr-value}
and the linear feedback $\alpha^*(s, x) = -(b/r) p(s) x$ is optimal from every start.
:::

::: proof
*A solution of the Riccati equation.* Let $k = b^2 g_T / r \ge 0$ and $D = \sqrt{a^2 + b^2 q / r} \ge \lvert a \rvert$. Let $y$ solve the linear equation $y'' + 2 a y' - (b^2 q / r) y = 0$ with $y(T) = 1$ and $y'(T) = -k$. Its characteristic roots are $\lambda_{\pm} = -a \pm D$, with $\lambda_- \le 0 \le \lambda_+$.

If $D > 0$, then $y(t) = \alpha e^{\lambda_+ (t - T)} + \beta e^{\lambda_- (t - T)}$ with $\alpha + \beta = 1$ and $\alpha \lambda_+ + \beta \lambda_- = -k$, so $\beta = (D - a + k)/(2 D) \ge 0$. For $t \le T$, if $\alpha \ge 0$ both terms are positive. If $\alpha < 0$, then $\beta > 1$ and $e^{\lambda_- (t - T)} \ge e^{\lambda_+ (t - T)}$, so $y(t) \ge (\alpha + \beta) e^{\lambda_+ (t - T)} > 0$. If $D = 0$, then $a = q = 0$ and $y(t) = 1 + k (T - t) > 0$. In each case $y > 0$ on $(-\infty, T]$, and we put $p = -(r / b^2) \, y' / y$. Then $p(T) = (r / b^2) k = g_T$, and
$$ p' = -\frac{r}{b^2} \Big( \frac{y''}{y} - \frac{y'^2}{y^2} \Big) = -\frac{r}{b^2} \Big( -2 a \frac{y'}{y} + \frac{b^2 q}{r} \Big) + \frac{b^2}{r} p^2 = -2 a p - q + \frac{b^2}{r} p^2 . $$
So $p$ is a smooth solution of @eq:hjb-riccati on $[0, T]$.

*Verification.* Let $c$ be as in @eq:hjb-riccati and $w = p x^2 + c$. Then $w$ is smooth, $w(T, \cdot) = g$, and $\lvert w \rvert \le C (1 + x^2)$. For every $u$, completing the square gives
$$ \partial_t w + L^u w + f(x, u) = (p' + 2 a p + q) x^2 + c' + \sigma^2 p + 2 b p x u + r u^2 = r \Big( u + \frac{b}{r} p x \Big)^2 \ge 0 , $$
with equality exactly at $u = \alpha^*(t, x)$. The feedback coefficients $y \mapsto a y + b \alpha^*(s, y) = (a - b^2 p(s)/r) y$ and $\sigma$ satisfy @eq:ssde-lipschitz, since $p$ is bounded on $[0, T]$. By @prop:hjb-state (2) the feedback is admissible, and its cost is finite, since its state has finite moments and $\lvert u^*_s \rvert \le C \lvert X^*_s \rvert$. Both parts of @thm:hjb-verification give @eq:hjb-lqr-value and the optimality of $\alpha^*$.

*Sign and uniqueness.* The costs are at least $0$, so $p(t) x^2 + c(t) = v(t, x) \ge 0$ for all $x$, and $p(t) \ge 0$. If $\tilde p$ is another solution on $[0, T]$, the verification step applies to it as well, so $\tilde p(t) x^2 + \tilde c(t) = v(t, x) = p(t) x^2 + c(t)$ for all $x$, and $\tilde p = p$.
:::

The optimal feedback does not depend on $\sigma$. The noise only adds the constant $\sigma^2 \int_t^T p$ to the value (@exr:hjb-sigma). The substitution $p = -(r / b^2) y'/y$ turns the Riccati equation into a linear equation of the second order. Chapter N4 treats this substitution in general (@thm:foe-riccati-linear). The proof above only needs the explicit check.

@fig:hjb-riccati shows $p$ for $a = -\frac12$, $b = q = r = 1$ and $g_T = 0$. The equation is then $p' = p + p^2 - 1$. Its constant solutions are the roots of $p^2 + p - 1 = 0$, and as the horizon grows, $p(0)$ tends to the positive root $(\sqrt5 - 1)/2 = 0.618034$, the golden ratio minus $1$. The function `RiccatiLimit` of `examples/P6/control` returns this root for any $a$, $b$, $q$ and $r$.

::: figure fig:hjb-riccati {fig=p6-hjb-riccati width=0.75}
The solution $p$ of $p' = p + p^2 - 1$ with $p(T) = 0$, the Riccati equation @eq:hjb-riccati for $a = -\frac12$, $b = q = r = 1$, $g_T = 0$, on $[0, T]$ for $T = 1$ (solid), $2$ (dashed), $4$ (dash-dot) and $8$ (dotted). Each curve is $0$ at its horizon and rises as $t$ goes back. The values $p(0)$ approach the level $0.618$ (the thin horizontal line).
:::

::: algorithm alg:hjb-riccati (The Riccati equation backward in time)
The array `p` holds $p$ at the grid times $k h$, $h = T/n$, with `p[n]` $= g_T$. Each step is one step of the classical method of Runge and Kutta backward in time, and `c` accumulates $\sigma^2 \int p$ by the trapezoid rule.

```go file=examples/P6/control/control.go region=riccati
for k := n; k > 0; k-- {
    y := p[k]
    k1 := riccatiRHS(y, a, b, q, r)
    k2 := riccatiRHS(y-h/2*k1, a, b, q, r)
    k3 := riccatiRHS(y-h/2*k2, a, b, q, r)
    k4 := riccatiRHS(y-h*k3, a, b, q, r)
    p[k-1] = y - h/6*(k1+2*k2+2*k3+k4)
    c[k-1] = c[k] + sigma*sigma*h/2*(p[k]+p[k-1])
}
```
:::

On our test machine, with $1000$ steps per unit of time, the code gives $p(0) = 0.530330$, $0.608320$, $0.617923$ and $0.618034$ for $T = 1$, $2$, $4$ and $8$. For $a = 0$, $b = q = r = 1$ and $g_T = 0$ the equation is $p' = p^2 - 1$, and its solution is $p(t) = \tanh(T - t)$, which tends to $1$; the code gives $0.761594$, $0.964028$, $0.999329$ and $1.000000$.

The equation @eq:hjb-hjb can also be solved on a grid, without the guess $w = p x^2 + c$. This is how one treats problems with no closed form.

::: algorithm alg:hjb-regulator-fd (The equation on a grid)
The array `v` holds $w(t, \cdot)$ at the points `x[i]` of $[-L, L]$ with the spacing `dx`. One step of length `dt` goes from the time $t$ to $t - $ `dt` by the explicit scheme with central differences for $w_t + a x w_x + \frac12 \sigma^2 w_{xx} + q x^2 - b^2 w_x^2/(4 r) = 0$. The two end values come from the Riccati solution.

```go file=examples/P6/control/control.go region=regulatorfd
for k := nt; k > 0; k-- {
    for i := 1; i < nx-1; i++ {
        vx := (v[i+1] - v[i-1]) / (2 * dx)
        vxx := (v[i+1] - 2*v[i] + v[i-1]) / (dx * dx)
        w[i] = v[i] + dt*(a*x[i]*vx+sigma*sigma/2*vxx+q*x[i]*x[i]-b*b*vx*vx/(4*r))
    }
    w[0] = p[k-1]*L*L + c[k-1]
    w[nx-1] = w[0]
    v, w = w, v
}
```
:::

For $a = 0$, $b = q = r = 1$, $\sigma = 0.5$, $g_T = 0$ and $T = 1$, the exact value is $v(0, x) = \tanh(1) \, x^2 + 0.25 \log \cosh 1$. With $L = 4$, $161$ points and $4000$ steps, the scheme gives $v(0, 1) = 0.87007$ against the exact $0.87004$. The explicit scheme is stable only when `dt` is small against `dx` squared; here $\sigma^2 \, dt / dx^2 = 0.025$.

The same method solves problems on an infinite horizon with a discount. The next example is the one behind the level $0.618$.

::: example ex:hjb-golden (A discounted regulator)
Let $dX = u \, dt + \sigma \, dB$ on $[0, \infty)$ from $x$, and minimize $J(x; u) = \mathbb{E} \int_0^\infty e^{-s} (X_s^2 + u_s^2) \, ds$ over the controls that are admissible on each $[0, T]$. Let $p = (\sqrt5 - 1)/2$, so $p^2 + p - 1 = 0$, and let $w(x) = p x^2 + p \sigma^2$. We claim that the value is
$$ v(x) = 0.618 \, x^2 + 0.618 \, \sigma^2 \quad \text{(to three digits)}, $$
attained by the feedback $u = -p X$.

Itô's formula (@cor:itof-time) for $e^{-s} w(X_s)$ gives
$$ e^{-T} w(X_T) = w(x) + \int_0^T e^{-s} \big( -w + u_s w' + \tfrac12 \sigma^2 w'' \big)(X_s) \, ds + \int_0^T e^{-s} w'(X_s) \sigma \, dB_s . $$
The last integral has the mean $0$ (@thm:itoi-integral), since $\mathbb{E} \int_0^T X_s^2 \, ds < \infty$. A direct computation with $p^2 + p - 1 = 0$ gives $-w + u w' + \frac12 \sigma^2 w'' + x^2 + u^2 = (u + p x)^2$. So
$$ \mathbb{E} \int_0^T e^{-s} (X_s^2 + u_s^2) \, ds = w(x) - e^{-T} \mathbb{E} \, w(X_T) + \mathbb{E} \int_0^T e^{-s} (u_s + p X_s)^2 \, ds . $$
If $J(x; u) < \infty$, then $\int_0^\infty e^{-s} \mathbb{E} X_s^2 \, ds < \infty$, so $e^{-T} \mathbb{E} X_T^2 \to 0$ along a sequence $T_j \to \infty$. Along it $e^{-T_j} \mathbb{E} \, w(X_{T_j}) \to 0$, and monotone convergence (@thm:mct-monotone) gives $J(x; u) = w(x) + \mathbb{E} \int_0^\infty e^{-s} (u_s + p X_s)^2 \, ds \ge w(x)$. The feedback $u = -p X$ is admissible on each $[0, T]$ by @prop:hjb-state (2). For it, Itô's formula for $X^2$ shows that $m(s) = \mathbb{E} X_s^2$ satisfies $m(s) = x^2 + \int_0^s (\sigma^2 - 2 p \, m(r)) \, dr$, so $m(s) = \sigma^2/(2p) + (x^2 - \sigma^2/(2p)) e^{-2 p s}$ is bounded. Then the cost is finite and the last term vanishes, so $J(x; -pX) = w(x)$.

The process $Y_s = e^{-s/2} X_s$ with the control $e^{-s/2} u_s$ turns this problem into a regulator without a discount, with $a = -\frac12$, $b = q = r = 1$ and the noise $\sigma e^{-s/2} \, dB_s$. This is why $p(0)$ in @fig:hjb-riccati tends to the same root. Without the discount, $p(0) = \tanh T$ tends to $1$ instead.
:::

@fig:hjb-lqr-paths shows what the feedback does.

::: figure fig:hjb-lqr-paths {fig=p6-hjb-lqr-paths width=0.75}
Three paths of $dX = u \, dt + 0.5 \, dB$ from $X_0 = 2$ on $[0, 5]$, each under the control $u = 0$ (thin) and under the optimal feedback $u = -0.618 X$ of @ex:hjb-golden (thick), with the same noise. Without control the paths wander. Under the feedback they fall to $0$ and stay near it.
:::

::: check chk:hjb-lqr
1. Find $p$ and $v$ for @eq:hjb-lqr-problem with $a = q = 0$, $b = r = 1$ and $g_T = 1$.
2. For $g_T = 0$ and $q > 0$, find $p'(T)$ from @eq:hjb-riccati. Why does $p(t)$ become positive as soon as $t < T$?
:::
