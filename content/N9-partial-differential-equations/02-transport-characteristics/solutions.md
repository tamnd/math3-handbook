---
title: Solutions
---

## Check yourself

::: answer chk:pfo-opening
1. $u = \sin(x + 2t)$. The velocity is $-2$, so the wave moves to the left.
2. $u = e^{-t}(x - 3t)^2$. Then $u_t = -u - 6e^{-t}(x - 3t)$ and $3u_x = 6e^{-t}(x - 3t)$, so $u_t + 3u_x + u = 0$.
3. Smoke arrives when $x - bt < 0$, that is after $t = 3$. The reading is constant when $6 - 2t \le -1$, from $t = 3.5$ on.
:::

::: answer chk:pfo-flow
1. The flow is $\varphi_t(x, y) = (x + t, ye^{2t})$, so $u = g(x - t, ye^{-2t})$.
2. The function is constant on the lines with direction $(2, 3)$. So $u = f(3x - 2y)$ with $f \in C^1(\mathbb{R})$.
3. $\omega(1) = 1$, so the angle is $\pi$. The particle that is at $(1, 0)$ at the time $\pi$ started at $(-1, 0)$, and $u(1, 0, \pi) = -1$.
:::

::: answer chk:pfo-quasilinear
1. $x' = 1$, $y' = z$, $z' = -z$. So $x = x_0 + s$, $z = z_0 e^{-s}$ and $y = y_0 + z_0(1 - e^{-s})$.
2. On $y = 1$ the tangent is $(1, 0)$ and $a = (1, x)$, with the determinant $x$. The data are noncharacteristic for $x \ne 0$. On $y = x$ the tangent is $(1, 1)$ and $a = (x, x)$, so they are characteristic at every point.
3. $x = \xi + s$, $y = s$, $z' = z^2$, $z(0) = 1$ give $u = \frac{1}{1 - y}$, for $y < 1$.
:::

::: answer chk:pfo-breaking
1. For $\arctan$ we have $F' > 0$ and $T = \infty$. For $-\arctan$ the minimum of $F' = -\frac{1}{1 + x^2}$ is $-1$, so $T = 1$.
2. The speed $F = (1 + x)^{-2}$ is positive, so the values move to the right. It decreases, so larger values catch up with smaller ones, and the profile steepens.
3. Here $F' = -3x^2$ has the infimum $-\infty$. So $T = 0$, and part 2 of @thm:pfo-breaking excludes every $T' > 0$.
:::

::: answer chk:pfo-continuity
1. $\operatorname{div} b = 3$ and $J_t = e^{3t}$. So $\rho = e^{-3t} \rho_0(e^{-t}x)$.
2. The derivative is $\int \rho_t \, dx + \rho b \big|_{\varphi_t(\xi_1)}^{\varphi_t(\xi_2)} = \int \big( \rho_t + (\rho b)_x \big) dx = 0$.
3. Yes: $\partial_1 x_2 + \partial_2(-\sin x_1) = 0$.
:::

::: answer chk:pfo-population
1. $u = g(a - t)$ for $a \ge t$, and $u = 0$ for $a < t$.
2. $P' = u(0, t) - \mu P = (\beta_0 - \mu)P$, so $P(t) = P(0)e^{(\beta_0 - \mu)t}$.
3. In general no. $R_0$ doubles, but with constant rates $r_0$ changes from $\beta_0 - \mu$ to $2\beta_0 - \mu$.
:::

::: answer chk:pfo-generalized
1. At all points with $x \ne bt$.
2. $\int_0^\infty \int \psi_t \, dx \, dt = -\int \psi(x, 0) \, dx$. Every $\psi$ with $\int \psi(x, 0) \, dx \ne 0$ shows it.
3. $|g_k(x - bt) - g(x - bt)| \le \sup |g_k - g| \to 0$ for all $x$ and $t$.
:::

::: answer chk:pfo-upwind
1. $\lambda = 20\tau \le 1$, so $0 < \tau \le 0.05$.
2. After one step $U_1 = \frac12$, after two steps $U_1 = \frac34$ and $U_2 = \frac14$. The values for $j \le 0$ stay $1$, the others stay $0$.
3. For $\lambda = 1$ the scheme copies the left neighbor, and the wind covers exactly one cell in a time step. If $b(x)$ varies, then $\frac{b(x)\tau}{h} = 1$ cannot hold at every grid point.
:::

## Solutions

::: solution exr:pfo-gauss-shift
By @prop:pfo-constant, $u = e^{-(x - 3t)^2}$. At $t = 2$ the maximum is $1$, at $x = 6$.
:::

::: solution exr:pfo-growth-line
Start at $(\xi, 0)$. Then $x = \xi + s$, $y = 2s$ and $z = \xi e^s$. So $s = \frac y2$, $\xi = x - \frac y2$ and $u = (x - \frac y2)e^{y/2}$. Check: $u_x = e^{y/2}$ and $2u_y = -e^{y/2} + u$, with the sum $u$. The data are noncharacteristic, and each characteristic line meets $y = 0$ once, so the solution is unique.
:::

::: solution exr:pfo-linear-field
$x' = x$ gives the curves $(\xi e^t, t)$, which spread away from the vertical line $x = 0$. The solution is $u = g(xe^{-t})$, by @thm:pfo-transport. As $t \to \infty$ it tends to $g(0)$, because $g$ is continuous: the values near $0$ are spread over the whole line.
:::

::: solution exr:pfo-tanh
$F' = -\cosh^{-2} x$ has its minimum $-1$ at $0$. So $T = 1$. Since $g(0) = 0$, the solution breaks at $x = 0$.
:::

::: solution exr:pfo-hyperbolas
1. The characteristics $(x_0 e^s, y_0 e^{-s})$ are branches of the hyperbolas $xy = \text{const}$. In the open quadrant the one through $(x, y)$ meets the diagonal once, at $(\sqrt{xy}, \sqrt{xy})$. A solution is constant on it, so $u(x, y) = xy$, and this is a solution.
2. Both functions have the form $f(xy)$ with $f$ of class $C^1$, namely $f(p) = p$ and $f(p) = p + \min(p, 0)^2$. So $xu_x - yu_y = xyf' - xyf' = 0$. On the diagonal $p = x^2 \ge 0$ and $f(p) = x^2$. The characteristics with $xy < 0$ never meet the diagonal, so the data say nothing there. They determine $u$ where $xy > 0$, as in part 1.
:::

::: solution exr:pfo-source
The first term $e^{-ct}g(x - bt)$ is of class $C^1$ and solves the equation with $f = 0$, by the product rule. For the second, extend $f$ by $f(x, s) = f(x, 0)$ for $s < 0$. Let $G(x, t, s) = e^{-c(t - s)} f(x - b(t - s), s)$. It is continuous, with the continuous derivatives $\nabla_x G$ and
$$ G_t = -cG - b \cdot \nabla_x G . $$
Here $s$ is fixed, so no derivative of $f$ in its last variable is needed. Let $V(x, t, r) = \int_0^r G(x, t, s) \, ds$. By @lem:li-differentiate-under on compact boxes, the derivatives of $V$ in $x$ and $t$ are the integrals of the derivatives of $G$, and they are continuous. Also $V_r = G(x, t, r)$ is continuous. So $V$ is of class $C^1$, and by the chain rule $v(x, t) = V(x, t, t)$ is of class $C^1$ with
$$ v_t = G(x, t, t) + \int_0^t G_t \, ds = f(x, t) - cv - b \cdot \nabla v . $$
So $v$ solves @eq:pfo-source, and $v(x, 0) = 0$. The sum of the two terms has the initial value $g$.
:::

::: solution exr:pfo-quasilinear-line
The system $x' = z$, $y' = 1$, $z' = 1$ from the point $(\xi, \xi, \frac\xi2)$ gives $y = \xi + s$, $z = \frac\xi2 + s$ and $x = \xi + \frac{\xi s}{2} + \frac{s^2}{2}$. With $s = y - \xi$ we get $x = \xi + \frac{y(y - \xi)}{2}$, so $\xi = \frac{2x - y^2}{2 - y}$. Then
$$ u = y - \frac\xi2 = \frac{4y - y^2 - 2x}{2(2 - y)} . $$
On $y = x$ this is $\frac{2x - x^2}{2(2 - x)} = \frac x2$. The tangent is $(1, 1)$ and the direction is $(\frac\xi2, 1)$. They are parallel only for $\xi = 2$, at the point $(2, 2)$. The formula gives a solution for $y < 2$, and it has no meaning at $y = 2$, so $c = 2$.
:::

::: solution exr:pfo-only-zero
Fix a unit vector $\omega$, and let $w(r) = r u(r\omega)$ for $0 \le r \le 1$. Then $w' = u + r\omega \cdot \nabla u(r\omega) = 0$. So $w(r) = w(0) = 0$, and $u(r\omega) = 0$ for $r > 0$. By continuity $u(0) = 0$. Without the center, the same computation gives $u = \frac{f(\omega)}{r}$ with $f$ of class $C^1$ on the circle. These functions are homogeneous of degree $-1$, as in @ex:pfo-euler with $k = -1$. They are unbounded near $0$ unless $f = 0$.
:::

::: solution exr:pfo-square-integral
By @thm:pfo-transport, $u(x, t) = g(\varphi_{-t}(x))$. Substitute $x = \varphi_t(\xi)$, which is a $C^1$ bijection with the Jacobian determinant $J_t = 1$ by @eq:pfo-jacobian:
$$ \int u(x, t)^2 \, dx = \int g(\xi)^2 J_t(\xi) \, d\xi = \int g(\xi)^2 \, d\xi . $$
The integrals are finite, since $g$ is continuous with compact support. The same proof works for every continuous $h$ with $h(0) = 0$, since then $h \circ g$ has compact support too. If $h(0) \ne 0$, the integral over $\mathbb{R}^n$ does not converge.
:::

::: solution exr:pfo-characteristic-data
Let $e \ne 0$ be a vector normal to $a$, and write the points as $x = x_0 + sa + re$. In the coordinates $(s, r)$ the equation is $u_s + cu = 0$. Its $C^1$ solutions are $u = e^{-cs}w(r)$ with $w \in C^1(\mathbb{R})$ arbitrary. On $L$, where $r = 0$, we get $u = e^{-cs}w(0)$. If $g' + cg = 0$, then $g(s) = e^{-cs}g(0)$, and every $w$ with $w(0) = g(0)$ gives a solution, for example $w(r) = g(0) + \kappa r$ for each $\kappa \in \mathbb{R}$. If $g' + cg \ne 0$ somewhere, then $g$ is not a multiple of $e^{-cs}$, and no solution exists.
:::

::: solution exr:pfo-cube-root
1. $\Phi_T' = 1 + Tg'$ is $0$ at $\xi_0$. Since $g'$ has a minimum there, $g''(\xi_0) = 0$ and so $\Phi_T''(\xi_0) = 0$. The third derivative is $Tg'''(\xi_0)$. For $\xi \ne \xi_0$ we have $\Phi_T' > 0$, so $\Phi_T$ is strictly increasing. As $g$ is bounded, $\Phi_T$ is unbounded in both directions, and it is a bijection.
2. Let $x = \Phi_T(\xi)$ and $\eta = \xi - \xi_0$. Then $\Phi_T(\xi_0) = x^*$, and Taylor's formula gives $x - x^* = \frac16 Tg'''(\xi_0) \eta^3 (1 + o(1))$. The inverse of $\Phi_T$ is continuous, so $\eta \to 0$ as $x \to x^*$, and $\eta = \big( \frac{6(x - x^*)}{Tg'''(\xi_0)} \big)^{1/3}(1 + o(1))$. Now $u - g(\xi_0) = g(\xi) - g(\xi_0) = -\frac1T \eta (1 + o(1))$.
3. For the bump, $\xi_0 = \frac{1}{\sqrt3}$, $x^* = \sqrt3$ and $g'' = (6\xi^2 - 2)(1 + \xi^2)^{-3}$. At $\xi_0$ the first factor is $0$, so $g'''(\xi_0) = 12\xi_0 (1 + \xi_0^2)^{-3} = \frac{12}{\sqrt3} \cdot \frac{27}{64} = \frac{81}{16\sqrt3}$. Then $Tg'''(\xi_0) = \frac{8}{3\sqrt3} \cdot \frac{81}{16\sqrt3} = \frac92$, and
$$ u(x, T) - \tfrac34 \approx -\tfrac{3\sqrt3}{8} \big( \tfrac43 (x - \sqrt3) \big)^{1/3} . $$
For the sine, $\xi_0 = x^* = \pi$, $T = 1$ and $g'''(\pi) = 1$. The other minima of $g'$ are at isolated points, so $\Phi_T$ is still strictly increasing. We get $u \approx -\big( 6(x - \pi) \big)^{1/3}$. In both cases the tangent is vertical, as for a cube root.
:::

::: solution exr:pfo-two-transports
1. $v_t - cv_x = u_{tt} + cu_{xt} - cu_{tx} - c^2 u_{xx} = 0$, by @thm:schwarz. So $v(x, t) = v_0(x + ct)$ with $v_0 = v(\cdot, 0) = h + cg'$, which is of class $C^1$.
2. By @prop:pfo-source with damping $0$ and the source $v$,
$$ u(x, t) = g(x - ct) + \int_0^t v_0\big( x - c(t - s) + cs \big) \, ds = g(x - ct) + \frac{1}{2c} \int_{x - ct}^{x + ct} (h + cg') \, dy , $$
with $y = x - ct + 2cs$. The part with $g'$ is $\frac12 \big( g(x + ct) - g(x - ct) \big)$, and the formula follows.
:::

::: solution exr:pfo-population
Part 3. Let $\psi(r) = \int_0^A e^{-ra}\beta(a)S(a) \, da$. Since $\int \beta > 0$ and $\beta$ is piecewise continuous, $\beta \ge \delta > 0$ on some interval $[\alpha, \alpha']$ with $0 < \alpha < \alpha'$, and $S > 0$. So $\psi$ is strictly decreasing. It is continuous, because the integrand is bounded for $r$ in a bounded interval (@thm:mct-dominated). For $r > 0$ we have $\psi(r) \le \frac{\sup \beta}{r} \to 0$ as $r \to \infty$. For $r < 0$ we have $\psi(r) \ge \delta S(\alpha')(\alpha' - \alpha)e^{-r\alpha} \to \infty$ as $r \to -\infty$. So $\psi(r) = 1$ has exactly one root $r_0$. Since $\psi(0) = R_0$ and $\psi$ decreases, $r_0 > 0$ if and only if $R_0 > 1$, and $r_0 = 0$ if and only if $R_0 = 1$.

Part 4. By part 2 and linearity, $v = u - c_1 e^{r_0 t}w_0$ is a $C^1$ solution of @eq:pfo-age and @eq:pfo-births, and $v(a, 0) = g - c_1 w_0 \ge 0$. Put @eq:pfo-age-solution for $v$ into @eq:pfo-births. The part of the integral over $a \ge t$ contains only $v(a - t, 0) \ge 0$, so
$$ D(t) \ge \int_0^t \beta(a)S(a)D(t - a) \, da . $$
Let $D^- = \max(-D, 0)$ and $K = \sup \beta$. Since $D \ge -D^-$ and $S \le 1$, we get $D(t) \ge -K\int_0^t D^-(s) \, ds$, and so $D^-(t) \le K\int_0^t D^-(s) \, ds$. By Grönwall's inequality (@thm:dep-gronwall) $D^- = 0$. So $D \ge 0$, and @eq:pfo-age-solution gives $v \ge 0$. The upper bound is the same argument for $c_2 e^{r_0 t}w_0 - u$.
:::

::: solution exr:pfo-spread
1. By induction on $k$ and $\binom{k}{m} + \binom{k}{m-1} = \binom{k+1}{m}$, we have $U_j^k = \sum_m w_m U_{j-m}^0$. Here $U_{j-m}^0 = 1$ exactly for $m \ge j$. The second identity is the binomial theorem for $\big( \lambda e^s + 1 - \lambda \big)^k$, times $e^{-k\lambda s}$. Let $q = \lambda(1 - \lambda)$. The bracket has the expansion
$$ p(s) = 1 + \tfrac{q}{2}s^2 + \tfrac{q(1 - 2\lambda)}{6}s^3 + \tfrac{q(1 - 3q)}{24}s^4 + \dots , $$
since $\lambda(1 - \lambda)^4 + (1 - \lambda)\lambda^4 = q(1 - 3q)$. On the left, the coefficients of $\frac{s^2}{2}$ and $\frac{s^4}{24}$ are the two sums. In $p(s)^k$ they are $kq = \sigma^2$ and
$$ kq(1 - 3q) + 24 \tbinom k2 \tfrac{q^2}{4} = 3k^2q^2 + kq(1 - 6q) \le 3\sigma^4 + \sigma^2 . $$
2. For $j > N$ the difference is $\sum_{m \ge j} w_m$, and for $j \le N$ it is $1 - \sum_{m \ge j} w_m = \sum_{m < j} w_m$. In the sum over $j > N$ each $w_m$ with $m > N$ occurs $m - N$ times. In the sum over $j \le N$ each $w_m$ with $m < N$ occurs $N - m$ times.
3. Let $E_p = \sum_m |m - N|^p w_m$. By the Cauchy-Schwarz inequality with $\sum w_m = 1$ we have $E_1 \le E_2^{1/2} = \sigma$. The error is at most $h\sigma = \sqrt{h^2 k\lambda(1 - \lambda)} = \sqrt{(1 - \lambda)bt_k h}$, because $k\lambda h = bt_k$. For the lower bound, Hölder's inequality with the exponents $\frac32$ and $3$ gives
$$ E_2 = \sum_m |m - N|^{2/3} |m - N|^{4/3} w_m \le E_1^{2/3} E_4^{1/3} . $$
So $E_1 \ge E_2^{3/2} E_4^{-1/2} \ge \sigma^3 (3\sigma^4 + \sigma^2)^{-1/2} \ge \frac\sigma2$ for $\sigma \ge 1$. The error is of the exact order $\sqrt h$ at a fixed time.
:::

::: solution exr:pfo-lagrange1779
1. By the chain rule $PW_x + QW_y + RW_z = 0$, since $W_x = G_1\varphi_x + G_2\psi_x$ and so on. Differentiate $W(x, y, u) = 0$: $W_x + W_z u_x = 0$ and $W_y + W_z u_y = 0$. So
$$ W_z (Pu_x + Qu_y) = -PW_x - QW_y = RW_z , $$
and we divide by $W_z \ne 0$.
2. Let $\Phi(x, y) = \varphi(x, y, u(x, y))$. Then $P\Phi_x + Q\Phi_y = P\varphi_x + Q\varphi_y + (Pu_x + Qu_y)\varphi_z = 0$, at the points $z = u(x, y)$. The same holds for $\Psi(x, y) = \psi(x, y, u(x, y))$. So the matrix with the rows $\nabla\Phi$ and $\nabla\Psi$ maps the vector $(P, Q) \ne 0$ to $0$, and its determinant is $0$.
3. For $\varphi = \frac yx$: $x \cdot (-\frac{y}{x^2}) + y \cdot \frac1x = 0$. For $\psi = z - xy$: $-xy - xy + 2xy = 0$. If $\psi$ is a function $f$ of $\varphi$, then
$$ u = xy + f\big( \tfrac yx \big) , \qquad f \in C^1(\mathbb{R}) , $$
and part 1 with $G(p, q) = q - f(p)$, $W_z = 1$, shows that this is a solution. Conversely, let $u$ be a $C^1$ solution for $x > 0$. Along a ray $s \mapsto (xe^s, ye^s)$ the function $u - xy$ is constant, as in part 2. Each ray meets the line $x = 1$ once, at $(1, \frac yx)$. So $u(x, y) - xy = f(\frac yx)$ with $f(p) = u(1, p) - p$, which is of class $C^1$.
:::

::: solution exr:pfo-courant1928
1. Take $h_k = \frac{bt}{k\lambda}$, so $\tau = \frac tk$ and $(0, t)$ is the grid point with $j = 0$ after $k$ steps. The value $U_0^k$ depends only on $g(ih_k)$ with $|i| \le k$, so on $g$ in $[-\frac{bt}{\lambda}, \frac{bt}{\lambda}]$. Since $\lambda > 1$, the point $-bt$ is outside this interval. Choose $g \in C^\infty(\mathbb{R})$ with compact support, with $g(-bt) = 1$ and $g = 0$ on the interval. Then $U_0^k = 0$ for all $k$, but $u(0, t) = g(-bt) = 1$.
2. By @prop:pfo-centered the data $\cos\frac{j\pi}{2}$ have the supremum $1$, and after $k$ steps the supremum is at least $\frac{1}{\sqrt2}(1 + \lambda^2)^{k/2}$, which is unbounded in $k$.
3. Let $\varepsilon > 0$. A mollification $g_\varepsilon$ of $g$ is of class $C^\infty$. It satisfies $\sup|g - g_\varepsilon| \le \varepsilon$ if the mollifier has a small enough support, since $g$ is uniformly continuous. Its second derivative is the convolution of the bounded $g$ with a second derivative of the mollifier. So it is bounded by some $M_\varepsilon$. Let $V_j^k$ be the values of the scheme for $g_\varepsilon$. The scheme is linear, and by the maximum principle $|U_j^k - V_j^k| \le \varepsilon$. The exact solutions also differ by at most $\varepsilon$. With @eq:pfo-upwind-error for $g_\varepsilon$,
$$ \sup_j |U_j^k - u(jh, t_k)| \le 2\varepsilon + \tfrac12 bt_{\max} M_\varepsilon h . $$
This is less than $3\varepsilon$ for all small $h$.
:::

::: solution exr:pfo-order
The function `Errors` in `examples/N9/transport` gives these values. The first two columns are the largest errors for the bump, the last two are the sums for the step.

| $h$ | bump, $\lambda = 0.8$ | bump, $\lambda = 0.5$ | step, $\lambda = 0.8$ | step, $\lambda = 0.5$ |
| --- | --- | --- | --- | --- |
| $1/20$ | 0.03775 | 0.08729 | 0.0784 | 0.1254 |
| $1/40$ | 0.01942 | 0.04656 | 0.0559 | 0.0889 |
| $1/80$ | 0.00985 | 0.02410 | 0.0397 | 0.0630 |
| $1/160$ | 0.00496 | 0.01227 | 0.0282 | 0.0446 |
| $1/320$ | 0.00249 | 0.00619 | 0.0199 | 0.0315 |

For the bump the factor tends to $2$, the order $1$ of @thm:pfo-upwind. For the step it is near $\sqrt2 = 1.414$, the order $\frac12$ of @exr:pfo-spread. The smaller Courant number has the larger error, as the factor $1 - \lambda$ in both bounds predicts.
:::

::: solution exr:pfo-lean
Differentiability of $g$ is enough, since we need only the chain rule at one point.

```lean
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul

example (g : ℝ → ℝ) (b x t : ℝ) (hg : Differentiable ℝ g) :
    deriv (fun s => g (x - b * s)) t + b * deriv (fun y => g (y - b * t)) x = 0 := by
  have h := (hg (x - b * t)).hasDerivAt
  have h1 : HasDerivAt (fun s => g (x - b * s)) (deriv g (x - b * t) * (-(b * 1))) t :=
    h.comp t (((hasDerivAt_id t).const_mul b).const_sub x)
  have h2 : HasDerivAt (fun y => g (y - b * t)) (deriv g (x - b * t) * 1) x :=
    h.comp x ((hasDerivAt_id x).sub_const (b * t))
  rw [h1.deriv, h2.deriv]
  ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
