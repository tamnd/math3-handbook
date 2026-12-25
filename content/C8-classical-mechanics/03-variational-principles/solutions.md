---
title: Solutions
---

## Check yourself

::: answer chk:varp-opening
1. With $a = 0$ the time is $\sqrt{2b/g}$. In free fall from rest $b = \frac12 gT^2$, which is the same.
2. $T^2 = \frac2g\big(\frac{a^2}{b} + b\big)$. The derivative in $b$ is $\frac2g(1 - a^2/b^2)$, so the least value is at $b = a$, where the wire goes down at $45$ degrees. The time is $2\sqrt{a/g}$.
3. The integrand is $\sqrt{1 + 4s^2}/(\sqrt{2g}\,s)$, and its integral diverges at $s = 0$. The bead at the start is at rest at a point where the wire is horizontal. No force acts along the wire, and the bead stays there.
:::

::: answer chk:varp-first-variation
1. $\delta S(q)[h] = \int_0^1 2q'h' \, dt = 2\int_0^1 h' \, dt = 2(h(1) - h(0)) = 0$.
2. $\delta S(q)[h] = \int_0^1 h \, dt$. For $h = t(1 - t)$ this is $\frac16 \ne 0$, at every $q$.
3. The integrand is the derivative of $q^2/2$. So $S(q) = \frac12(q(b)^2 - q(a)^2)$, and it does not change in a variation with fixed ends. With the formula, $\delta S(q)[h] = \int_a^b (q'h + qh') \, dt = [qh]_a^b = 0$.
:::

::: answer chk:varp-euler-lagrange
1. The equation is $(t\,q')' = 0$. So $q' = A/t$ and $q = A\log t + B$. The Lagrangian depends on $t$. Here $q'L_v - L = \frac12 t\,q'^2 = A^2/(2t)$ is not constant for $A \ne 0$.
2. No. Along $y = c$ we have $L_v = 0$, but $L_y = -\frac{1}{2\sqrt{2g}}\,c^{-3/2} \ne 0$. This is @pit:varp-constants.
3. The cycloid with $r = 1$ passes through this point at $\theta_1 = \pi/2$. By part 2 of @prop:varp-brachistochrone it is the only one. The time is $\frac\pi2/\sqrt{9.81} = 0.501517$ s.
:::

::: answer chk:varp-hamilton
1. The motion is $x = dt/T$, with the action $\frac12 m(d/T)^2 T = md^2/(2T)$. For $h$ with $h(0) = h(T) = 0$ the mixed term is $m\frac dT\int h' \, dt = 0$. So $S(x + h) = S(x) + \frac m2\int h'^2 \, dt$, which is larger for $h \ne 0$.
2. The action of $x = 0$ is $0$. The curve $\sin(\pi t/4)$ has the action $\frac12 I = -0.383150$, by @eq:varp-second-variation-sine. The curve $\sin(\pi t/2)$ has $I = \frac42(\frac{4\pi^2}{16} - 1) = 2.934802$, and the action $1.467401$.
3. The action of each curve on $[a, b]$ changes by $-c(b - a)$. This is the same number for all curves, so the stationary curves stay the same.
:::

::: answer chk:varp-constraints
1. Here $L = y'^2$ and $K = y$. No curve is stationary for $G$, since $K_y = 1$. So $2y'' = -\lambda$, and with the ends $y = \frac\lambda4 x(1 - x)$. The constraint gives $\frac{\lambda}{24} = 1$. So $\lambda = 24$ and $y = 6x(1 - x)$.
2. For the semicircle above the axis, run clockwise, $y_0 = 0$. At the top $x'/\lvert v \rvert = 1$ and $y = R$, so $\lambda = R = \ell/\pi$. Also $A(\ell) = \ell^2/(2\pi)$ and $A'(\ell) = \ell/\pi$. So $\lambda = A'(\ell)$: the multiplier is the gain of area per unit of rope.
3. The implicit function theorem needs $\partial_u\Phi(0, 0) = \delta G(q)[h_1] \ne 0$. It then corrects $q + sh$ by a multiple of $h_1$, so that the constraint holds.
:::

::: answer chk:varp-geodesics
1. From $L = \frac12(r'^2 + r^2\theta'^2)$ we get $r'' - r\theta'^2 = 0$ and $(r^2\theta')' = 0$, that is $\theta'' + \frac2r r'\theta' = 0$. So $\Gamma^r_{\theta\theta} = -r$ and $\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = 1/r$. The other symbols are $0$.
2. With the angle $\varphi$ and $z$ the metric is $d\varphi^2 + dz^2$. So $\varphi'' = z'' = 0$, and $\varphi$ and $z$ are affine functions of $t$. The motions are rest, circles, vertical lines and helices. A geodesic from $(1, 0, 0)$ to $(1, 0, 1)$ turns by $2\pi k$ with an integer $k$. There are infinitely many, with the lengths $\sqrt{1 + 4\pi^2k^2}$.
3. The Jacobi metric is $2gy(dx^2 + dy^2)$, and the time of descent is the length for $(dx^2 + dy^2)/(2gy)$. The two factors are inverse to each other. The geodesics of the first are the paths of free flight, that is parabolas and vertical lines. Those of the second contain the cycloids.
:::

::: answer chk:varp-maupertuis
1. The momentum is $mv$, so $S_0 = mvd = d\sqrt{2mE}$. The action is $S = \frac12 mv^2T = ET = md^2/(2T)$. So $S_0 = 2ET$.
2. All smooth families of curves from $A$ to $B$ that are run through with the constant speed $\sqrt{2E/m}$. The time is the length divided by this speed, so every other curve takes more time than the segment.
3. $\sin\alpha_2 = \frac43\sin\alpha_1$ is larger than $1$ for $\sin\alpha_1 > \frac34$, that is for $\alpha_1$ above $48.59$ degrees. The light is then reflected at the surface.
:::

## Exercises

::: solution exr:varp-lines
Here $L_y = 0$ and $L_v = y'/\sqrt{1 + y'^2}$. The equation is $\frac{d}{dx}\big(y'/\sqrt{1 + y'^2}\big) = 0$. The function $w/\sqrt{1 + w^2}$ is strictly increasing in $w$, with the derivative $(1 + w^2)^{-3/2}$. So $y'/\sqrt{1 + y'^2}$ is constant exactly when $y'$ is a constant $m$, that is when $y = mx + c$.
:::

::: solution exr:varp-oscillator-equation
$L_v = x'$ and $L_x = -x$, so the equation is $x'' = -x$. The first integral is $x' \cdot x' - L = \frac12 x'^2 + \frac12 x^2$, the energy. The solutions with $x(0) = 0$ are $x = c\sin t$, and $x(T) = c\sin T$. If $T$ is not a multiple of $\pi$, there is exactly one stationary curve, $\sin t/\sin T$. If $T = k\pi$ with $k \ge 1$, then $x(T) = 0$ for each $c$, and there is none.
:::

::: solution exr:varp-beltrami
Along the $C^2$ curve $q$ the functions $L_v$ and $L$ are $C^1$ in $t$. Since $L$ does not depend on $t$, the chain rule gives $\frac{d}{dt}L = L_q \cdot q' + L_v \cdot q''$. So
$$ \frac{d}{dt}\big(q' \cdot L_v - L\big) = q'' \cdot L_v + q' \cdot \frac{d}{dt}L_v - L_q \cdot q' - L_v \cdot q'' = q' \cdot \Big(\frac{d}{dt}L_v - L_q\Big) . $$
If $q$ solves the Euler-Lagrange equation, the right side is $0$, and the left side is the derivative of a constant.

Conversely, let $n = 1$ and let the first integral hold. The product of $q'$ and the continuous function $f = \frac{d}{dt}L_v - L_q$ is $0$. So $f(t) = 0$ at each $t$ with $q'(t) \ne 0$. Such points lie in each subinterval, so they are dense, and $f = 0$ by continuity.
:::

::: solution exr:varp-total-derivative
Along a $C^1$ curve $q$ the added term is $\frac{d}{dt}F(q(t), t)$. So the functionals satisfy $\tilde{S}(q) = S(q) + F(q(b), b) - F(q(a), a)$. In a variation with fixed ends the last two terms do not change. So $\tilde{S}(q_s)$ and $S(q_s)$ have the same derivative at $s = 0$, and the same curves are stationary. The added term $\sum_i F_{q^i}v^i + F_t$ is $C^1$, so $\tilde{L}$ is a Lagrangian in the sense of @def:varp-functional.
:::

::: solution exr:varp-catenary
Let $D = \sqrt{1 + y'^2}$. Then $L_y = D$ and $L_v = yy'/D$. Since $\frac{d}{dx}(y'/D) = y''/D^3$, the equation is
$$ \frac{y'^2}{D} + \frac{y\,y''}{D^3} = D . $$
Multiply by $D^3$: $y'^2D^2 + y\,y'' = D^4$. Since $D^4 - y'^2D^2 = D^2(D^2 - y'^2) = D^2$, this is $y\,y'' = 1 + y'^2$. All steps can be reversed.

The catenary $y = c\cosh((x - x_0)/c)$ has $y' = \sinh((x - x_0)/c)$ and $y'' = \frac1c\cosh((x - x_0)/c)$. So $y\,y'' = \cosh^2((x - x_0)/c) = 1 + y'^2$.

Now let $y$ be any solution, and take a point $x_1$ with $y(x_1) = y_1 > 0$ and $y'(x_1) = m$. Put $c = y_1/\sqrt{1 + m^2}$, and choose $x_0$ with $\sinh((x_1 - x_0)/c) = m$. The catenary with these constants has at $x_1$ the slope $m$ and the value $c\sqrt{1 + m^2} = y_1$. The equation $y'' = (1 + y'^2)/y$ has a smooth right side for $y > 0$. By @thm:exu-picard-lindelof two solutions with the same initial values agree on their common interval. So $y$ is a piece of this catenary.
:::

::: solution exr:varp-half-circles
Let $D = \sqrt{1 + y'^2}$ and $L = D/y$. Then $L_v = y'/(yD)$ and $L_y = -D/y^2$. The equation is
$$ \frac{y''}{yD^3} - \frac{y'^2}{y^2D} = -\frac{D}{y^2} . $$
Multiply by $y^2D^3$. Since $D^4 - y'^2D^2 = D^2$, it becomes $y\,y'' = -(1 + y'^2)$.

On the half circle $y = \sqrt{R^2 - (x - x_0)^2}$ we have $y\,y' = -(x - x_0)$, and one more derivative gives $y'^2 + y\,y'' = -1$. So half circles with the center on the axis are solutions. Let $y$ be any solution with $y(x_1) = y_1$ and $y'(x_1) = m$. The half circle with $x_0 = x_1 + y_1m$ and $R = y_1\sqrt{1 + m^2}$ has the same values at $x_1$. The equation $y'' = -(1 + y'^2)/y$ is smooth for $y > 0$, so by @thm:exu-picard-lindelof $y$ is an arc of this half circle. It cannot go past an end, since $y$ would be $0$ there.
:::

::: solution exr:varp-fundamental
Suppose $f \ne 0$. By continuity there are a component $i$ and a point $t_0$ with $a < t_0 < b$ and $f^i(t_0) \ne 0$. Change the sign of $f$ if needed, so that $f^i(t_0) = 2\mu > 0$. By continuity there is $R > 0$ with $[t_0 - R, t_0 + R] \subset (a, b)$ and $f^i(t) \ge \mu$ for $\lvert t - t_0 \rvert \le R$. Let $\beta(t) = b_{R/2,R}(t - t_0)$ with the bump function @eq:pou-bump-rn for $n = 1$. By @lem:pou-step it is smooth with values in $[0, 1]$, it is $1$ for $\lvert t - t_0 \rvert \le R/2$, and $0$ for $\lvert t - t_0 \rvert \ge R$. Let $h$ have the component $h^i = \beta$ and all other components $0$. It is smooth and vanishes near $a$ and $b$. But
$$ \int_a^b f \cdot h \, dt = \int_{t_0 - R}^{t_0 + R} f^i\beta \, dt \ge \int_{t_0 - R/2}^{t_0 + R/2} \mu \, dt = \mu R > 0 , $$
a contradiction. So $f = 0$ on $(a, b)$, and by continuity on $[a, b]$.
:::

::: solution exr:varp-great-circles
The Lagrangian $L = \sqrt{1 + \sin^2\theta\,\varphi'^2}$ does not depend on $\varphi$. So
$$ L_{\varphi'} = \frac{\sin^2\theta\,\varphi'}{\sqrt{1 + \sin^2\theta\,\varphi'^2}} = k $$
is constant. If $k = 0$, then $\varphi$ is constant, and the curve lies on a meridian, in a plane through the center. Let $k \ne 0$. A reflection $\varphi \to -\varphi$ changes the sign of $k$, so let $k > 0$. The formula gives $k < \sin\theta \le 1$ along the curve. Solving for $\varphi' > 0$ gives
$$ \varphi' = \frac{k}{\sin\theta\sqrt{\sin^2\theta - k^2}} . $$
Put $w = \cot\theta$, so $dw/d\theta = -1/\sin^2\theta$ and $\sin^2\theta = 1/(1 + w^2)$. Then
$$ \frac{d\varphi}{dw} = -\frac{k\sin\theta}{\sqrt{\sin^2\theta - k^2}} = -\frac{k}{\sqrt{1 - k^2 - k^2w^2}} . $$
This is the derivative of $\arccos(w/A)$ with $A = \sqrt{1 - k^2}/k$. So $\varphi - \varphi_0 = \arccos(w/A)$, that is $\cot\theta = A\cos(\varphi - \varphi_0)$. Multiply by $\sin\theta$. With $x = \sin\theta\cos\varphi$, $y = \sin\theta\sin\varphi$ and $z = \cos\theta$ this is
$$ z = A(x\cos\varphi_0 + y\sin\varphi_0) , $$
the equation of a plane through the center.
:::

::: solution exr:varp-tautochrone
By the conservation of energy the speed at the parameter $\theta$ is $\sqrt{2g(y(\theta) - y(\theta_0))} = \sqrt{2gr(\cos\theta_0 - \cos\theta)}$. The length element is $r\sqrt{2(1 - \cos\theta)} \, d\theta$. So the time is
$$ T = \sqrt{\frac rg}\int_{\theta_0}^\pi \sqrt{\frac{1 - \cos\theta}{\cos\theta_0 - \cos\theta}} \, d\theta . $$
Let $w = \cos(\theta/2)$ and $w_0 = \cos(\theta_0/2) \in (0, 1]$. Then $1 - \cos\theta = 2\sin^2(\theta/2)$, $\cos\theta_0 - \cos\theta = 2(w_0^2 - w^2)$ and $dw = -\frac12\sin(\theta/2) \, d\theta$. On $[\theta_0 + \delta, \pi]$ the substitution gives $2\int_0^{w_1} dw/\sqrt{w_0^2 - w^2} = 2\arcsin(w_1/w_0)$, with $w_1 = \cos((\theta_0 + \delta)/2)$. As $\delta \to 0$, $w_1 \to w_0$ and the value tends to $\pi$. So the improper integral converges, and $T = \pi\sqrt{r/g}$ for each $\theta_0$. For $r = 1$ and $g = 9.81$ this is $1.00303$ s. Huygens proved this property of the cycloid and used it for his pendulum clock.
:::

::: solution exr:varp-snell
The time is
$$ T(x) = \frac{\sqrt{x^2 + a^2}}{v_1} + \frac{\sqrt{(d - x)^2 + b^2}}{v_2} . $$
The function $\sqrt{x^2 + a^2}$ has the second derivative $a^2(x^2 + a^2)^{-3/2} > 0$, and the same holds for the second term. So $T'' > 0$ and $T'$ is strictly increasing on $\mathbb{R}$. Now
$$ T'(x) = \frac{1}{v_1}\frac{x}{\sqrt{x^2 + a^2}} - \frac{1}{v_2}\frac{d - x}{\sqrt{(d - x)^2 + b^2}} , $$
so $T'(0) < 0 < T'(d)$. By the intermediate value theorem $T'$ has a zero $x^*$ in $(0, d)$, and only one. Since $T' < 0$ to the left of $x^*$ and $T' > 0$ to the right, $x^*$ is the only minimum. The two fractions in $T'(x^*)$ are $\sin\alpha_1$ and $\sin\alpha_2$, which gives @eq:varp-snell.
:::

::: solution exr:varp-short-minimum
*Step 1.* Let $c_k = \cos\frac{k\pi t}{T}$ and $s_k = \sin\frac{k\pi t}{T}$ for $k \ge 1$. In the space of continuous functions on $[0, T]$ with the inner product $\int_0^T fg \, dt$, the functions $\sqrt{2/T}\,c_k$ form an orthonormal list, and so do the $\sqrt{2/T}\,s_k$. Since $h(0) = h(T) = 0$, integration by parts gives
$$ \frac2T\int_0^T h'c_k \, dt = \frac2T \cdot \frac{k\pi}{T}\int_0^T h\,s_k \, dt = \frac{k\pi}{T}\,b_k . $$
Bessel's inequality for $h'$ gives $\frac T2\sum_{k \le N} \frac{k^2\pi^2}{T^2}b_k^2 \le \int_0^T h'^2 \, dt$ for each $N$, and so for the infinite sum.

*Step 2.* Extend $h$ to $[-T, T]$ as an odd function, and then to $\mathbb{R}$ with the period $2T$. The extension is continuous, since $h(0) = h(T) = 0$. Let $\varepsilon > 0$. After a change of scale, @cor:sw-trigonometric gives a real trigonometric polynomial $P$ of period $2T$ with $\lvert h - P \rvert < \varepsilon$. The odd part $\frac12(P(t) - P(-t))$ is a linear combination of $s_1, \dots, s_N$ for some $N$. It is also closer to $h$ than $\varepsilon$, since $h$ is odd. Among the linear combinations of $s_1, \dots, s_N$, the orthogonal projection $\sum_{k \le N} b_ks_k$ is closest to $h$ in the norm of the inner product. So
$$ 0 \le \int_0^T h^2 \, dt - \frac T2\sum_{k \le N} b_k^2 = \int_0^T \Big( h - \sum_{k \le N} b_ks_k \Big)^2 dt \le \varepsilon^2T . $$
Since $\varepsilon$ is arbitrary, $\int_0^T h^2 \, dt = \frac T2\sum_{k \ge 1} b_k^2$.

*Step 3.* The two steps give
$$ \int_0^T h'^2 \, dt \ge \frac T2\sum_{k \ge 1}\frac{k^2\pi^2}{T^2}b_k^2 \ge \frac{\pi^2}{T^2}\int_0^T h^2 \, dt . $$
So $I(h) \ge (1 - T^2/\pi^2)\int_0^T h'^2 \, dt$ for each $T$.

Let $T < \pi$. If $h \ne 0$, then $h$ is not constant, since $h(0) = 0$. So $\int h'^2 \, dt > 0$ and $I(h) > 0$. By @eq:varp-second-variation the motion has the least action, and no other curve has this action.

Let $T = \pi$. Then $I(h) \ge \frac\pi2\sum_k (k^2 - 1)b_k^2 \ge 0$. If $I(h) = 0$, then $b_k = 0$ for $k \ge 2$. By step 2, $\int_0^\pi (h - b_1\sin t)^2 \, dt = 0$, so $h = b_1\sin t$. Conversely, $I(c\sin t) = c^2\int_0^\pi \cos 2t \, dt = 0$.

Let $T > \pi$. For $h = s_k$ we have $I(s_k) = \frac T2\big(\frac{k^2\pi^2}{T^2} - 1\big)$. This is negative for $k = 1$ and positive for $k > T/\pi$. Since $I(\eta h) = \eta^2I(h)$, curves $x + \eta s_k$ as close to $x$ as we like have a smaller action, and others have a larger one.
:::

::: solution exr:varp-hamilton-principle
Let $\gamma$ be a motion and $\gamma_s$ a variation with fixed ends. Its field $h(t) = \partial_s\gamma_s(t)|_{s=0}$ is a tangent vector of $Q$ at $\gamma(t)$. The curve $\gamma$ is covered by open chart domains. By compactness there are cuts $a = t_0 < \dots < t_k = b$ such that $\gamma([t_{i-1}, t_i])$ lies in the domain of a chart $q_{(i)}$. Again by compactness, $\gamma_s([t_{i-1}, t_i])$ lies in the same domain for small $\lvert s \rvert$. In this chart use @thm:varp-first-variation on $[t_{i-1}, t_i]$. Since $\gamma$ solves Lagrange's equations, the integral in @eq:varp-first-variation-parts is $0$. So
$$ \frac{d}{ds}S(\gamma_s)\Big|_{s=0} = \sum_{i=1}^k \big[ L_v \cdot h \big]_{t_{i-1}}^{t_i} , $$
where $L_v \cdot h$ is computed in the $i$-th chart. But
$$ L_v \cdot h = \frac{d}{d\eta}L\big(\gamma(t), \gamma'(t) + \eta\,h(t), t\big)\Big|_{\eta=0} . $$
The right side uses only the vector space $T_{\gamma(t)}Q$, so it has the same value in every chart. The terms at $t_1, \dots, t_{k-1}$ cancel, and $h(a) = h(b) = 0$. The derivative is $0$.

Conversely, let $\gamma$ be stationary, and let $q$ be a chart whose domain contains $\gamma([c, d])$ with $a \le c < d \le b$. Let $h \colon [c, d] \to \mathbb{R}^n$ be smooth and vanish near $c$ and $d$. In the chart let $\gamma_s = q + sh$ on $[c, d]$, and let $\gamma_s = \gamma$ outside. For small $\lvert s \rvert$ this is a variation with fixed ends. By @thm:varp-first-variation, $\int_c^d (L_q - \frac{d}{dt}L_v) \cdot h \, dt = 0$. By @lem:varp-fundamental, $\gamma$ solves Lagrange's equations on $[c, d]$ in the chart $q$. Each time lies in such an interval, for each chart that $\gamma$ meets. So $\gamma$ is a motion.
:::

::: solution exr:varp-jacobi-metric
Let $\gamma_s$ be a variation of $\gamma$ with fixed ends. Since $U(\gamma) < E$ on the compact interval $[a, b]$, the curves $\gamma_s$ stay in $Q_E$ for small $\lvert s \rvert$. The energy condition says $\lvert\gamma'\rvert_g^2 = 2(E - U(\gamma)) > 0$, so $\gamma$ is regular, and $\gamma_s$ is regular for small $\lvert s \rvert$. So $A = \sqrt{2(E - U(\gamma_s))}$ and $B = \lvert\gamma_s'\rvert_g$ are positive smooth functions of $(s, t)$, and $A = B$ at $s = 0$. The length of $\gamma_s$ for $g_E$ is $\int_a^b AB \, dt$. The action is
$$ S(\gamma_s) = \int_a^b \big( \tfrac12B^2 - U(\gamma_s) \big) \, dt = \int_a^b \tfrac12(A^2 + B^2) \, dt - E(b - a) . $$
At $s = 0$,
$$ \partial_s(AB) = B\,\partial_sA + A\,\partial_sB = A\,\partial_sA + B\,\partial_sB = \partial_s\big( \tfrac12(A^2 + B^2) \big) . $$
So the length for $g_E$ and the action have the same derivative at $s = 0$, for each variation. One vanishes for all variations exactly when the other does. By @thm:varp-hamilton-principle this is the claim.
:::

::: solution exr:varp-isoperimetric-circle
1. A regular closed curve is not stationary for the length. By @ex:varp-lines a stationary curve is a segment run in one direction, and its two ends are different. So @prop:varp-isoperimetric applies with $L = y\,v_x$ and $K = \lvert v \rvert$. The equations are @eq:varp-dido, and as in @ex:varp-semicircle-multiplier they give $(x - x_0)^2 + (y - y_0)^2 = \lambda^2$. Here $\lambda \ne 0$, since a regular curve is not a point. So the curve moves on a circle. It is regular, so it runs in one direction. It starts and ends at $P$, so it runs around the whole circle one or more times.
2. By @thm:arc-length-parametrization let the curve have constant speed on $[0, 2\pi]$. Let $P$ and $P'$ be its points at the times $0$ and $\pi$. Turn and shift the plane so that $P$ and $P'$ lie on the $x$-axis. This does not change the signed area. Each half has the length $\ell/2$ and its ends on the axis. By @prop:varp-semicircle, for each half $\int y\,x' \, dt \le (\ell/2)^2/(2\pi) = \ell^2/(8\pi)$. The sum is $A \le \ell^2/(4\pi)$.

   Let equality hold. Then it holds for both halves, and each is a semicircle with its ends on the axis, run clockwise, of the length $\ell/2$ and so of the radius $\ell/(2\pi)$. The first goes from $P$ to $P'$ and the second from $P'$ to $P$, so both have the diameter $PP'$. Both run clockwise, so one is above the axis and the other below it. Together they are a circle run once clockwise. Conversely, such a circle has $A = \pi R^2$ and $\ell = 2\pi R$, so $\ell^2 = 4\pi A$.
:::

::: solution exr:varp-bernoulli
1. At each border between two layers @eq:varp-snell gives $\sin\alpha/v = \sin\alpha'/v'$ with the speeds of the two layers. With $v = \sqrt{2gy}$ the quotient $\sin\alpha/\sqrt y$ is the same in all layers. In the limit we ask of a smooth ray that $\sin\alpha/\sqrt y$ is constant along it. The angle with the vertical has $\sin\alpha = dx/\sqrt{dx^2 + dy^2} = 1/\sqrt{1 + y'^2}$. The constant is positive. Write it as $1/\sqrt{2r}$ and square: $y(1 + y'^2) = 2r$.
2. While the ray goes down, $y' = \sqrt{(2r - y)/y}$, so $dx = \sqrt{y/(2r - y)} \, dy$. With $y = r(1 - \cos\theta)$, $0 < \theta < \pi$,
$$ \sqrt{\frac{y}{2r - y}} = \sqrt{\frac{1 - \cos\theta}{1 + \cos\theta}} = \tan\frac\theta2 , \qquad dx = \tan\frac\theta2 \cdot r\sin\theta \, d\theta = 2r\sin^2\frac\theta2 \, d\theta = r(1 - \cos\theta) \, d\theta . $$
With $x = 0$ at $\theta = 0$ this gives $x = r(\theta - \sin\theta)$, the cycloid.
3. Let $A$ be the origin, let $B = (a, b)$ with $a, b > 0$, and let the arch have the radius $r_0$. A point of the arch lies on the line $AB$ exactly when $x/y = a/b$. In the proof of part 2 of @prop:varp-brachistochrone we saw that this holds for exactly one $\theta_1 \in (0, 2\pi)$. So there is exactly one such point $Q$, with the distance $AQ > 0$. Scaling by $\rho = AB/AQ$ from $A$ takes $Q$ to $B$. It takes the arch of radius $r_0$ to the arch of radius $\rho r_0$ from $A$, since both coordinates are proportional to the radius. So the scaled arch is the cycloid of part 2 of the proposition, and by part 3 it is the brachistochrone among graphs.
4. It does not prove part 3. The law of refraction is a condition for a stationary path, and it holds for a smooth ray only after a limit that needs a proof. So the argument finds the only candidate. That the cycloid is faster than every other graph is a separate statement, and @prop:varp-brachistochrone proves it by convexity.
:::

::: solution exr:varp-euler
1. The length element is $\sqrt{r^2 + r'^2} \, d\theta$, so the integral is $\int v(r)\sqrt{r^2 + r'^2} \, d\theta$. Its Lagrangian does not depend on $\theta$. The first integral is
$$ r'\,\frac{v\,r'}{\sqrt{r^2 + r'^2}} - v\sqrt{r^2 + r'^2} = -\frac{v\,r^2}{\sqrt{r^2 + r'^2}} . $$
So $v\,r^2/\sqrt{r^2 + r'^2} = C$ is constant.
2. At a point of the orbit the unit vectors $\mathbf{e}_r$ and $\mathbf{e}_\theta$ give the tangent direction $(r'\mathbf{e}_r + r\mathbf{e}_\theta)/\sqrt{r^2 + r'^2}$. The position is $r\mathbf{e}_r$. The distance from the center to the tangent is the length of the part of $r\mathbf{e}_r$ normal to the tangent, $P = r \cdot r/\sqrt{r^2 + r'^2}$. So $vP = C$: the speed is inversely proportional to the distance from the center to the tangent. For a unit mass $vP = \lvert\mathbf{x} \times \mathbf{x}'\rvert$ is the length of the angular momentum. By @cor:nwtn-areal it is twice the rate at which area is swept, so Euler's result is the law of areas.
3. Here $v^2 = 2(E + u)$ with $u = 1/r$. Since $r' = -u'/u^2$, we have $r^2 + r'^2 = (u^2 + u'^2)/u^4$, and part 1 becomes $C^2 = v^2/(u^2 + u'^2)$. So
$$ u'^2 + u^2 = \frac{2(E + u)}{C^2} . $$
The derivative is $2u'(u'' + u - 1/C^2) = 0$. The points with $u' = 0$ are isolated, so $u'' + u = 1/C^2$ holds everywhere by continuity. The solutions are $u = \frac{1}{C^2}(1 + e\cos(\theta - \theta_0))$ with $e > 0$, that is
$$ r = \frac{C^2}{1 + e\cos(\theta - \theta_0)} . $$
These are the conics of @thm:nwtn-kepler-orbit with $p = C^2 = \lvert\mathbf{M}\rvert^2$.
4. The principle needs a speed that depends only on the place, as the energy law gives it. With the resistance $-kv$ and no other force, $v\,dv/ds = -kv$. So $v = v_0 - ks$, where $s$ is the length of the path that the body has covered. The speed at a point depends on the path to it. Then $\int v \, ds$ is not the integral of a function of the place and the direction, and the energy is not constant. @thm:varp-maupertuis does not apply.
:::

::: solution exr:varp-compute
1. For the pendulum $U = -\cos q$, so $U' = \sin q$ and $U'' = \cos q$. The call is `DiscretePath(math.Sin, math.Cos, 0, 1, 2, n)`. It gives no negative pivots and the values

   | $n$ | $q(1)$ | $v_h$ |
   | --- | --- | --- |
   | $20$ | $0.844864$ | $0.995157$ |
   | $200$ | $0.844489$ | $0.996138$ |

2. Let $F(v)$ be `Shoot(math.Sin, 0, v, 2, 2000)` minus $1$. Bisection between $0.5$ and $1.9$ gives $v = 0.996148$, and the motion has $q(1) = 0.844485$. The errors of $q(1)$ are $3.8 \cdot 10^{-4}$ and $3.8 \cdot 10^{-6}$, and those of $v_h$ are $9.9 \cdot 10^{-4}$ and $9.9 \cdot 10^{-6}$. Both fall by about $100$ when $n$ grows by $10$, as for an error of the order $h^2$.
3. Let $q$ be the motion and $\eta \ne 0$ a $C^1$ function with $\eta(0) = \eta(2) = 0$. Since $U'' = \cos q \le 1$, Taylor's theorem gives $U(q + \eta) \le U(q) + U'(q)\eta + \frac12\eta^2$. The term $\int (q'\eta' - U'(q)\eta) \, dt$ is $0$, since $q$ is a motion. So
$$ S(q + \eta) - S(q) \ge \tfrac12\int_0^2 (\eta'^2 - \eta^2) \, dt > 0 $$
by part 1 of @prop:varp-short-minimum, as $2 < \pi$. So the motion is the only curve with the least action, and there is only one motion with these ends.
:::

::: solution exr:varp-lean-stationary
The derivative of a real function at a local minimum is $0$, and `hmin.hasDerivAt_eq_zero` states this for `HasDerivAt`.

```lean
example {E : Type*} [AddCommGroup E] [Module ℝ E]
    (S : E → ℝ) (q h : E) (d : ℝ)
    (hmin : IsLocalMin (fun s : ℝ => S (q + s • h)) 0)
    (hd : HasDerivAt (fun s : ℝ => S (q + s • h)) d 0) :
    d = 0 :=
  hmin.hasDerivAt_eq_zero hd
```
:::
