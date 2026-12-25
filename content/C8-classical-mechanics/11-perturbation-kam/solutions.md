---
title: Solutions
---

## Check yourself

::: answer chk:kam-opening
1. $\varphi = \varphi_0 + \nu t$ and $I' = \varepsilon\sin\varphi$. So $I = I_0 + \frac\varepsilon\nu\bigl( \cos\varphi_0 - \cos(\varphi_0 + \nu t) \bigr)$ for $\nu \ne 0$, and the change is at most $2\varepsilon/\lvert\nu\rvert$ for all $t$. The bound $\varepsilon t$ is bad for large $t$.
2. Here $\varphi_2$ is constant and $I_2' = \varepsilon\sin\varphi_2$ is constant too. The action grows in proportion to $t$, and the bound is sharp for $\varphi_2 = \pi/2$. The frequency vector $(1, 0)$ is resonant.
3. Write the series in powers of $u = \varepsilon t$. By Taylor's formula in $u$ the error after the power $k$ is at most $u^{k + 1}/(k + 1)!$. For $u = 1$ and $k = 6$ this is $1/5040$. So seven terms are enough.
:::

::: answer chk:kam-averaging
1. The mean of $\cos^2t$ is $\frac12$. So $Y' = \frac12Y^2$ and $Y = 1/(1 - \tau/2)$. This exists for $\tau < 2$, so each $T < 2$ is allowed, with a bounded interval as $D$.
2. The period makes $G(x, t) = \int_0^tg\,ds$ bounded. For $f(t) = \cos(\ln(1 + t))$ the mean over $[0, t]$ oscillates for ever. Then $x(T/\varepsilon) - x(0) = \varepsilon\int_0^{T/\varepsilon}f\,dt$ has no limit as $\varepsilon \to 0$, and no averaged equation can give it.
3. The maxima of $V$ are at $\cos\psi = 2g\ell/(d\,\Omega)^2 = 2 \cdot 9.81 \cdot 0.2/9 \approx 0.436$. So the rod may lean up to about $64^\circ$.
:::

::: answer chk:kam-adiabatic
1. The orbit in the plane of $q$ and $p$ is a rectangle with the sides $L$ and $2v$. So $I = Lv/\pi$. If $L$ becomes half as large, $v$ doubles, and the energy becomes four times as large.
2. The child moves twice in each swing. The parameter does not change slowly, because its rate of change is comparable to the frequency of the swing.
:::

::: answer chk:kam-small-divisors
1. The indices are $\pm(1, 0)$ and $\pm(1, -1)$, with the divisors $\pm1$ and $\pm(1 - \alpha)$. So $S = -\sin\varphi_1 - \frac1{1 - \alpha}\sin(\varphi_1 - \varphi_2)$. There is no solution for $\alpha = 1$.
2. No. For $z = (1, 1, -1)$ we have $\langle z, \nu\rangle = 0$. So $\nu$ is resonant.
3. With $x_0 = A\cos s$ the right side of the first order is $r_1 = 2\nu_1A\cos s + A\sin s$. The term with $\sin s$ stays for each $\nu_1$, so the algorithm stops. Indeed the solutions decay, and none is periodic.
:::

::: answer chk:kam-theorem
1. The first matrix is $\operatorname{diag}(1, 0)$ with the determinant $0$, so no. The second is $\operatorname{diag}(1, -1)$ with the determinant $-1$, so yes.
2. Those in $D_0$ whose frequency vectors satisfy @eq:kam-diophantine with the fixed $\gamma$ and $\tau$. The other tori survive here only because there is no perturbation.
3. Let $H_0'(I_*) \ne 0$. By the implicit function theorem and the compactness of the circle, the level $H = H_0(I_*)$ near $I_*$ is a closed curve $I = I(\varphi)$ for small $\varepsilon$. On it $\varphi' \ne 0$, so the orbit runs around the whole curve.
:::

::: answer chk:kam-standard-map
1. $(\pi/2, 0) \mapsto (\pi, \pi/2) \mapsto (3\pi/2, \pi/2) \mapsto (3\pi/2, 0)$. For example, the last step has $\sin(3\pi/2) = -1$.
2. The wheel makes one full turn between two kicks. At the kick it is always at the angle $\pi$, where $\sin q = 0$.
3. The trace is $2 - K = 2\cos\frac\pi2 = 0$, so $K = 2$.
:::

::: answer chk:kam-resonances
1. $z = (1, -1)$, for the resonance $I_1 = I_2$. Then $a = 1 + 1 = 2$ and $c = 1$, and the width in $J$ is $4\sqrt{\varepsilon/2}$ up to $O(\varepsilon)$. The actions move along $(1, -1)$, and $I_1 + I_2$ is constant.
2. The resonances are at $p = 0$ and $p = 1$, both with $a = 1$ and $c = 1$. The islands touch if $4\sqrt\varepsilon = 1$, so $\varepsilon = \frac1{16}$.
3. The matrix can be indefinite. For $H_0 = \frac12I_1^2 - \frac12I_2^2$ and $z = (1, 1)$ we have $a = 1 - 1 = 0$.
:::

## Exercises

::: solution exr:kam-mean-sin
Since $\sin^2t = \frac12 - \frac12\cos2t$, the mean is $\frac12$. The averaged equation is $Y' = -\frac12Y$, so $Y(\varepsilon t) = e^{-\varepsilon t/2}$. The exact solution is $x(t) = e^{-\varepsilon(t/2 - \frac14\sin2t)}$. Hence $\lvert x - Y\rvert = e^{-\varepsilon t/2}\lvert e^{\frac\varepsilon4\sin2t} - 1\rvert \le e^{\varepsilon/4} - 1$, and this is less than $\varepsilon/2$ for $\varepsilon \le 1$.
:::

::: solution exr:kam-rotor-area
From $p' = p + K\sin q$ and $q' = q + p + K\sin q$ the derivative in $(q, p)$ is
$$ \begin{pmatrix}1 + K\cos q & 1\\K\cos q & 1\end{pmatrix} , $$
and its determinant is $1$. The map is the shear $(q, p) \mapsto (q, p + K\sin q)$, followed by the shear $(q, p) \mapsto (q + p, p)$. The inverse undoes them in the opposite order: $q = q' - p'$ and $p = p' - K\sin q$.
:::

::: solution exr:kam-fixed-points
On the cylinder a fixed point needs $K\sin q = 0$ and $p' = p \in 2\pi\mathbb{Z}$. So $q \in \{0, \pi\}$ and $p \in 2\pi\mathbb{Z}$. The determinant is $1$, and the eigenvalues solve $\lambda^2 - s\lambda + 1 = 0$, where $s$ is the trace. At $q = 0$ we have $s = 2 + K > 2$. So $\lambda = 1 + \frac K2 \pm \sqrt{K + \frac{K^2}4}$ are real, positive and different from $1$, and the point is a saddle. At $q = \pi$ we have $s = 2 - K$ and $\lambda = 1 - \frac K2 \pm \sqrt{\frac{K^2}4 - K}$. For $0 < K < 4$ the eigenvalues are not real and have the modulus $1$, so the point is elliptic. For $K > 4$ they are real and negative, with the product $1$, so the point is a saddle. For $K = 4$ there is a double eigenvalue $-1$, and the matrix is not diagonalizable.
:::

::: solution exr:kam-accelerator
At $q = \pi/2$ the kick adds $2\pi$ to $p$. So $p$ is a multiple of $2\pi$ after each kick, and $q$ does not change on the circle. After $j$ kicks the orbit is at $(\pi/2, 2\pi j)$, and $p$ is unbounded. An invariant circle around the cylinder has infinitely many copies, shifted by multiples of $2\pi$. Two of them would enclose the start, and the orbit would stay between them. This is a contradiction.
:::

::: solution exr:kam-kapitza
*Claim 1.* By @eq:kam-kapitza-w and @eq:kam-kapitza,
$$ w' = \phi'' + \frac{a\,\Omega}\ell\cos\Omega t\sin\phi + \frac a\ell\sin\Omega t\cos\phi\;\phi' = \frac g\ell\sin\phi + \frac a\ell\sin\Omega t\cos\phi\;\phi' , $$
since $d\,\Omega^2 = a\,\Omega$. With $\phi' = w - \frac a\ell\sin\Omega t\sin\phi$ and $s = \Omega t$ this is @eq:kam-kapitza-system. The mean of $\sin s$ is $0$ and that of $\sin^2s$ is $\frac12$. So the averaged system in the slow time $\tau = s/\Omega = t$ is
$$ \psi' = \bar w , \qquad \bar w' = \frac g\ell\sin\psi - \frac{a^2}{2\ell^2}\sin\psi\cos\psi = -V'(\psi) . $$
The initial values are $\psi(0) = \phi(0)$ and $\bar w(0) = w(0) = \phi'(0)$, since $\sin0 = 0$. The function $\frac12\bar w^2 + V(\psi)$ is constant and $V$ is bounded, so $\lvert\bar w\rvert \le R_0$ for some $R_0$. Take $D = \mathbb{R} \times (-R_0 - 2, R_0 + 2)$ and $\rho = 1$. On $D$ the right sides of @eq:kam-kapitza-system without the factor $1/\Omega$, and their first derivatives, are bounded. Now @thm:kam-averaging with $\varepsilon = 1/\Omega$ gives the claim for $0 \le s \le T\Omega$, so for $0 \le t \le T$.

*Claims 2 and 3.* Let $c = \cos\psi$ and $W(c) = \frac g\ell c + \frac{a^2}{4\ell^2}(1 - c^2)$. Then $V(\psi) = W(\cos\psi)$, and $W'(c) = \frac g\ell - \frac{a^2}{2\ell^2}c$ vanishes only at $c_* = 2g\ell/a^2$. So $W$ is strictly increasing for $c < c_*$ and strictly decreasing for $c > c_*$. If $a^2 > 2g\ell$, then $0 < c_* < 1$. Near $\psi = 0$ we have $c_* < \cos\psi \le 1$, and $V$ has a strict minimum where $\cos\psi$ is greatest, at $\psi = 0$. As $\lvert\psi\rvert$ grows, $V$ increases until $\cos\psi = c_*$ and then decreases. If $a^2 \le 2g\ell$, then $c_* \ge 1$, and $W$ is strictly increasing on $[-1, 1]$. So $V$ has a strict maximum at $\psi = 0$.
:::

::: solution exr:kam-section-area
*Claim 1* is @exr:kam-rotor-area.

*Claim 2.* Let $g^t$ be the map from the state at the time $0$ to that at the time $t$, and $M(t) = Dg^t(x)$. Then $M' = AM$ with
$$ A = \begin{pmatrix}H_{pq} & H_{pp}\\-H_{qq} & -H_{qp}\end{pmatrix} , $$
taken along the solution. The trace of $A$ is $0$, so $(\det M)' = 0$ and $\det M(t) = \det M(0) = 1$. For $t = T$ this is the claim.

*Claim 3.* Since $\partial H/\partial p_2 > 0$, one can solve $H = E$ for $p_2$ on $q^2 = c$, and $(q^1, p_1)$ are coordinates. Since $(q^2)' = \partial H/\partial p_2 \ne 0$, the time $\vartheta(x)$ of the first return is smooth by the implicit function theorem. The return map is $P(x) = g^{\vartheta(x)}(x)$. For a tangent vector $v$ of the section,
$$ DP\,v = Dg^\vartheta v + d\vartheta(v)X_H . $$
Let $\omega = dq^1 \wedge dp_1 + dq^2 \wedge dp_2$. The number $\omega(X_H, u)$ is $\pm dH(u)$, so it is $0$ for each vector $u$ tangent to the surface $H = E$. The vectors $Dg^\vartheta v$, $Dg^\vartheta w$ and $X_H$ are tangent to it. Hence
$$ \omega(DP\,v, DP\,w) = \omega(Dg^\vartheta v, Dg^\vartheta w) = \omega(v, w) , $$
because the flow preserves $\omega$. On the section $dq^2 = 0$, so $\omega$ is $dq^1 \wedge dp_1$ there.
:::

::: solution exr:kam-homological
We have $\cos\varphi_1\cos\varphi_2 = \frac12\cos(\varphi_1 + \varphi_2) + \frac12\cos(\varphi_1 - \varphi_2)$. For $S = b\sin\langle z, \varphi\rangle$ the left side of @eq:kam-homological is $b\langle z, \nu\rangle\cos\langle z, \varphi\rangle$, and for $S = b\cos\langle z, \varphi\rangle$ it is $-b\langle z, \nu\rangle\sin\langle z, \varphi\rangle$. So
$$ S = -\frac{\sin(\varphi_1 + \varphi_2)}{2(1 + \sqrt2)} - \frac{\sin(\varphi_1 - \varphi_2)}{2(1 - \sqrt2)} + \frac{\cos(3\varphi_1 - 2\varphi_2)}{3 - 2\sqrt2} . $$
The coefficients have about the sizes $0.21$, $1.21$ and $5.83$. The last one is the largest, because $3 - 2\sqrt2 \approx 0.17$ is a small divisor. There is no solution if $\nu_1 = -\nu_2$, $\nu_1 = \nu_2$ or $3\nu_1 = 2\nu_2$.
:::

::: solution exr:kam-golden
The roots of $x^2 + x - 1$ are $\alpha$ and $\alpha' = -1 - \alpha$, with $\alpha + \alpha' = -1$ and $\alpha\alpha' = -1$. So
$$ (z_1 + z_2\alpha)(z_1 + z_2\alpha') = z_1^2 - z_1z_2 - z_2^2 . $$
This is an integer. It is not $0$ for $z \ne 0$, because $\alpha$ and $\alpha'$ are irrational. So its absolute value is at least $1$. Also
$$ \lvert z_1 + z_2\alpha'\rvert \le \lvert z\rvert(1 + \lvert\alpha'\rvert) = \lvert z\rvert(2 + \alpha) = \lvert z\rvert\,\frac{3 + \sqrt5}2 . $$
Hence $\lvert z_1 + z_2\alpha\rvert \ge \frac2{3 + \sqrt5}\cdot\frac1{\lvert z\rvert} = \frac{3 - \sqrt5}2\cdot\frac1{\lvert z\rvert}$. For $z = (1, -1)$ there is equality, since $1 - \alpha = (3 - \sqrt5)/2$. So the constant is the best one.
:::

::: solution exr:kam-duffing
*The series.* With $s = \nu t$ the equation is $\nu^2x_{ss} + x + \varepsilon x^3 = 0$. The order $0$ gives $x_0 = A\cos s$. The order $1$ gives
$$ x_1'' + x_1 = -2\nu_1x_0'' - x_0^3 = 2\nu_1A\cos s - A^3\bigl( \tfrac34\cos s + \tfrac14\cos3s \bigr) . $$
The term with $\cos s$ vanishes for $\nu_1 = \frac38A^2$. The equation $x_1'' + x_1 = -\frac14A^3\cos3s$ has the solution $\frac1{32}A^3\cos3s$. With $x_1(0) = x_1'(0) = 0$ we get $x_1 = \frac1{32}A^3(\cos3s - \cos s)$.

*The bounds.* The energy $\frac12x'^2 + \frac12x^2 + \frac14\varepsilon x^4$ is constant, so
$$ x'^2 = (A^2 - x^2)\bigl( 1 + \tfrac12\varepsilon(A^2 + x^2) \bigr) . $$
For $x = A\sin u$ this gives $u'^2 = 1 + w$ with $w = \frac12\delta(1 + \sin^2u) \ge 0$. One period corresponds to a growth of $u$ by $2\pi$. So $2\pi/\nu = \int_0^{2\pi}(1 + w)^{-1/2}\,du$, and $1/\nu$ is the mean of $(1 + w)^{-1/2}$ over $u$. The means of $\sin^2u$ and $\sin^4u$ are $\frac12$ and $\frac38$. So the mean of $w$ is $\frac34\delta$, and that of $w^2$ is $\frac14\delta^2(1 + 1 + \frac38) = \frac{19}{32}\delta^2$.

The function $(1 + w)^{-1/2}$ is convex. By Jensen's inequality $1/\nu \ge (1 + \frac34\delta)^{-1/2}$, so $\nu \le \sqrt{1 + \frac34\delta} \le 1 + \frac38\delta$. For the other bound we use $(1 + w)^{-1/2} \le 1 - \frac12w + \frac38w^2$ for $w \ge 0$, by Taylor's formula. Hence
$$ \frac1\nu \le 1 - y , \qquad y = \tfrac38\delta - \tfrac{57}{256}\delta^2 . $$
Since $1/\nu > 0$, we have $y < 1$, and $\nu \ge 1/(1 - y) \ge 1 + y$. The two bounds give $\nu = 1 + \frac38\delta + O(\delta^2)$ for the true frequency.
:::

::: solution exr:kam-rope
For small $q$ the function @eq:kam-rope is $-g\ell + \frac{p^2}{2\ell^2} + \frac12g\ell q^2$ up to higher orders. The curve with the energy $E$ above the lowest point is an ellipse with the half axes $\sqrt{2E/(g\ell)}$ and $\ell\sqrt{2E}$. Its area is $2\pi E\sqrt{\ell/g}$, so $I = E\sqrt{\ell/g} = E/\nu$. If $I$ is constant, then $E \propto \ell^{-1/2}$. From $E = \frac12g\ell q_{\max}^2$ we get $q_{\max}^2 \propto \ell^{-3/2}$, so $q_{\max} \propto \ell^{-3/4}$. The horizontal displacement $\ell q_{\max}$ is proportional to $\ell^{1/4}$, and it grows by the factor $1.19$ when $\ell$ doubles.

The change must be slow against one swing. The period is $2\pi\sqrt{\ell/g}$, about $2$ s for $\ell = 1$ m and $2.8$ s for $\ell = 2$ m. In the units of the table, the unit of time is $\sqrt{\ell/g} \approx 0.32$ s, and $\varepsilon = 0.01$ gives $100$ units, about $32$ s. In this time the action changed by less than $1$ percent there. So a time of half a minute is good.
:::

::: solution exr:kam-averaging
*A bound for a function with mean $0$.* Let $h(t)$ have the period $2\pi$ and the mean $0$, with $\lvert h\rvert \le M$. Then $\lvert\int_0^th\rvert \le \pi M$ for all $t$. Indeed we may take $0 \le t \le 2\pi$. For $t \le \pi$ the bound is immediate, and for $t > \pi$ the integral is $-\int_t^{2\pi}h$.

Let $g = f - \bar f$ and $G(x, t) = \int_0^tg(x, s)\,ds$. Then $\lvert g\rvert \le 2B$ and $\lVert\partial_xg\rVert \le 2L$, and both have the mean $0$ in $t$. So $\lvert G\rvert \le 2\pi B$ and $\lVert\partial_xG\rVert \le 2\pi L$.

*The integral along the average.* Let $y(t) = Y(\varepsilon t)$, so $y' = \varepsilon\bar f(y)$. From $\frac d{ds}G(y(s), s) = g(y(s), s) + \varepsilon\,\partial_xG\,\bar f(y(s))$ we get for $0 \le t \le T/\varepsilon$
$$ \Bigl\lvert\int_0^tg(y(s), s)\,ds\Bigr\rvert \le 2\pi B + \varepsilon t \cdot 2\pi L \cdot B \le 2\pi B(1 + LT) . $$

*The difference.* As long as $x(s)$ exists and lies in the closed ball of radius $\rho$ about $y(s)$, this ball is a convex subset of $D$, and $\lvert f(x, s) - f(y, s)\rvert \le L\lvert x - y\rvert$. Since $x' - y' = \varepsilon\bigl( f(x, t) - f(y, t) \bigr) + \varepsilon g(y, t)$ and $x(0) = y(0)$,
$$ \lvert x(t) - y(t)\rvert \le \varepsilon L\int_0^t\lvert x - y\rvert\,ds + 2\pi B(1 + LT)\varepsilon . $$
Gronwall's inequality (@cor:dep-gronwall-affine) gives $\lvert x(t) - y(t)\rvert \le 2\pi B(1 + LT)e^{\varepsilon Lt}\varepsilon \le C\varepsilon < \rho$.

*The solution does not leave.* Suppose that $\lvert x - y\rvert$ reaches the value $\rho$ at a first time $t_1 \le T/\varepsilon$. Up to $t_1$ the estimate holds, so $\lvert x(t_1) - y(t_1)\rvert \le C\varepsilon < \rho$, a contradiction. So $x$ stays in the union of the closed balls about the points $y(t)$, $0 \le t \le T/\varepsilon$. This is a compact subset of $D$. By @thm:exu-blowup a solution that ends before the time $T/\varepsilon$ leaves each compact set. So $x$ exists on $[0, T/\varepsilon]$, and the estimate holds there.
:::

::: solution exr:kam-adiabatic
Write $I = \mathcal{I}(q, p, \tau)$ and $\varphi = \Phi(q, p, \tau)$, with the inverse $q = Q(\varphi, I, \tau)$, $p = P(\varphi, I, \tau)$.

*The equations.* For frozen $\tau$ we have $I' = 0$ and $\varphi' = \nu(I, \tau)$. With $\tau = \varepsilon t$ there are the extra terms $\varepsilon\,\partial_\tau\mathcal{I}$ and $\varepsilon\,\partial_\tau\Phi$. So $I' = \varepsilon g(\varphi, I, \tau)$ and $\varphi' = \nu(I, \tau) + \varepsilon h(\varphi, I, \tau)$, where $g$ and $h$ are smooth and have the period $2\pi$ in $\varphi$.

*The mean of $g$ is $0$.* Differentiate $\mathcal{I}(Q, P, \tau) = I$ in $\tau$. This gives $g = -\mathcal{I}_qQ_\tau - \mathcal{I}_pP_\tau$. The Jacobian determinant is $1$, so the inverse matrix has $Q_\varphi = \mathcal{I}_p$ and $P_\varphi = -\mathcal{I}_q$. Hence $g = P_\varphi Q_\tau - Q_\varphi P_\tau$. The area condition is $2\pi I = \int_0^{2\pi}PQ_\varphi\,d\varphi$ for all $\tau$. Differentiate it in $\tau$ and integrate by parts:
$$ 0 = \int_0^{2\pi}(P_\tau Q_\varphi + PQ_{\varphi\tau})\,d\varphi = \int_0^{2\pi}(P_\tau Q_\varphi - P_\varphi Q_\tau)\,d\varphi = -\int_0^{2\pi}g\,d\varphi . $$

*A better variable.* So $G(\varphi, I, \tau) = \int_0^\varphi g\,d\varphi$ has the period $2\pi$ in $\varphi$. Put $J_* = I - \varepsilon G/\nu$. Since $I'$ and $\tau'$ are $O(\varepsilon)$ and $\varphi' = \nu + O(\varepsilon)$,
$$ J_*' = \varepsilon g - \frac\varepsilon\nu\,g\,\nu + O(\varepsilon^2) = O(\varepsilon^2) . $$
Choose $a < a'' < a'$ and $b' < b'' < b$. On the compact set $a'' \le I \le b''$, $0 \le \tau \le 1$ there are constants with $\lvert J_*'\rvert \le C_1\varepsilon^2$ and $\lvert I - J_*\rvert \le C_2\varepsilon$. So as long as the solution stays in this set and $t \le 1/\varepsilon$,
$$ \lvert I(t) - I(0)\rvert \le C_1\varepsilon^2t + 2C_2\varepsilon \le (C_1 + 2C_2)\varepsilon = C\varepsilon . $$
Choose $\varepsilon_0$ with $C\varepsilon_0 < \min(a' - a'', b'' - b')$. Then the solution cannot reach $I = a''$ or $I = b''$. It stays in a compact set, so it exists up to the time $1/\varepsilon$, and the bound holds there.
:::

::: solution exr:kam-diophantine-measure
Fix $R > 0$, and let $B_R$ be the ball of radius $R$ about $0$. For $\gamma > 0$ let $E_\gamma$ be the set of all $\nu \in B_R$ with $\lvert\langle z, \nu\rangle\rvert < \gamma\lvert z\rvert^{-\tau}$ for some $z \ne 0$.

For one $z$ these $\nu$ lie in a slab between two parallel hyperplanes. Its thickness is $2\gamma\lvert z\rvert^{-\tau}$ divided by the Euclidean length of $z$, so at most $2\gamma\lvert z\rvert^{-\tau - 1}$. The part in $B_R$ lies in a turned box with the other sides $2R$, and its volume is at most $2\gamma\lvert z\rvert^{-\tau - 1}(2R)^{n - 1}$.

If $\lvert z\rvert = m$, then some entry is $\pm m$, and the other entries have at most $2m + 1 \le 3m$ values. So there are at most $2n\,3^{n - 1}m^{n - 1}$ such $z$. The sum of all the volumes is at most
$$ C_R\,\gamma , \qquad C_R = 4n(6R)^{n - 1}\sum_{m = 1}^\infty m^{n - 2 - \tau} . $$
The sum converges, since $\tau > n - 1$. A turned box of volume $v$ can be covered by finitely many boxes with sides parallel to the axes and a total volume of at most $2v$. So $E_\gamma$ has a countable cover by boxes with the total volume $2C_R\gamma$.

A vector in $B_R$ that satisfies @eq:kam-diophantine for no $\gamma$ lies in $E_\gamma$ for each $\gamma > 0$. So the set of these vectors has measure zero (@rem:mult-measure-zero). The full set is the union over $R = 1, 2, 3, \dots$. A countable union of sets of measure zero has measure zero: cover the set number $k$ by boxes of total volume $2^{-k}\eta$.
:::

::: solution exr:kam-resonance-pendulum
*Claim 1.* Hamilton's equations are $\varphi' = \nu(I)$ and $I' = \varepsilon cz\sin\langle z, \varphi\rangle$. So $I'$ has the direction $z$, and $I = I_* + Jz$ stays on the line, with $J' = \varepsilon c\sin\psi$. Let $G(J) = H_0(I_* + Jz)$. Then $\psi' = \langle z, \nu(I_* + Jz)\rangle = G'(J)$. These are the equations $\psi' = \partial\mathcal{K}/\partial J$ and $J' = -\partial\mathcal{K}/\partial\psi$ for $\mathcal{K} = G(J) + \varepsilon c\cos\psi$. Also $G'(0) = \langle z, \nu(I_*)\rangle = 0$ and $G''(0) = a$, and Taylor's formula gives @eq:kam-pendulum.

*Claim 2.* The points with $J = 0$ and $\sin\psi = 0$ are equilibria. With $\cos\psi = \sigma = \pm1$ the linear part is $u' = aJ$, $J' = \varepsilon c\sigma u$ for the deviation $u$ of $\psi$. So $u'' = \varepsilon ac\sigma u$. For $\sigma = -\operatorname{sign}(ac)$ this is an oscillator with the frequency $\sqrt{\varepsilon\lvert ac\rvert}$. There $\mathcal{K}$ has a strict minimum or maximum, since $a$ and $-\varepsilon c\sigma$ have the same sign. So the orbits near this point are closed curves, and it is a center. For the other sign the point is a saddle.

*Claim 3.* We may assume $a > 0$, since otherwise we take $-\mathcal{K}$. The saddle has $c\cos\psi = \lvert c\rvert$ and $J = 0$. The level of $\mathcal{K}$ through it is
$$ G(J) - G(0) = \varepsilon(\lvert c\rvert - c\cos\psi) =: u , \qquad 0 \le u \le 2\varepsilon\lvert c\rvert . $$
Near $0$ the function $G$ is strictly convex with the minimum at $J = 0$. So for small $\varepsilon$ each $u > 0$ belongs to exactly one $J_+ > 0$ and one $J_- < 0$ near $0$. From $G(J) - G(0) = \frac12aJ^2(1 + O(J))$ we get $J_\pm = \pm\sqrt{2u/a} + O(u)$. The width $J_+ - J_-$ grows with $u$. Its greatest value is at $u = 2\varepsilon\lvert c\rvert$, over the center, and it is $2\sqrt{4\varepsilon\lvert c\rvert/a} + O(\varepsilon) = 4\sqrt{\varepsilon\lvert c/a\rvert} + O(\varepsilon)$.
:::

::: solution exr:kam-kolmogorov
The generating function gives, with derivatives at $\varphi$,
$$ I = I' + \varepsilon\Bigl( \frac{\partial X}{\partial\varphi} + \xi + \frac{\partial\langle Y, I'\rangle}{\partial\varphi} \Bigr) , \qquad \varphi' = \varphi + \varepsilon Y(\varphi) . $$
For small $\varepsilon$ this defines a symplectic map near the identity. Write $\partial_\nu = \langle\nu, \partial/\partial\varphi\rangle$ and put $I$ into $H$. Up to $O(\varepsilon^2)$, for bounded $I'$,
$$ H = \langle\nu, I'\rangle + \tfrac12\langle QI', I'\rangle + \varepsilon\bigl( \partial_\nu X + \langle\nu, \xi\rangle + A \bigr) + \varepsilon\Bigl\langle\partial_\nu Y + Q\Bigl( \frac{\partial X}{\partial\varphi} + \xi \Bigr) + B, \; I'\Bigr\rangle + \varepsilon R , $$
where $R = \langle QI', \partial\langle Y, I'\rangle/\partial\varphi\rangle$ is quadratic in $I'$.

*Choice of $X$.* Let $\bar A$ be the mean of $A$. Solve $\partial_\nu X = -(A - \bar A)$. The Fourier coefficients of a smooth function decay faster than each power of $\lvert z\rvert$. So by @prop:kam-homological there is a solution. The same estimate for derivatives of each order shows that $X$ is smooth.

*Choice of $\xi$ and $Y$.* We need $\partial_\nu Y = -Q(\partial X/\partial\varphi + \xi) - B$. The left side has the mean $0$. So $\xi$ must satisfy
$$ \bar Q\xi = -\overline{Q\,\partial X/\partial\varphi} - \bar B , $$
where the bars are means. This has a solution because $\bar Q$ is invertible, and this is the only place where we use it. Then $Y$ exists and is smooth as before.

Now $H = E' + \langle\nu, I'\rangle + \frac12\langle QI', I'\rangle + \varepsilon R + O(\varepsilon^2)$ with $E' = \varepsilon(\bar A + \langle\nu, \xi\rangle)$. Here $Q$ and $R$ are functions of $\varphi = \varphi' + O(\varepsilon)$. If we write them as functions of $\varphi'$, only terms quadratic in $I'$ change at the order $\varepsilon$. So the quadratic part is $\frac12\langle Q'(\varphi')I', I'\rangle$ with $Q' = Q + O(\varepsilon)$, and the terms without $I'$ and linear in $I'$ are $O(\varepsilon^2)$. The step can be repeated, since $\bar Q'$ is still invertible for small $\varepsilon$.
:::

::: solution exr:kam-poincare
(a) In canonical coordinates $\{F, H\} = \sum_j(\partial_{\varphi_j}F\,\partial_{I_j}H - \partial_{I_j}F\,\partial_{\varphi_j}H)$. The order $0$ gives $\langle\nu(I), \partial F_0/\partial\varphi\rangle = 0$. So $F_0$ is constant along the orbits $\varphi + t\nu(I)$. If $\nu(I)$ is nonresonant, these orbits are dense in the torus (@prop:larn-weyl), and $\partial F_0/\partial\varphi = 0$ at this $I$. The map $\nu$ is a local diffeomorphism, and nonresonant vectors are dense. So the nonresonant $I$ are dense in $D$, and by continuity $\partial F_0/\partial\varphi = 0$ everywhere.

(b) The order $1$ gives $\langle\nu, \partial F_1/\partial\varphi\rangle - \langle\partial F_0/\partial I, \partial H_1/\partial\varphi\rangle = 0$. The Fourier coefficient with the index $z$ is $i\langle z, \nu\rangle f_z - i\langle z, \partial F_0/\partial I\rangle h_z = 0$.

(c) Let $\nu(I)$ be resonant, with $\langle z, \nu(I)\rangle = 0$ and $z \ne 0$. By (b) and $h_z(I) \ne 0$ also $\langle z, \partial F_0/\partial I\rangle = 0$. So the two vectors $\nu(I)$ and $\partial F_0/\partial I$ of $\mathbb{R}^2$ are orthogonal to the same vector $z \ne 0$, and they are linearly dependent. Hence $\det(\partial H_0/\partial I, \partial F_0/\partial I) = 0$ at all resonant $I$. These are dense by @prop:larn-resonant-dense, so the determinant is $0$ on $D$. Since $F_0$ and $H_0$ depend on $I$ only, $dF_0$ and $dH_0$ are dependent everywhere. So the series $F$ is no second integral that is independent of $H$ for $\varepsilon \to 0$.

(d) Take $H_1(\varphi) = \sum_{z \in \mathbb{Z}^2}e^{-\lvert z\rvert}\cos\langle z, \varphi\rangle$. The terms for $z$ and $-z$ are equal, so $h_z = e^{-\lvert z\rvert} > 0$. The coefficients decay exponentially, so the series converges for complex $\varphi$ with small imaginary parts, and $H_1$ is analytic.
:::

::: solution exr:kam-compute-rotor
The function `Rotor` in `examples/C8/kam` does the steps. The pictures are @fig:kam-rotor-small and @fig:kam-rotor-large. For $K = 0.5$ the largest $\lvert p\rvert$ is between $1.44$ and $1.47$. A change of the start by $10^{-9}$ changes the point after $40$ kicks by less than $10^{-6}$. For $K = 2$ the largest $\lvert p\rvert$ is more than $50$ in our run. After $40$ kicks the two orbits have nothing in common, and their distance is more than $1$. So your value will differ from ours: rounding errors act like a change of the start. What agrees is the picture as a whole, and the fact that $p$ becomes large.
:::

::: solution exr:kam-lean
The theorem in Mathlib gives integers $m$ and $b$ with $0 < b \le N$ and $\lvert bx - m\rvert \le 1/(N + 1)$. We take $a = -m$.

```lean
example (x : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ a b : ℤ, 0 < b ∧ b ≤ N ∧ |a + b * x| ≤ 1 / (N + 1) := by
  obtain ⟨m, b, hb, hbN, h⟩ := Real.exists_int_int_abs_mul_sub_le x hN
  refine ⟨-m, b, hb, hbN, ?_⟩
  have e : ((-m : ℤ) : ℝ) + b * x = b * x - m := by push_cast; ring
  rw [e]
  exact h
```
:::
