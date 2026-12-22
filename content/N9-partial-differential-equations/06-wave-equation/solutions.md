---
title: Solutions
---

## Check yourself

::: answer chk:pwv-opening
1. $c = \sqrt{\tau/\rho}$ becomes twice as large, and the period $\frac{2L}{c}$ half as long.
2. The first two. For $(x - ct)^3$ this is @eq:pwv-two-waves, and for $x^2 + c^2t^2$ both sides are $2c^2$. For $\sin x \sin t$ we have $u_{tt} = -u$ and $c^2 u_{xx} = -c^2 u$, so it is a solution for $c = 1$ only.
3. $u(x, t) = v(x, ct) = ct$, with $h = c$.
:::

::: answer chk:pwv-dalembert
1. $\frac12 \big( (x + 2t)^2 + (x - 2t)^2 \big) = x^2 + 4t^2$ and $\frac14 \int_{x - 2t}^{x + 2t} y \, dy = \frac18 \big( (x + 2t)^2 - (x - 2t)^2 \big) = xt$. So $u = x^2 + 4t^2 + xt$. Check: $u_{tt} = 8 = 4u_{xx}$, $u(x, 0) = x^2$ and $u_t(x, 0) = x$.
2. For $h = 0$ only when $10 - t \in [-1, 1]$, that is, for $9 \le t \le 11$. For $h \ne 0$ it can move in the same time only, since for $t \ge 11$ the integral of $h$ is constant. But it can stay at a height that is not $0$.
3. By @eq:pwv-stability at most $0.01 + 5 \cdot 0.02 = 0.11$.
:::

::: answer chk:pwv-reflection
1. $h(0) = 1 \ne 0$. The other two hold, since $g(0) = 0$ and $g''(0) = 0$. If $u(0, t) = 0$ for all $t \ge 0$, then $u_t(0, 0) = 0$, and this must be $h(0)$.
2. $\tilde g(\frac38) = \frac43 \cdot \frac58 = \frac56$ and $\tilde g(\frac18) = \frac12$. So $u = \frac12 \big( \frac56 + \frac12 \big) = \frac23$.
3. $t = \frac Lc$. Then the interval $[x - L, x + L]$ is a full period of the odd function $\tilde h$, and its integral is $0$.
:::

::: answer chk:pwv-spherical-means
1. The mean of $|x + rz|^2 = |x|^2 + 2r \, x \cdot z + r^2$ is $M = |x|^2 + r^2$. Then $\Delta_x M = 2n$, and $M_{rr} + \frac{n-1}{r} M_r = 2 + 2(n - 1) = 2n$.
2. It is the mean of $\nabla w(x) \cdot z$ over all directions $z$, and the values at $z$ and $-z$ cancel.
3. A mean of $u(\cdot, t)$ is bounded as $r \to 0$. So $F(r - t) = rM \to 0$ as $r \to 0$, and $F(-t) = 0$ for each $t \in [0, T]$.
:::

::: answer chk:pwv-kirchhoff
1. $M_h(x, t) = |x|^2 + t^2$, so $u = t|x|^2 + t^3$. Then $u_{tt} = 6t = \Delta u$, $u(x, 0) = 0$ and $u_t(x, 0) = |x|^2$.
2. By Step 1, $\partial_t^2 N_g = \Delta_x N_g$. At $t = 0$ the function $N_g(\cdot, 0)$ is $0$ for all $x$, so its Laplacian is $0$.
3. For $t < 1$ the whole sphere lies in the ball, and $u(0, t) = t$. For $t > 1$ it is outside, and $u(0, t) = 0$. The function is not continuous at $x = 0$, $t = 1$, and it is continuous at all other points.
:::

::: answer chk:pwv-poisson
1. In polar coordinates $\frac{1}{2\pi} \int_0^t \frac{2\pi r}{\sqrt{t^2 - r^2}} \, dr = \big[ -\sqrt{t^2 - r^2} \, \big]_0^t = t$.
2. Only for $5 < t < 9$, by part 1 of @prop:pwv-huygens.
3. No. The membrane is a problem in $\mathbb{R}^2$. If $h$ is not $0$ everywhere, @eq:pwv-tail with $x = 0$ gives $u \ge \frac{I}{2\pi t} > 0$ for all $t > a$, with $c = 1$. The center comes back to $0$ only in the limit.
:::

::: answer chk:pwv-focus
1. $\frac{1}{2r} \int_{r-t}^{r+t} s^3 \, ds = \frac{(r + t)^4 - (r - t)^4}{8r} = \frac{8r^3t + 8rt^3}{8r} = r^2t + t^3$, as in @chk:pwv-kirchhoff.
2. $u(0, t) = \gamma(t) + t\gamma'(t)$, and $\gamma = 0$ on $[4, \infty)$.
3. The bound is $\frac15 (0 + 0 + 1) = 0.2$. The value is $0.05$. (The function $h$ there has a jump, but the bound passes to the limit of the $h_k$, with a ball that is a little larger.)
:::

::: answer chk:pwv-sources
1. $M_1 = 1$, so $\int_0^t (t - s) \, ds = \frac{t^2}{2}$. In the other form, $\frac{1}{4\pi} \int_0^t \frac{4\pi r^2}{r} \, dr = \frac{t^2}{2}$.
2. The value at the time $t - 500 \, \mathrm{s}$, about $8$ minutes earlier.
3. It is the value of the integrand of $u_t$ at the upper end $s = t$, which is $N_t(x, 0, t) = f(x, t)$. For $u_t$ the value at the end is $N(x, 0, t) = 0$.
:::

::: answer chk:pwv-leapfrog
1. Let the point be $j = 0$. By @eq:pwv-leapfrog-start the row $U^1$ is $\frac12$ at $j = \pm 1$ and $0$ elsewhere. Then $U_j^2 = U_{j+1}^1 + U_{j-1}^1 - U_j^0$ is $\frac12$ at $j = \pm 2$ and $\frac12 + \frac12 - 1 = 0$ at $j = 0$. The row $U^3$ is $\frac12$ at $j = \pm 3$. These are two pulses that run apart.
2. $q = (2 + \sqrt 3)^2 = 7 + 4\sqrt 3 = 13.93$.
3. The scheme is linear, so the error is itself a solution of the scheme, with $U^0 = 0$. By part 2 of @prop:pwv-leapfrog its norm after $1000$ steps is at most $1000 \cdot 10^{-16} = 10^{-13}$.
:::

## Exercises

::: solution exr:pwv-sine
$u = \frac12 \big( \sin(x + ct) + \sin(x - ct) \big) = \sin x \cos ct$. The points $x = m\pi$ with $m \in \mathbb{Z}$ never move.
:::

::: solution exr:pwv-cosine
$u = \frac{1}{2c} \int_{x - ct}^{x + ct} \cos y \, dy = \frac{1}{2c} \big( \sin(x + ct) - \sin(x - ct) \big) = \frac1c \cos x \sin ct$.
:::

::: solution exr:pwv-domain
The domain of dependence of $(3, 2)$ is $[1, 5]$. The triangle has the sides $x = t$ and $x = 6 - t$, so for each of its points $[x - t, x + t] \subseteq [0, 6]$, and the data on $[0, 6]$ are enough. The point $(3, 3)$ needs all of them. The data on $[0, 1]$ can change $u(4, t)$ if $[4 - t, 4 + t]$ meets $[0, 1]$, that is, for $t \ge 3$.
:::

::: solution exr:pwv-spherical-waves
1. For a radial function in $\mathbb{R}^3$, $\Delta u = u_{rr} + \frac2r u_r = \frac1r (ru)_{rr}$. With $ru = F(r - t)$ this is $\frac1r F''(r - t) = u_{tt}$.
2. If $u(\cdot, t)$ is bounded near $0$, then $F(r - t) = ru \to 0$ as $r \to 0$. So $F(-t) = 0$ for each $t$, and $F = 0$. A wave that runs outward only needs a source at the center.
3. No. In $\mathbb{R}^2$, $\Delta u = u_{rr} + \frac1r u_r$, and for $u = \frac{F}{r}$
$$ u_{rr} + \frac1r u_r - u_{tt} = \Big( \frac{F''}{r} - \frac{2F'}{r^2} + \frac{2F}{r^3} \Big) + \Big( \frac{F'}{r^2} - \frac{F}{r^3} \Big) - \frac{F''}{r} = \frac{F}{r^3} - \frac{F'}{r^2} . $$
This is $0$ for all $r > 0$ and $t$ only if $F(s) = rF'(s)$ for all $r > 0$ and $s$, so $F = 0$.
:::

::: solution exr:pwv-parallelogram
Let $u(x, t) = U(\xi, \eta)$ with $\xi = x + ct$ and $\eta = x - ct$. Then $u_x = U_\xi + U_\eta$ and $u_t = c(U_\xi - U_\eta)$, so $u_{tt} - c^2 u_{xx} = -4c^2 U_{\xi\eta}$. The equation says $U_{\xi\eta} = 0$.

When $t$ grows by $\alpha$ and $x$ by $c\alpha$, $\xi$ grows by $2c\alpha$ and $\eta$ stays the same. When $t$ grows by $\beta$ and $x$ falls by $c\beta$, $\eta$ falls by $2c\beta$ and $\xi$ stays the same. So the closed parallelogram is a rectangle $R = [\xi_0, \xi_1] \times [\eta_1, \eta_0]$ in the new variables, with $\xi_1 = \xi_0 + 2c\alpha$ and $\eta_1 = \eta_0 - 2c\beta$. By the fundamental theorem, used twice,
$$ \int_R U_{\xi\eta} \, d\xi \, d\eta = U(\xi_1, \eta_0) - U(\xi_0, \eta_0) - U(\xi_1, \eta_1) + U(\xi_0, \eta_1) . $$
In the old variables these are the values at $(x + c\alpha, t + \alpha)$, $(x, t)$, the top corner and $(x - c\beta, t + \beta)$. If $u$ solves the equation, the left side is $0$, and this is the rule.

Conversely, let the rule hold for all these parallelograms. Then the integral of $U_{\xi\eta}$ over each small rectangle is $0$. If $U_{\xi\eta}$ were not $0$ at a point, it would have one sign in a small rectangle around it, because it is continuous, and the integral would not be $0$. So $U_{\xi\eta} = 0$.
:::

::: solution exr:pwv-free-end
1. From $u_x(0, t) = 0$ for all $t \ge 0$ we get $g'(0) = u_x(0, 0) = 0$. Let $g'(0) = 0$, and let $\tilde g$ be the even extension. It is of class $C^2$: $\tilde g'$ is the odd extension of $g'$, continuous since $g'(0) = 0$, and $\tilde g''$ is the even extension of $g''$. Let $u$ be d'Alembert's solution for $\tilde g$ and $h = 0$. It is even in $x$, so $u_x(0, t) = 0$. Hence
$$ u = \tfrac12 \big( g(x + ct) + g(x - ct) \big) \ (x \ge ct) , \qquad u = \tfrac12 \big( g(ct + x) + g(ct - x) \big) \ (0 \le x \le ct) . $$
It is unique. If $u$ is a solution, its even extension in $x$ is of class $C^2$ on $\mathbb{R} \times [0, \infty)$, since $u_x$ and $u_{xt}$ are $0$ at $x = 0$. It solves the equation with the data $\tilde g$ and $0$, and @thm:pwv-dalembert applies.
2. The pulse and its mirror image have the same sign and add at $x = 0$. The end rises to the height $2$.
:::

::: solution exr:pwv-right-wave
If $u = G(x - ct)$, then $g = G$ and $h = -cG' = -cg'$. Conversely, let $h = -cg'$. Then @eq:pwv-dalembert gives $\frac12 \big( g(x + ct) + g(x - ct) \big) - \frac12 \big( g(x + ct) - g(x - ct) \big) = g(x - ct)$. So the condition is $h = -cg'$.
:::

::: solution exr:pwv-period
Let $\tilde g$ and $\tilde h$ be the odd extensions with the period $2\pi$, and extend $u$ in the same way. By @prop:pwv-reflection $u$ is given by @eq:pwv-dalembert. From $\tilde g(y + 2\pi) = \tilde g(y)$ and $\tilde g(-y) = -\tilde g(y)$ we get
$$ \tilde g(x + t + \pi) = \tilde g(x + t - \pi) = -\tilde g(\pi - x - t) , \qquad \tilde g(x - t - \pi) = -\tilde g(\pi - x + t) . $$
In the integral of $\tilde h$ over $[x - t - \pi, x + t + \pi]$ put $y = \pi - y'$. The new interval is $[-x - t, 2\pi - x + t]$ and $\tilde h(\pi - y') = -\tilde h(y' - \pi) = -\tilde h(y' + \pi)$. With $y'' = y' + \pi$ this is $-\int_{\pi - x - t}^{3\pi - x + t} \tilde h$. A full period can be dropped, since its integral is $0$, and $-\int_{\pi - x - t}^{\pi - x + t} \tilde h$ remains. So $u(x, t + \pi) = -u(\pi - x, t)$. Twice this rule gives $u(x, t + 2\pi) = u(x, t)$. The solution $\sin 2x \cos 2t$ has the period $\pi$.
:::

::: solution exr:pwv-duration
1. By @prop:pwv-huygens with $ct$ in the place of $t$, $u = 0$ for $ct \le d - a$ and for $ct \ge d + a$. The sound lies between $\frac{d - a}{c}$ and $\frac{d + a}{c}$, and lasts at most $\frac{2a}{c}$. This does not depend on $d$.
2. From $\frac{99}{340} = 0.291 \, \mathrm{s}$ to $\frac{101}{340} = 0.297 \, \mathrm{s}$. It lasts $\frac{2}{340} \, \mathrm{s}$, which is $5.9$ milliseconds.
:::

::: solution exr:pwv-epd
1. Under the integral, $M_r = \frac{1}{n\omega_n} \int_{S^{n-1}} \nabla w(x + rz) \cdot z \, d\sigma(z)$. The field $z \mapsto \nabla w(x + rz)$ is of class $C^1$ on the closed unit ball $\bar B$ and has the divergence $r \, \Delta w(x + rz)$. On the sphere $z$ is the outward unit normal. So
$$ M_r = \frac{r}{n\omega_n} \int_{\bar B} \Delta w(x + rz) \, dz = \frac{r^{1-n}}{n\omega_n} \int_{B(x, r)} \Delta w \, dy , $$
and $r^{n-1} M_r = \int_0^r s^{n-1} M_{\Delta w}(x, s) \, ds$ in polar coordinates. The derivative in $r$ gives $M_{rr} + \frac{n-1}{r} M_r = M_{\Delta w} = \Delta_x M$. For $w = u(\cdot, t)$ this is $M_{\Delta u}$, and $u_{tt} = \Delta u$ gives $M_{\Delta u} = M_{u_{tt}} = M_{tt}$.
2. By part 1 the right side of the first equation in @eq:pwv-epd is $M_{\Delta u}$ for each function $u$ of class $C^2$ in $x$. The left side is $M_{u_{tt}}$. So the mean of $u_{tt} - \Delta u$ over each sphere $\partial B(x, r)$ is $0$. As $r \to 0$, this mean tends to $u_{tt}(x, t) - \Delta u(x, t)$, because the function is continuous.
:::

::: solution exr:pwv-decay
1. Let $d = |x|$. If $d = 0$, then $S$ is empty for $t \ge a$, and for $t < a$ it is the whole sphere with the area $4\pi t^2 \le 4\pi a^2$. Let $d > 0$, and let $\theta$ be the angle at $x$ between $y - x$ and $-x$. For $y \in \partial B(x, t)$ the condition $|y| < a$ says $\cos\theta > \kappa$ with $\kappa = \frac{d^2 + t^2 - a^2}{2dt}$. So $S$ is empty, or the whole sphere, or a cap $\theta < \theta_0$ with $0 < \theta_0 < \pi$. If it is the whole sphere, the ball $\bar B(x, t)$ lies in $\bar B(0, a)$, so $t \le a$. The area of the cap is $2\pi t^2 (1 - \cos\theta_0)$.

   Let $\theta_0 \le \frac\pi2$. The edge of the cap is a circle of radius $t \sin\theta_0$ on the sphere $\partial B(0, a)$, so $t \sin\theta_0 \le a$. As $0 \le \cos\theta_0 \le 1$, $1 - \cos\theta_0 \le 1 - \cos^2\theta_0 = \sin^2\theta_0$. The area is at most $2\pi t^2 \sin^2\theta_0 \le 2\pi a^2$. Let $\theta_0 > \frac\pi2$. Then the cap contains a great circle of radius $t$, which lies in $B(0, a)$, so $t \le a$. The area is at most $4\pi t^2 \le 4\pi a^2$.
2. In @eq:pwv-kirchhoff-surface the integrand is $0$ outside $S$, since $g$, $\nabla g$ and $h$ are $0$ for $|y| \ge a$. It is at most $A + tA_1 + tB$. For $t \ge a$
$$ |u| \le \frac{4\pi a^2}{4\pi t^2} (A + tA_1 + tB) = \frac at \Big( \frac at A + aA_1 + aB \Big) \le \frac at (A + aA_1 + aB) . $$
For $t < a$ the mean is at most $A + tA_1 + tB \le A + aA_1 + aB$, and $\frac at > 1$.
3. For $r = |x| = t \ge \frac a2$, @eq:pwv-radial with $\gamma = 0$ is $u = \frac{1}{2t} \int_0^{2t} s \, \eta(s) \, ds$, and $2t \ge a$. The integral is positive, since $\eta \ge 0$ is continuous and not $0$ everywhere on $[0, a]$.
:::

::: solution exr:pwv-telegraph
1. With $u = e^{-t} v$ we have $u_t = e^{-t}(v_t - v)$ and $u_{tt} = e^{-t}(v_{tt} - 2v_t + v)$. So $u_{tt} + 2u_t + u = e^{-t} v_{tt}$, and the equation becomes $v_{tt} = v_{xx}$. The data are $v(x, 0) = g(x)$ and $v_t(x, 0) = h(x) + g(x)$. Hence
$$ u(x, t) = e^{-t} \Big( \frac{g(x + t) + g(x - t)}{2} + \frac12 \int_{x - t}^{x + t} \big( g(y) + h(y) \big) \, dy \Big) . $$
2. We have $v = F(x + t) + G(x - t)$ with $F = \frac12 (g + H)$, $G = \frac12 (g - H)$ and $H(x) = \int_{-\infty}^x (g + h) \, dy$, up to a constant that moves from $F$ to $G$. For large $x$ the value of $H$ is $I = \int_{\mathbb{R}} (g + h) \, dy$. So $F$ and $G$ can both be $0$ outside a bounded interval if and only if $I = 0$. For $I \ne 0$ the level $\frac12 e^{-t} I$ remains between the pulses. Both are $\frac12 g$ if and only if $H = 0$, that is $h = -g$: $u = \frac12 e^{-t} \big( g(x + t) + g(x - t) \big)$. The damping makes a message weaker by the factor $e^{-t}$ but does not change its form, since the factor is the same for all parts. An amplifier can restore it. Oliver Heaviside found that a balanced cable does not distort a message.
:::

::: solution exr:pwv-five
1. $\frac1r \partial_r (r^3 M) = \frac1r (3r^2 M + r^3 M_r) = 3rM + r^2 M_r$. For $n = 5$ @eq:pwv-epd says $M_{tt} = M_{rr} + \frac4r M_r$. We have $v_r = 3M + 5rM_r + r^2 M_{rr}$. By the equation $r^2 M_{rr} = r^2 M_{tt} - 4rM_r$, so $v_r = 3M + rM_r + r^2 M_{tt}$ and
$$ v_{rr} = 4M_r + rM_{rr} + 2rM_{tt} + r^2 M_{ttr} = 3rM_{tt} + r^2 M_{ttr} = v_{tt} , $$
because $rM_{rr} + 4M_r = rM_{tt}$. The third derivatives exist since $u \in C^3$.
2. The function $v$ is of class $C^2$ on $\mathbb{R} \times [0, \infty)$ and odd in $r$. Its data are $v(r, 0) = \frac1r \partial_r (r^3 M_g) =: \varphi(r)$ and $v_t(r, 0) = \frac1r \partial_r (r^3 M_h) =: \psi(r)$. By d'Alembert's formula $v_r(0, t) = \frac12 \big( \varphi'(t) + \varphi'(-t) \big) + \frac12 \big( \psi(t) - \psi(-t) \big) = \varphi'(t) + \psi(t)$, since $\varphi'$ is even and $\psi$ odd. And $v_r(0, t) = 3M(0, t) = 3u(x, t)$. This is @eq:pwv-five.
3. The derivatives of $g$ up to the order $2$ and of $h$ up to the order $1$ occur. Only the means over $\partial B(x, t)$ and their derivatives in $t$ appear. If $g$ and $h$ are $0$ in an open set that contains this sphere, then $u(x, t) = 0$, so Huygens' principle holds. For $h = |x|^2$, $M_h = |x|^2 + t^2$ and
$$ u = \frac{1}{3t} \, \partial_t \big( t^3|x|^2 + t^5 \big) = t|x|^2 + \frac53 t^3 . $$
Then $u_{tt} = 10t$ and $\Delta u = 2 \cdot 5 \, t = 10t$. Also $u = 0$ and $u_t = |x|^2$ at $t = 0$.
:::

::: solution exr:pwv-wall
1. Let $x^* = (x_1, x_2, -x_3)$. The odd extensions are $\tilde g(x) = g(x) - g(x^*)$ and $\tilde h(x) = h(x) - h(x^*)$, because $B(p, a)$ lies in $x_3 > 0$. They are of class $C^3$ and $C^2$. Let $w$ be the solution on $\mathbb{R}^3$ for $g$ and $h$ from @thm:pwv-kirchhoff. Then $u(x, t) = w(x, t) - w(x^*, t)$ has the data $\tilde g$ and $\tilde h$, solves the equation and is $0$ for $x = x^*$. For $x_3 \ge 0$ the data are $g$ and $h$.

   Uniqueness: let $u$ be the difference of two solutions, of class $C^2$ up to the wall. On the wall $u$ and its derivatives along the wall and in $t$ are $0$. So $\partial_3^2 u = u_{tt} - u_{x_1x_1} - u_{x_2x_2} = 0$ there. As in the proof of @prop:pwv-reflection, the odd extension in $x_3$ is of class $C^2$ on $\mathbb{R}^3 \times [0, \infty)$. It solves the equation with the data $0$, so it is $0$ by @thm:pwv-kirchhoff.
2. $u(x, t) = w(x, t) + w(x^*, t)$. It is even in $x_3$, so $\partial u / \partial x_3 = 0$ on the wall. The data for $x_3 \ge 0$ are again $g$ and $h$.
3. The echo is $\pm w(x^*, t)$, the wave from the mirror image, which is $0$ outside $B(p^*, a)$. By @prop:pwv-huygens the sound lies in $|x - p| - a < t < |x - p| + a$, and the echo in $|x - p^*| - a < t < |x - p^*| + a$. So the echo begins at the time $|x - p^*| - a$ or later. There is silence between them for sure if $|x - p^*| - |x - p| > 2a$. This is a region on the side of $p$ of one sheet of a hyperboloid with the foci $p$ and $p^*$. It is not empty, since at $x = p$ the difference is $2b > 2a$.
:::

::: solution exr:pwv-functions
1. Let $u(x, t) = U(\xi, \eta)$ as in @exr:pwv-parallelogram. The rule says $U(\xi_1, \eta_1) + U(\xi_0, \eta_0) = U(\xi_1, \eta_0) + U(\xi_0, \eta_1)$ for all $\xi_0 < \xi_1$ and $\eta_1 < \eta_0$. The equation does not change if we exchange $\xi_0$ and $\xi_1$, or $\eta_0$ and $\eta_1$, and it is trivial if two of them are equal. So it holds for all four numbers. Take $\xi_0 = \eta_0 = 0$: $U(\xi, \eta) = U(\xi, 0) + U(0, \eta) - U(0, 0)$. Put $F(\xi) = U(\xi, 0)$ and $G(\eta) = U(0, \eta) - U(0, 0)$. Both are continuous.
2. Let $F_k(\xi) = k^2 \int_0^{1/k} \int_0^{1/k} F(\xi + y + z) \, dy \, dz$, and let $G_k$ be formed in the same way. As in the proof of @prop:pwv-generalized, they are of class $C^2$ and converge to $F$ and $G$ uniformly on bounded intervals. So $u_k = F_k(x + ct) + G_k(x - ct)$ are solutions of class $C^2$, and $u_k \to u$ uniformly on bounded sets.
3. The limit is continuous, since the convergence is uniform on bounded sets. Each $u_k$ satisfies the rule by @prop:pwv-parallelogram. The rule contains four values only, so it passes to the limit.
4. The rule, or the limit of smooth solutions, gives the sum $F(x + ct) + G(x - ct)$ a clear sense for all continuous $F$ and $G$. In this sense Euler was right: a plucked string is allowed, and the formula describes it. D'Alembert was right that at a corner the function has no second derivatives, so the equation itself does not hold there. The quarrel was about the meaning of "solution", and the answer needs a definition that neither of them had.
:::

::: solution exr:pwv-light-rays
1. For $y \ne x$ we have $|\nabla\varrho| = 1$, $\Delta\varrho = \frac2\varrho$, $\nabla \frac1\varrho = -\frac{1}{\varrho^2} \nabla\varrho$ and $\Delta \frac1\varrho = 0$. By the chain rule $\nabla [\varphi] = [\nabla\varphi] - [\varphi_t] \nabla\varrho$, and in the same way $\operatorname{div} [\nabla u] = [\Delta u] - [\nabla u_t] \cdot \nabla\varrho$. The divergences of the three terms are
$$ \begin{aligned} \operatorname{div} \Big( \frac1\varrho [\nabla u] \Big) &= -\frac{1}{\varrho^2} \nabla\varrho \cdot [\nabla u] + \frac1\varrho [\Delta u] - \frac1\varrho [\nabla u_t] \cdot \nabla\varrho , \\ -\operatorname{div} \Big( [u] \nabla \frac1\varrho \Big) &= \frac{1}{\varrho^2} \nabla\varrho \cdot [\nabla u] - \frac{1}{\varrho^2} [u_t] , \\ \operatorname{div} \Big( \frac1\varrho [u_t] \nabla\varrho \Big) &= -\frac{1}{\varrho^2} [u_t] + \frac1\varrho [\nabla u_t] \cdot \nabla\varrho - \frac1\varrho [u_{tt}] + \frac{2}{\varrho^2} [u_t] . \end{aligned} $$
The sum is $\frac1\varrho [\Delta u - u_{tt}] = 0$. All terms are continuous for $y \ne x$, since $u \in C^2$.
2. Let $\varepsilon > 0$ with $\bar B(x, \varepsilon) \subseteq U$. By the divergence theorem in $U \setminus \bar B(x, \varepsilon)$, the flux of the field $V$ through $\partial U$ equals its flux through $\partial B(x, \varepsilon)$ with the normal $\nabla\varrho$, which points away from $x$. On this sphere
$$ V \cdot \nabla\varrho = \frac1\varepsilon [\nabla u] \cdot \nabla\varrho + \frac{1}{\varepsilon^2} [u] + \frac1\varepsilon [u_t] . $$
The first and the last term are at most $\frac C\varepsilon$, and the area is $4\pi\varepsilon^2$, so their part tends to $0$. The middle term gives $4\pi$ times the mean of $u(y, t - \varepsilon)$ over the sphere, which tends to $4\pi u(x, t)$. The flux through $\partial U$ does not depend on $\varepsilon$, so it is $4\pi u(x, t)$.
3. For $U = B(x, t)$ we have $\varrho = t$ on $\partial U$, so $[u] = u(y, 0) = g(y)$, $[u_t] = h(y)$, $[\partial_\nu u] = \nabla g \cdot \frac{y - x}{t}$, $\partial_\nu \varrho = 1$ and $\partial_\nu \frac1\varrho = -\frac{1}{t^2}$. The integral becomes $\frac{1}{4\pi t^2} \int \big( \nabla g \cdot (y - x) + g + th \big) \, dS$. This is Kirchhoff's formula @eq:pwv-kirchhoff-surface.
:::

::: solution exr:pwv-order
1. The errors at $t = \frac34$ for $\lambda = \frac12$ are $1.73 \cdot 10^{-2}$, $4.47 \cdot 10^{-3}$, $1.12 \cdot 10^{-3}$ and $2.81 \cdot 10^{-4}$. The quotients of neighbors are $3.88$, $3.98$ and $3.99$, so the order is $2$. For $\lambda = 1$ all errors are below $10^{-14}$: these are rounding errors, as part 1 of @prop:pwv-leapfrog says. The time $t = 1$ would give a wrong picture. There $\sin k\pi t = 0$ for both waves, and an error in the speed changes the value only in the second order.
2. The quotients are $1.8678$, $1.8726$ and $1.8742$. They grow to $q = 1.8773$ from below. The start contains the waves with $\theta$ near $\pi$, whose factors are a little smaller than $q$, and these die out slowly in comparison.
:::

::: solution exr:pwv-lean
The rules for $F(x - t)$ and $G(x + t)$ as functions of $t$ or of $x$ are `HasDerivAt.comp_const_sub`, `comp_const_add`, `comp_sub_const` and `comp_add_const`. We use them once for the first derivatives, as functions, and once more for the second ones. The sign $-1$ occurs twice in $t$, and `neg_neg` removes it.

```lean
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.Deriv.Add

theorem two_waves {F G : ℝ → ℝ} (hF : Differentiable ℝ F) (hG : Differentiable ℝ G)
    (hF' : Differentiable ℝ (deriv F)) (hG' : Differentiable ℝ (deriv G)) (x t : ℝ) :
    deriv (fun s => deriv (fun r => F (x - r) + G (x + r)) s) t =
      deriv (fun y => deriv (fun z => F (z - t) + G (z + t)) y) x := by
  have ht : (fun s => deriv (fun r => F (x - r) + G (x + r)) s) =
      fun s => -deriv F (x - s) + deriv G (x + s) := funext fun s =>
    (((hF (x - s)).hasDerivAt.comp_const_sub x s).add
      ((hG (x + s)).hasDerivAt.comp_const_add x s)).deriv
  have hx : (fun y => deriv (fun z => F (z - t) + G (z + t)) y) =
      fun y => deriv F (y - t) + deriv G (y + t) := funext fun y =>
    (((hF (y - t)).hasDerivAt.comp_sub_const y t).add
      ((hG (y + t)).hasDerivAt.comp_add_const y t)).deriv
  have h₁ := ((hF' (x - t)).hasDerivAt.comp_const_sub x t).neg.add
    ((hG' (x + t)).hasDerivAt.comp_const_add x t)
  have h₂ := ((hF' (x - t)).hasDerivAt.comp_sub_const x t).add
    ((hG' (x + t)).hasDerivAt.comp_add_const x t)
  rw [ht, hx]
  exact (h₁.deriv.trans (by rw [neg_neg])).trans h₂.deriv.symm
```
:::
