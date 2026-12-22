---
title: Solutions
---

## Check yourself

::: answer chk:pcs-opening
1. The value of a full queue is $u = 1$, and its speed is $1 - 2u = -1$. The signal runs backward as fast as a car drives on an empty road.
2. $g' = \frac14 \cos x$ has the largest value $\frac14$. So $T = \frac{1}{2 \cdot 1/4} = 2$.
3. Let $w(x, t) = v(x - ct, t) + c$. Then $w_t = v_t - cv_x$ and $ww_x = (v + c)v_x$. The sum is $v_t + vv_x = 0$.
:::

::: answer chk:pcs-integral
1. For $\frac12 u^2$ the speed is $\frac{2 - 1}{2} = \frac12$. For $u^3$ it is $\frac{8 + 1}{2 + 1} = 3$.
2. Only $s = b$, for all $u_-$ and $u_+$. The jump moves with the characteristics, as in @ex:pfo-jump.
3. Yes. The speed $\frac12 = \frac{0 + 1}{2}$ is right, and the data are taken. The next section shows that it is not the solution we want.
:::

::: answer chk:pcs-nonunique
1. $f'(u) = e^u$, so $\varphi(\xi) = \log \xi$. The fan is $u = 0$ for $x \le t$, $u = \log \frac xt$ for $t \le x \le et$, and $u = 1$ for $x \ge et$.
2. All jumps, since $f'(u_-) = s = f'(u_+) = b$. The characteristics are parallel to the jump.
3. The fan is continuous and solves the equation. Its edge has the speed $c < \frac{1 + c}{2}$, so the jump lies on the right of it. The speed of the jump is the mean of $c$ and $1$. The data are taken, since $u = g$ for $x \le 0$ and for $x \ge t$.
:::

::: answer chk:pcs-entropy
1. $Q(u, 0) = \operatorname{sgn}(u) \cdot \frac12 u^2 = \frac12 u|u|$.
2. All of them. By @prop:pfo-integrated they are $u = g(x - bt)$ almost everywhere. They take the data as in @eq:pcs-data by @prop:lsp-translation, applied to $g$ on a bounded interval. Then $|u - k|$ is the solution with the data $|g - k|$, and $Q(u, k) = b|u - k|$. So @eq:pcs-entropy holds with equality.
3. The chord from $(0, 0)$ to $(1, 0)$ is the axis, and $k(1 - k) \ge 0$. The speed is $0$. It is the front of a queue at a red light.
:::

::: answer chk:pcs-contraction
1. Here $M = 1$. By @eq:pcs-contraction they are equal almost everywhere in the triangle $|x| < 1 - t$, $0 < t < 1$.
2. The shocks are at $\frac t2$ and $d + \frac t2$. So the integral is $d$ at all times, and the constant $1$ in the theorem is sharp.
3. In Step 1. There $k = v(y, s)$ takes all values of $v$.
:::

::: answer chk:pcs-lax-oleinik
1. $A = \frac{(x - y)^2}{2t} + \frac{y^2}{2}$ has the minimum point $y = \frac{x}{1 + t}$. So $u = \frac{x - y}{t} = \frac{x}{1 + t}$, and $u_x = \frac{1}{1 + t} < \frac1t$. This $g$ is not bounded, but the calculation is the same.
2. $G(y) = \min(y, 0)$. For $y \ge 0$ the best value is $0$ at $y = x$ if $x \ge 0$. For $y \le 0$ it is $x - \frac t2$ at $y = x - t$ if $x \le t$. So $U = \min(0, x - \frac t2)$, and there are two minimum points on the line $x = \frac t2$.
3. The convexity of $f$ gives $r_\varepsilon \ge 0$. The bound @eq:pcs-one-sided is used for $(u_\varepsilon)_x \le \frac{1}{\theta t_0}$ in the term $-r_\varepsilon \eta''(u_\varepsilon)(u_\varepsilon)_x\psi$. Where $u$ falls, this term is positive and does no harm.
:::

::: answer chk:pcs-riemann
1. $f(u) = u^4$ is strictly convex in our sense, since $f' = 4u^3$ is strictly increasing. From $1$ to $0$ there is a shock with the speed $1$. From $0$ to $1$ there is the fan $u = (\frac{x}{4t})^{1/3}$ for $0 \le x \le 4t$.
2. $\sqrt{2/t} = \frac12$ gives $t = 8$.
3. The shock is at $\sqrt{16} = 4$. For $0 < x < 4$ the value $\frac xt$ comes from $y = 0$, and for $x > 4$ and $x < 0$ from $y = x$. All values of $g$ on $(0, 4)$ are lost, among them the whole interval on which $g = 1$. Only the area $1$ is left.
:::

::: answer chk:pcs-burgers
1. The speed is $0$. We need $\varepsilon w' = \frac12 (w^2 - 4)$, so $w(\xi) = -2\tanh \frac{\xi}{\varepsilon}$. In fact $\varepsilon w' = -2(1 - \tanh^2 \frac\xi\varepsilon) = \frac12 (w^2 - 4)$.
2. Let $E = e^{(t/4 - x/2)/\varepsilon}$. Then $\phi_x = -\frac{E}{2\varepsilon}$ and $u^\varepsilon = \frac{E}{1 + E} = \frac{1}{1 + e^{(x - t/2)/(2\varepsilon)}}$, the traveling wave @eq:pcs-traveling.
3. There is no $\kappa > 0$ in @eq:pcs-laplace-lower for small $r$, because $A - A_0 = 0$ at the second minimum point. Both points keep a part of the weight.
:::

::: answer chk:pcs-godunov
1. $F(1, 1) = \frac12$, $F(1, 0) = \max(\frac12, 0) = \frac12$ and $F(0, 0) = 0$. The cell on the right of the jump gets $0 - \frac12 (0 - \frac12) = \frac14$, and all other values stay. The amount has grown by $\frac14 h = \frac12 \tau$, the right amount.
2. $F(-1, 1) = f(0) = 0$, since the fan has the value $0$ at $x = 0$. $F(1, -1) = \frac12$, since the shock stands still and both sides have the flux $\frac12$.
3. Part 1. If the data lie between $0$ and $1$, all values do. Part 2 also excludes swings between these bounds.
:::

## Solutions

::: solution exr:pcs-first-shock
The data go down, so there is a shock with the speed $\frac{3 + 1}{2} = 2$: $u = 3$ for $x < 2t$ and $u = 1$ for $x > 2t$. The point $(1.9, 1)$ lies on the left of $x = 2$, so $u = 3$.
:::

::: solution exr:pcs-first-fan
The data go up, so there is a fan: $u = 0$ for $x \le 0$, $u = \frac xt$ for $0 \le x \le 2t$, and $u = 2$ for $x \ge 2t$. At $x = 1$ the value is $2$ for $t \le \frac12$ and $\frac1t$ for $t \ge \frac12$.
:::

::: solution exr:pcs-queue
The density of the arriving cars is $\alpha = \frac{30}{150} = 0.2$, in units of the full queue. The end of the queue has the speed $-0.2$, in units of the speed on an empty road. This is $12$ km/h backward. After one minute the queue has the length $\frac{12}{60} = 0.2$ km and contains $150 \cdot 0.2 = 30$ cars.

Check: the cars arrive with the speed $(1 - 0.2) \cdot 60 = 48$ km/h, so $30 \cdot 48 = 1440$ cars per hour, or $24$ per minute, pass a point. On the $0.2$ km there were $6$ cars at the beginning. The sum is $30$.
:::

::: solution exr:pcs-two-fluxes
For the convex flux $\frac12 u^2$ the jump up is not allowed, and the solution is the fan $u = \frac xt$ for $0 \le x \le t$. For the concave flux a jump up is a shock. Its speed is $\frac{f(1) - f(0)}{1} = 0$, so $u = g$ for all times. The cars for $x > 0$ stand in a queue and cannot move, and behind them the road is empty.
:::

::: solution exr:pcs-standing
Let $\psi$ be as in the definition. For each $x \ne 0$ the value $u(x, t) = g(x)$ does not depend on $t$, so $\int_0^\infty u\psi_t \, dt = -g(x)\psi(x, 0)$. This cancels the integral with the data. For the other term we integrate over $x$ first:
$$ \iint f(u)\psi_x \, dx \, dt = \int_0^\infty \big( f(u_-)\psi(0, t) - f(u_+)\psi(0, t) \big) \, dt = \big( f(u_-) - f(u_+) \big) \int_0^\infty \psi(0, t) \, dt . $$
This is $0$ for all $\psi$ if and only if $f(u_-) = f(u_+)$.
:::

::: solution exr:pcs-other-law
The conserved quantity is $\frac12 u^2$ and its flux is $\frac13 u^3$. The balance across the jump is $s[\frac12 u^2] = [\frac13 u^3]$, so
$$ s = \frac23 \cdot \frac{u_+^3 - u_-^3}{u_+^2 - u_-^2} = \frac23 \cdot \frac{u_-^2 + u_-u_+ + u_+^2}{u_- + u_+} \qquad (u_+ \ne -u_-) . $$
For $u_+ = -u_- \ne 0$ no speed is possible. From $1$ to $0$ this is $\frac23$, and for Burgers' equation it is $\frac12$.
:::

::: solution exr:pcs-green-light
The flux is strictly concave and the jump goes down, so there is a fan by @thm:pcs-riemann. The value $u$ has the speed $1 - 2u = \frac xt$. So $u = 1$ for $x \le -t$, $u = \frac12 (1 - \frac xt)$ for $-t \le x \le t$, and $u = 0$ for $x \ge t$.

The car at $-d$ stands until $t = d$, when the edge of the fan arrives. Then its speed is $1 - u$, so
$$ x'(t) = \tfrac12 \Big( 1 + \frac{x}{t} \Big) , \qquad x(d) = -d . $$
Let $x = ty$. Then $ty' = \frac12 (1 - y)$, so $1 - y = Ct^{-1/2}$. At $t = d$ we have $y = -1$, so $C = 2\sqrt d$ and $x = t - 2\sqrt{dt}$. The car passes the light when $\sqrt t = 2\sqrt d$, at $t = 4d$.
:::

::: solution exr:pcs-join
The shocks are $x = \frac{u_1 + u_2}{2} t$ and $x = d + \frac{u_2 + u_3}{2} t$. They meet when $\frac{u_1 - u_3}{2} t = d$, so
$$ t_* = \frac{2d}{u_1 - u_3} , \qquad x_* = \frac{(u_1 + u_2) \, d}{u_1 - u_3} . $$
The time does not depend on $u_2$, only the place does. Up to $t_*$ the values are $u_1$, $u_2$, $u_3$ between the shocks. After it there is one shock from $u_1$ to $u_3$, $x = x_* + \frac{u_1 + u_3}{2}(t - t_*)$. All jumps go down, so this is the entropy solution. For $u = 2, 1, 0$ and $d = 1$ this is @ex:pcs-merge.
:::

::: solution exr:pcs-four-pieces
There are three jumps. From $0$ to $-a$ the speed is $-\frac a2$, from $-a$ to $a$ it is $0$, and from $a$ to $0$ it is $\frac a2$. These are the speeds of the three lines. By @thm:pcs-rankine-hugoniot the integral equation holds for test functions on $t > 0$ near each line, and so for all of them with small supports. Every test function is a finite sum of such functions. The data are taken, since $\int |u(x, t)| \, dx = a^2t \to 0$. So $u$ is an integral solution by @lem:pcs-start. The jumps at $x = \pm\frac{at}{2}$ go down. The jump at $x = 0$ goes up from $-a$ to $a$ and is not allowed. The entropy solution is $0$, by @cor:pcs-unique.
:::

::: solution exr:pcs-energy
1. Let $|u| \le B$. For fixed $u$ we have $\int_{-B}^B |u - k| \, dk = \frac12 (u + B)^2 + \frac12 (B - u)^2 = u^2 + B^2$ and
$$ \int_{-B}^B Q(u, k) \, dk = \int_{-B}^u \tfrac12 (u^2 - k^2) \, dk - \int_u^B \tfrac12 (u^2 - k^2) \, dk = \tfrac23 u^3 . $$
We integrate @eq:pcs-entropy over $k$ from $-B$ to $B$ and change the order of the integrals. The result is $\iint \big( (u^2 + B^2)\psi_t + \frac23 u^3\psi_x \big) \ge 0$. The constant $B^2$ contributes $0$. Division by $2$ gives the claim.
2. Let $\eta = \frac12 u^2$ and $q = \frac13 u^3$. As in @ex:pcs-entropy-loss, the loss per time is $q(u_-) - q(u_+) - s\big( \eta(u_-) - \eta(u_+) \big)$ with $s = \frac12 (u_- + u_+)$. This is
$$ (u_- - u_+) \Big( \frac{u_-^2 + u_-u_+ + u_+^2}{3} - \frac{(u_- + u_+)^2}{4} \Big) = \frac{(u_- - u_+)^3}{12} . $$
In @ex:pcs-box for $t > 2$ the energy is $\int_0^{\sqrt{2t}} \frac{x^2}{2t^2} \, dx = \frac{(2t)^{3/2}}{6t^2} = \frac{\sqrt2}{3} t^{-1/2}$. It falls at the rate $\frac{\sqrt2}{6} t^{-3/2}$. The jump is $\sqrt{2/t}$, and $\frac{1}{12} (2/t)^{3/2} = \frac{\sqrt2}{6} t^{-3/2}$.
:::

::: solution exr:pcs-decay-proof
Let $t > 0$, $x \notin N_t$ and $w = u(x, t)$. Let $w > 0$. By @eq:pcs-one-sided every $y < x$ outside $N_t$ satisfies $u(y, t) \ge w - \frac{x - y}{\theta t}$. The right side is positive for $x - \theta tw < y < x$, and its integral over this interval is $\frac12 \theta tw^2$. So
$$ \tfrac12 \theta tw^2 \le \int_{-\infty}^\infty |u(y, t)| \, dy . $$
If $w < 0$, we use $u(y, t) \le w + \frac{y - x}{\theta t}$ for $x < y < x + \theta t|w|$ and get the same. For almost every $t$, @eq:pcs-l1 with $v = 0$ and $h = 0$ bounds the integral by $\int |g| \, dy$. This proves @eq:pcs-decay for almost every $t$.

For any other $t$ we take such times $t_j \to t$. Let $x \notin N_t$. We need points $x_j \to x$ with $x_j \notin N_{t_j}$ and $u(x_j, t_j) \to u(x, t)$. Any $x_j \notin N_{t_j}$ with $x_j \to x$ will do. The minimum points $y(x_j, t_j)$ are bounded (@thm:phj-hopf-lax), and by the continuity of $A$ each limit of them is a minimum point for $(x, t)$. There is only one, so $y(x_j, t_j) \to y(x, t)$, and @eq:pcs-lax-oleinik gives the claim.
:::

::: solution exr:pcs-cole-hopf-proof
Step 1, the heat equation. Let $\phi_0 = e^{-G/(2\varepsilon)}$. Since $|G(x)| \le B|x|$, for each $a > 0$ there is a number $A_1$ with $|\phi_0(x)| \le e^{B|x|/(2\varepsilon)} \le A_1e^{ax^2}$. So @thm:pht-cauchy gives a solution $v$ of $v_t = v_{xx}$ with the data $\phi_0$ on $0 < t < T_a$, and $T_a \to \infty$ as $a \to 0$. Let $\phi(x, t) = v(x, \varepsilon t)$. Then $\phi_t = \varepsilon\phi_{xx}$, and
$$ \phi(x, t) = \frac{1}{\sqrt{4\pi\varepsilon t}} \int_{-\infty}^\infty e^{-(x - y)^2/(4\varepsilon t)} e^{-G(y)/(2\varepsilon)} \, dy = \frac{1}{\sqrt{4\pi\varepsilon t}} \int_{-\infty}^\infty e^{-A(y; x, t)/(2\varepsilon)} \, dy . $$
This is positive with derivatives of all orders. The derivative in $x$ may be taken under the integral. It brings the factor $-\frac{x - y}{2\varepsilon t}$, so $-2\varepsilon \frac{\phi_x}{\phi}$ is @eq:pcs-cole-hopf-solution.

Step 2, the equation. Let $U = -2\varepsilon \log \phi$. The calculation before @eq:pcs-cole-hopf shows $U_t + \frac12 (U_x)^2 = \varepsilon U_{xx}$. We differentiate in $x$. For $u^\varepsilon = U_x$ this is @eq:pcs-viscous-burgers.

Step 3, a mean. The function $e^{-A(y; x, t)/(2\varepsilon)}$ is locally Lipschitz in $y$ and tends to $0$ as $|y| \to \infty$. For almost every $y$ its derivative is $\frac{1}{2\varepsilon} \big( \frac{x - y}{t} - g(y) \big) e^{-A/(2\varepsilon)}$. The integral of the derivative is $0$. So in @eq:pcs-cole-hopf-solution we may replace $\frac{x - y}{t}$ by $g(y)$. Hence $u^\varepsilon(x, t)$ is a mean of $g$, and $|u^\varepsilon| \le B$.

Step 4, the data. Let $g$ be continuous at $x_0$. We put $y = x + \sqrt t \, z$. Then $A(y; x, t) = \frac{z^2}{2} + G(x + \sqrt t \, z)$, and we divide numerator and denominator by $e^{-G(x)/(2\varepsilon)}$. For $t \le 1$ the weight of $z$ lies between $e^{-(z^2/2 + B|z|)/(2\varepsilon)}$ and $e^{-(z^2/2 - B|z|)/(2\varepsilon)}$. So
$$ |u^\varepsilon(x, t) - g(x_0)| \le C \int_{-\infty}^\infty |g(x + \sqrt t \, z) - g(x_0)| \, e^{-(z^2/2 - B|z|)/(2\varepsilon)} \, dz , $$
where $\frac1C$ is the integral of the lower bound. As $(x, t) \to (x_0, 0)$, the integrand tends to $0$ for each $z$. It is bounded by an integrable function, so the integral tends to $0$ by dominated convergence.
:::

::: solution exr:pcs-cubic
A single shock from $1$ to $-1$ has the speed $1$, and the chord is $y = k$. For $-1 < k < 0$ we have $k^3 > k$, so @eq:pcs-chord fails.

For a shock from $1$ to $w$ the speed is $1 + w + w^2$. It is $f'(w) = 3w^2$ if $2w^2 - w - 1 = 0$, so $w = -\frac12$, and the speed is $\frac34$. The condition @eq:pcs-chord holds: $k^3 - \frac34 k - \frac14 = (k - 1)(k + \frac12)^2 \le 0$ for $k \le 1$. From $-\frac12$ down to $-1$ the flux is concave, so there is a fan with $3u^2 = \frac xt$ and $u < 0$. The solution is
$$ u = 1 \ \Big( \frac xt < \frac34 \Big) , \qquad u = -\sqrt{\frac{x}{3t}} \ \Big( \frac34 < \frac xt < 3 \Big) , \qquad u = -1 \ \Big( \frac xt > 3 \Big) . $$
In the fan $u$ is of class $C^1$ and solves $u_t + 3u^2u_x = 0$. At $x = 3t$ it is continuous, which is a jump of height $0$. So @prop:pcs-entropy-jump applies on both lines. The data are taken, since $u = g$ for $x < 0$ and $x > 3t$. The solution is a shock and a fan that touch.
:::

::: solution exr:pcs-l1-scheme
It is enough to treat one step. Let $\mu = \frac\tau h$, and let $U'$ and $V'$ be the values after one step from $U$ and $V$. Let $W_j = \max(U_j, V_j)$, with the values $W'$ after one step. By part 1 of @prop:pcs-godunov, $W_j' \ge U_j'$ and $W_j' \ge V_j'$. So $\max(U_j' - V_j', 0) \le W_j' - V_j'$. We add over $|j| \le J$. The inner fluxes cancel:
$$ \sum_{|j| \le J} (W_j' - V_j') = \sum_{|j| \le J} (W_j - V_j) - \mu \big( F(W_J, W_{J+1}) - F(V_J, V_{J+1}) \big) + \mu \big( F(W_{-J-1}, W_{-J}) - F(V_{-J-1}, V_{-J}) \big) . $$
As $|W_j - V_j| \le |U_j - V_j| \to 0$ for $|j| \to \infty$ and $F$ is Lipschitz on bounded sets, the last two terms tend to $0$ as $J \to \infty$. Since $W_j - V_j = \max(U_j - V_j, 0)$,
$$ \sum_j \max(U_j' - V_j', 0) \le \sum_j \max(U_j - V_j, 0) . $$
We exchange $U$ and $V$ and add the two inequalities.
:::

::: solution exr:pcs-lax1957
We use the function $G(y) = \int_{-\infty}^y g \, dx$. It differs from the one in @eq:pcs-action by a constant, so the minimum points are the same. It is $0$ for $y \le -R$ and equal to $m = \int g \, dx$ for $y \ge R$. Also $\min G = -P$, and $Q = m + P$. The values $y = \mp R$ show that $P, Q \ge 0$.

1. Let $U$ be the Hopf-Lax solution with the data $G$. For fixed $t$, $U(x, t) = 0$ far to the left and $U(x, t) = m$ far to the right, because there $u = 0$ and the only minimum point is $y = x$. This follows from the cone in @eq:pcs-contraction too. So $\int_{-\infty}^y u(x, t) \, dx = U(y, t)$. We have $\min_y U(y, t) = \min_y \min_z \big( \frac{(y - z)^2}{2t} + G(z) \big) = \min G = -P$. The integral $m$ of $u(\cdot, t)$ does not change, so $Q$ does not change either.

2. Let $x > R$ and $x \notin N_t$. For $y \ge R$ the smallest value of $A$ is $m$, at $y = x$. For $y < -R$ the value is larger than at $y = -R$. For $|y| \le R$ the smallest value lies between $\frac{(x - R)^2}{2t} - P$ and $\frac{(x + R)^2}{2t} - P$. We compare with $m = Q - P$. If $x > \sqrt{2Qt} + R$, then $y(x, t) = x$ and $u = 0 = N$. If $x < \sqrt{2Qt} - R$, then $|y(x, t)| \le R$, and $|u - N| = \frac{|y|}{t} \le \frac Rt$. In the interval of length at most $2R$ that remains, $u$ is $0$ or $\frac{x - y}{t}$ with $|y| \le R$, so $|u|$ and $|N|$ are at most $\sqrt{2Q/t} + \frac{2R}{t}$. For $x < -R$ the same holds with $P$. For $|x| \le R$ we have $|y(x, t)| \le R$, since each $y$ outside is worse than the nearer end of $[-R, R]$. So $|u| \le \frac{2R}{t}$ and $|N| \le \frac Rt$. We add the parts:
$$ \int |u - N| \, dx \le \frac Rt \big( \sqrt{2Qt} + \sqrt{2Pt} \big) + 2 \cdot 2R \cdot 2\Big( \sqrt{\frac{2\max(P, Q)}{t}} + \frac{2R}{t} \Big) + 2R \cdot \frac{3R}{t} \le \frac{C}{\sqrt t} . $$
The areas of the two triangles of $N$ are $P$ and $Q$. So for large $t$ only these two numbers can be seen, up to an error that tends to $0$.

3. Let $f$ be uniformly convex, and assume $f(0) = f'(0) = 0$ after a change of variables as in part 3 of @chk:pcs-opening. For large $t$ the values $u$ are small by @prop:pcs-decay, and $f(u)$ is nearly $\frac12 f''(0)u^2$. So one expects $N = \frac{x}{f''(0)t}$ between $-\sqrt{2Pf''(0)t}$ and $\sqrt{2Qf''(0)t}$. Compare this with the text of the paper.
:::

::: solution exr:pcs-oleinik1957
1. In Step 5 of the proof of @thm:pcs-lax-oleinik only three facts about $u$ were used. It is bounded, it satisfies the integral equation for test functions on $t > 0$, and it has the bound @eq:pcs-one-sided for almost all points. With $E$ in place of $\frac1\theta$ the mean values satisfy $(u_\varepsilon)_x \le \frac{E}{t_0}$ on the support of $\psi$, and the rest does not change. So $u$ satisfies @eq:pcs-entropy. It takes the data by assumption, so it is an entropy solution. By @cor:pcs-unique it is the only one, and it is given by @eq:pcs-lax-oleinik.
2. The idea to look for is a proof by duality. For two solutions $u$ and $v$ one writes $f(u) - f(v) = b(x, t)(u - v)$ with $b = \int_0^1 f'(v + s(u - v)) \, ds$. The integral equations give $\iint (u - v)(\psi_t + b\psi_x) = 0$ if the data are equal. If one can solve the linear transport equation $\psi_t + b\psi_x = \chi$ for each test function $\chi$, then $u = v$. The function $b$ is not continuous, so it is smoothed first. The one-sided bound says that $b_x$ is bounded above. So the characteristics of $b$ do not move apart too fast as $t$ grows, and this gives a bound for $\psi_x$.
:::

::: solution exr:pcs-order
The program `examples/N9/conservation/conservation.go` contains the scheme and the exact means. The errors are

| $h$ | error at $t = 1$ | order | error at $t = 4$ | order |
| --- | --- | --- | --- | --- |
| $1/20$ | $0.06024$ | | $0.06240$ | |
| $1/40$ | $0.03494$ | $0.79$ | $0.03638$ | $0.78$ |
| $1/80$ | $0.02000$ | $0.80$ | $0.02083$ | $0.80$ |
| $1/160$ | $0.01130$ | $0.82$ | $0.01175$ | $0.83$ |
| $1/320$ | $0.00631$ | $0.84$ | $0.00655$ | $0.84$ |

The order is the logarithm to the base $2$ of the quotient of two errors. It is less than $1$ and grows slowly. At $t = 1$ the quotient of the error and $h\log\frac1h$ falls from $0.40$ to $0.35$. So the error behaves nearly like $h\log\frac1h$. A solution with a shock and no fan would give an error proportional to $h$, since the scheme keeps it within a few cells. The logarithm comes from the start of the fan at the jump of the data, where its slope $\frac1t$ is large. Continuous data that rise from $0$ to $1$ on an interval give an error proportional to $h$, although the solution has the same two corners.
:::

::: solution exr:pcs-lean
The numerator is $\frac12 (b - a)(b + a)$, and we cancel $b - a \ne 0$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

theorem shock_speed (a b : ℝ) (h : a ≠ b) :
    (b ^ 2 / 2 - a ^ 2 / 2) / (b - a) = (a + b) / 2 := by
  have h' : b - a ≠ 0 := sub_ne_zero.mpr h.symm
  field_simp
  ring
```
:::
