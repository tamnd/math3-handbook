---
title: Solutions
---

## Check yourself

::: answer chk:dfm-alternating
1. $(dx \wedge dy)(u, v) = 1 \cdot 1 - 2 \cdot 3 = -5$, and $(dy \wedge dx)(u, v) = 5$. The sign is negative, so the turn from $u$ to $v$ is clockwise.
2. $\alpha(u, v) = \mathbf{n} \cdot (u \times v)$ with $\mathbf{n} = (2, 0, 1)$. Then $(i_u \alpha)(w) = \mathbf{n} \cdot (u \times w) = (\mathbf{n} \times u) \cdot w$, which is $0$ for all $w$ exactly when $u$ is a multiple of $(2, 0, 1)$.
3. $\binom{4}{2} = 6$, and $\Lambda^5(V^*) = 0$ since $5 > 4$.
:::

::: answer chk:dfm-forms
1. The Jacobian of $(r, t) \mapsto (r\cos t, r\sin t)$ has the determinant $r$, so $dx \wedge dy = r \, dr \wedge dt$.
2. $\omega_p(e_1, e_2) = \det(e_3, e_1, e_2) = 1$, and $\omega_p(e_2, e_1) = -1$.
3. Yes. The antipodal map $a(p) = -p$ gives $a^*(z \, dz) = (-z) \, d(-z) = z \, dz$, so the form takes the same value at $p$ and $-p$ on the vectors that $da$ matches, and it descends.
:::

::: answer chk:dfm-pullback
1. $c^*(x \, dx + y \, dy) = \cos t \, (-\sin t) \, dt + \sin t \cos t \, dt = 0$. By rule 4, $x \, dx + y \, dy = d\big( \frac12 (x^2 + y^2) \big)$ pulls back to $d$ of the constant $\frac12$, which is $0$.
2. $\det \begin{pmatrix} 1 & 1 \\ v & u \end{pmatrix} = u - v$, so $F^*(dx \wedge dy) = (u - v) \, du \wedge dv$. It is $0$ on the line $u = v$, where $F$ folds the plane.
3. $da_p(v) = -v$, so $(a^*\omega)_p(v, w) = \omega_{-p}(-v, -w) = \det(-p, -v, -w) = -\det(p, v, w) = -\omega_p(v, w)$.
:::

::: answer chk:dfm-exterior-derivative
1. $d(xy \, dz) = y \, dx \wedge dz + x \, dy \wedge dz$. Then $d$ of this is $dy \wedge dx \wedge dz + dx \wedge dy \wedge dz = 0$.
2. $d\omega = dx \wedge dy$, so $d\omega(X, Y) = 1 \cdot x - 0 \cdot 0 = x$. On the right, $X(\omega(Y)) = \partial_x(x^2) = 2x$ and $Y(\omega(X)) = 0$. Also $[X, Y] = \partial_y$, so $\omega([X, Y]) = x$. The right side is $2x - 0 - x = x$.
3. First, $\eta$ is a $1$-form on a $1$-manifold, so $d\eta$ is a $2$-form there, which is $0$. Second, $d\eta = \iota^* d(x \, dy) = \iota^*(dx \wedge dy)$, which is $0$ since $\Lambda^2$ of a line is $0$.
:::

::: answer chk:dfm-cartan
1. $i_X(dx \wedge dy) = x \, dy$, so $\mathcal{L}_X(dx \wedge dy) = d(x \, dy) + i_X(0) = dx \wedge dy$. The flow gives $\theta_t^*(dx \wedge dy) = d(e^t x) \wedge dy = e^t \, dx \wedge dy$, with the derivative $dx \wedge dy$ at $t = 0$.
2. The field $(x, -y, 0)$ has the divergence $1 - 1 + 0 = 0$, so its flow keeps the volume by @prop:dfm-divergence-free. The field $(x, y, z)$ has the divergence $3$, and its flow $e^t p$ multiplies volumes by $e^{3t}$.
3. If $d\omega = 0$, then Cartan's formula gives $\mathcal{L}_X \omega = d(i_X \omega)$.
:::

::: answer chk:dfm-closed-exact
1. $d\eta = 2 \, dx \wedge dy \ne 0$, so $\eta$ is not closed. Its pullback to $S^1$ is $d\theta$, which is closed and not exact by @prop:dfm-angle-form.
2. With $\gamma(t) = (\cos t, \sin t)$, the form $(1 + x) \, d\theta$ pulls back to $dt + \cos t \, dt$. The function $f = y$ has $\gamma^* df = \cos t \, dt$. So $f = y$, and $c = 1$.
3. No. $d(x \, dy \wedge dz) = dx \wedge dy \wedge dz \ne 0$, so the form is not even closed.
:::

::: answer chk:dfm-maxwell
1. $F = 2 \, dx \wedge dy + dz \wedge dt$. Its coefficients are constant, so $dF = 0$.
2. $A = x \, dy - y \, dx$ has $dA = 2 \, dx \wedge dy$. So does $A = 2x \, dy$. They differ by $d(xy)$, a gauge transformation.
3. ${\star}(dx \wedge dt) = dy \wedge dz$, and ${\star}(dy \wedge dz) = -dx \wedge dt$. So ${\star}{\star}(dx \wedge dt) = -dx \wedge dt$.
:::

::: answer chk:dfm-symplectic
1. $X_H = p \, \partial_q - q \, \partial_p$. Its integral curves are $q = r\cos(t - t_0)$, $p = -r\sin(t - t_0)$, circles about $0$ run clockwise at the angular speed $1$.
2. $\omega$ is closed, since its coefficients are constant. For $v = (a, b, c, e)$, $i_v \omega = a \, dy - b \, dx + c \, dw - e \, dz$, which is $0$ only for $v = 0$. The two cross terms are equal, since $2$-forms commute, and $\omega \wedge \omega = 2 \, dx \wedge dy \wedge dz \wedge dw$.
3. The rotation about the $x$-axis, $X = -z \, \partial_y + y \, \partial_z$. The cyclic change $(x, y, z) \mapsto (y, z, x)$ is a rotation, so it keeps $\omega$, and it carries the case $H = z$ of @sec:dfm-symplectic to this one.
:::

## Exercises

::: solution exr:dfm-wedge-compute
1. $(dx + dy) \wedge (dx - dy) = -dx \wedge dy + dy \wedge dx = -2 \, dx \wedge dy$. The package prints `(-2) dx1^dx2` for this product.
2. The terms $dy \wedge dy$ and $dz \wedge dz$ are $0$, and $dz \wedge dy = -dy \wedge dz$. So the product is $dx \wedge dy - dx \wedge dz - 3 \, dy \wedge dz$.
3. The squares $(dx \wedge dy)^2$ and $(dz \wedge dw)^2$ are $0$. The two cross terms are equal, since $2$-forms commute. So the product is $2 \, dx \wedge dy \wedge dz \wedge dw$.
:::

::: solution exr:dfm-wedge-eval
1. $(dx \wedge dy)(u, v) = 1 \cdot 1 - 0 \cdot 0 = 1$ and $(dy \wedge dz)(u, v) = 0 \cdot 1 - 2 \cdot 1 = -2$. So $\alpha(u, v) = 1 - 6 = -5$.
2. The coefficients of $dy \wedge dz$, $dz \wedge dx$ and $dx \wedge dy$ give $n = (3, 0, 1)$. Then $u \times v = (-2, -1, 1)$ and $n \cdot (u \times v) = -6 + 0 + 1 = -5$.
3. $\alpha(u, v) = 0$ exactly when $u \times v$ is orthogonal to $n$, that is, when the plane of $u$ and $v$ contains $n$. For example $u = (3, 0, 1)$ and $v = (0, 1, 0)$: $\alpha(u, v) = 3 + 3 \cdot (-1) = 0$. All such planes contain the line through $n$.
:::

::: solution exr:dfm-interior
1. $i_{\partial_x}(dx \wedge dy) = dy$, as the package confirms. For the rotation field, $i_X(dx \wedge dy) = X^x \, dy - X^y \, dx = -y \, dy - x \, dx$.
2. $i_{\partial_x}(dx \wedge dy \wedge dz) = dy \wedge dz$. For the radial field, $x \, dy \wedge dz - y \, dx \wedge dz + z \, dx \wedge dy$, which is $\Phi$.
3. $i_X(dy \wedge dz) = y \, dz - z \, dy$, $i_X(dz \wedge dx) = z \, dx - x \, dz$ and $i_X(dx \wedge dy) = x \, dy - y \, dx$. So $i_X \Phi = x(y \, dz - z \, dy) + y(z \, dx - x \, dz) + z(x \, dy - y \, dx) = 0$.
:::

::: solution exr:dfm-polar-pullback
With $P^*dx = \cos t \, dr - r \sin t \, dt$ and $P^*dy = \sin t \, dr + r \cos t \, dt$:
$$ P^*(x \, dy - y \, dx) = r^2 \, dt , \qquad P^*(x \, dx + y \, dy) = r \, dr , \qquad P^*(dx \wedge dy) = r \, dr \wedge dt . $$
The Jacobian of $P$ has the determinant $r \cos^2 t + r \sin^2 t = r$, as @prop:dfm-top-pullback predicts.
:::

::: solution exr:dfm-curl-grad
By @eq:dfm-grad-curl-div, $df = \omega_{\operatorname{grad} f}$ and $d\omega_F = \Phi_{\operatorname{curl} F}$. So $d(df) = \Phi_{\operatorname{curl} \operatorname{grad} f}$, and a flux form is $0$ only for the field $0$. In the same way, $d(\Phi_G) = (\operatorname{div} G) \, \mathrm{vol}$ with $G = \operatorname{curl} F$ gives $\operatorname{div} \operatorname{curl} F = 0$.

For $f = x^2 y z$, $\operatorname{grad} f = (2xyz, x^2 z, x^2 y)$, and its curl is $(x^2 - x^2, 2xy - 2xy, 2xz - 2xz) = 0$. For $F = (yz, xz^2, x^3)$, $\operatorname{curl} F = (-2xz, y - 3x^2, z^2 - z)$, with the divergence $-2z + 1 + 2z - 1 = 0$.
:::

::: solution exr:dfm-angle-not-exact
1. With $r^2 = x^2 + y^2$, $\partial_x(x/r^2) = (y^2 - x^2)/r^4$ and $\partial_y(-y/r^2) = (y^2 - x^2)/r^4$. The coefficient of $dx \wedge dy$ in $d(d\theta)$ is their difference, $0$.
2. $c^* df = d(f \circ c)$, so $\int_0^{2\pi} c^* df = f(c(2\pi)) - f(c(0)) = 0$. Panel (b) of @fig:dfm-angle shows that the continuous angle along $A$ grows by $2\pi$, so the integral of $d\theta$ over $A$ is $2\pi$.
3. On $x > 0$, $f = \arctan(y/x)$ has $df = (x \, dy - y \, dx)/(x^2 + y^2)$. So $d\theta$ is exact there, and its integral over the closed loop $B$ is $0$ by part 2.
:::

::: solution exr:dfm-sphere-stereo
1. At the north pole, $\omega = dx \wedge dy$ on the $(x, y)$-plane, and $d\psi_S$ at $0$ is $2$ times the identity onto that plane. So $\psi_S^*\omega = 4 \, dw_1 \wedge dw_2$ at $0$.
2. The transition $\tau(u) = u/\lvert u \rvert^2$ is its own inverse, and $\psi_S = \psi_N \circ \tau$ off $0$. Its Jacobian $(I - 2\hat{u}\hat{u}^T)/\lvert u \rvert^2$ has the eigenvalues $-\lvert u \rvert^{-2}$ and $\lvert u \rvert^{-2}$, so $\det D\tau(u) = -\lvert u \rvert^{-4}$. By @prop:dfm-top-pullback and @eq:dfm-area-stereo,
$$ \psi_S^*\omega = \tau^*\psi_N^*\omega = \frac{-4}{(1 + \lvert w \rvert^{-2})^2} \cdot \big( -\lvert w \rvert^{-4} \big) \, dw_1 \wedge dw_2 = \frac{4}{(1 + \lvert w \rvert^2)^2} \, dw_1 \wedge dw_2 . $$
At $w = 0$ part 1 gives the same value.
3. The transition $\tau$ has a negative Jacobian determinant, so the two charts turn the plane in opposite senses relative to $\omega$. Chapter 9 calls this a pair of charts of opposite orientation.
:::

::: solution exr:dfm-cartan-functions
1. $i_X f = 0$, so the right side is $i_X(df) = Xf = \mathcal{L}_X f$. For $df$, the right side is $d(i_X df) + i_X(d \, df) = d(Xf)$, which is $\mathcal{L}_X df$ by rule 3.
2. $i_X(x \, dy) = x^2$ and $d(x \, dy) = dx \wedge dy$, with $i_X(dx \wedge dy) = -y \, dy - x \, dx$. So $\mathcal{L}_X(x \, dy) = 2x \, dx - x \, dx - y \, dy = x \, dx - y \, dy$. @eq:dfm-lie-coordinates gives $(Xx) \, dy + x \, dX^y = -y \, dy + x \, dx$, the same.
3. $\mathcal{L}_X(dx \wedge dy) = d(-x \, dx - y \, dy) = 0$. The rotations of the plane keep the area.
:::

::: solution exr:dfm-pendulum
1. $dH = \sin q \, dq + p \, dp$, and @eq:dfm-hamilton-equations gives $X_H = p \, \partial_q - \sin q \, \partial_p$. Then $X_H H = p \sin q - \sin q \, p = 0$.
2. On the curve, $\sin(q/2) = k \sin s$, so $\cos q = 1 - 2k^2 \sin^2 s$ and $\frac12 p^2 = 2k^2 \cos^2 s$. Then $H = 2k^2 - 1$. On $p = \pm 2\cos(q/2)$, $\frac12 p^2 = 2\cos^2(q/2) = 1 + \cos q$, so $H = 1$.
3. $X_H = 0$ where $p = 0$ and $\sin q = 0$: the bottom $q = 0$ with $H = -1$, the minimum of $H$, and the top $q = \pi$ with $H = 1$, which lies on the separatrix.
4. $X_H = -z \, \partial_y + y \, \partial_z$, the rotation about the $x$-axis, as in @chk:dfm-symplectic.
:::

::: solution exr:dfm-torus-forms
1. $F^*d\theta = 2 \, d\theta + d\varphi$ and $F^*d\varphi = d\theta + d\varphi$. So $F^*(d\theta \wedge d\varphi) = (2 \, d\theta + d\varphi) \wedge (d\theta + d\varphi) = 2 \, d\theta \wedge d\varphi + d\varphi \wedge d\theta = d\theta \wedge d\varphi$.
2. The integral of $a \, d\theta + b \, d\varphi$ over the circle $\varphi = 0$ is $2\pi a$, and over $\theta = 0$ it is $2\pi b$. An exact form has the integral $0$ over each closed curve, so $a = b = 0$.
3. $F^*d\theta = 2 \, d\theta + d\varphi$ is not exact by part 2. The matrix $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ has the determinant $1$, and its inverse $\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$ has integer entries. So $F$ is a diffeomorphism, and part 1 shows that it keeps $d\theta \wedge d\varphi$.
:::

::: solution exr:dfm-prove-d
1. Let $\tau = \tilde\varphi \circ \varphi^{-1}$ on $\varphi(U \cap \tilde U)$. Then $(\varphi^{-1})^*\omega = \tau^*(\tilde\varphi^{-1})^*\omega$, and @thm:pullback-commutes-d gives $d\big( (\varphi^{-1})^*\omega \big) = \tau^* d\big( (\tilde\varphi^{-1})^*\omega \big)$. Apply $\varphi^*$, and use $\varphi^* \tau^* = (\tau \circ \varphi)^* = \tilde\varphi^*$. This gives $d_\varphi \omega = d_{\tilde\varphi} \omega$. So the local operators agree on overlaps and define $d$ on $M$.
2. Replace $Y$ by $fY$. Then $X(\omega(fY)) = (Xf) \, \omega(Y) + f \, X(\omega(Y))$ and $fY(\omega(X)) = f \, Y(\omega(X))$. Also $[X, fY] = (Xf) \, Y + f \, [X, Y]$. The terms with $Xf$ cancel, and the rest is $f$ times the right side.
3. By antisymmetry the right side is also $C^\infty(M)$-linear in $X$. If $Y_p = 0$, write $Y = \sum_i Y^i \partial_i$ near $p$ with $Y^i(p) = 0$, and multiply by a bump function that is $1$ near $p$. Linearity over functions then shows that the value at $p$ is $0$. So the value at $p$ depends only on $X_p$ and $Y_p$, and it is an alternating bilinear map of them, a $2$-form.
:::

::: solution exr:dfm-prove-cartan
1. $\mathcal{L}_X(f \, dg) = (Xf) \, dg + f \, d(Xg)$. On the other side, $d(i_X(f \, dg)) = d(f \, Xg) = (Xg) \, df + f \, d(Xg)$, and $i_X(df \wedge dg) = (Xf) \, dg - (Xg) \, df$. The sum is $(Xf) \, dg + f \, d(Xg)$.
2. Let $D = \mathcal{L}_X i_Y - i_Y \mathcal{L}_X$. Since $\mathcal{L}_X$ is a derivation and $i_Y$ an antiderivation of degree $-1$, $D$ is an antiderivation of degree $-1$. On a function, $D f = 0 - i_Y(Xf) = 0$. On $df$, $D(df) = X(Yf) - i_Y d(Xf) = X(Yf) - Y(Xf) = [X, Y] f = i_{[X, Y]} df$. An antiderivation of degree $-1$ that is $0$ on functions is linear over functions, so in a chart it is fixed by its values on the $dx^i$. Both sides agree there.
3. $\mathcal{L}_X \mathcal{L}_Y - \mathcal{L}_Y \mathcal{L}_X$ is a local derivation of degree $0$ that commutes with $d$. On functions it is $X(Yf) - Y(Xf) = [X, Y] f$. By the argument in the proof of @thm:dfm-cartan, it equals $\mathcal{L}_{[X, Y]}$.
:::

::: solution exr:dfm-gauge
1. $d(\vec{A} \cdot dx)$ has the space part $\Phi_{\operatorname{curl} \vec{A}}$ and the time part $\sum_i \partial_t A_i \, dt \wedge dx^i = -(\partial_t \vec{A} \cdot dx) \wedge dt$. Also $d(-\phi \, dt) = -(\nabla\phi \cdot dx) \wedge dt$. Compare with @eq:dfm-maxwell-form: $B = \operatorname{curl} \vec{A}$ and $E = -\nabla\phi - \partial_t \vec{A}$.
2. $dF = d(dA) = 0$, so by @prop:dfm-maxwell $\operatorname{div} B = 0$ and $\operatorname{curl} E + \partial_t B = 0$. Directly, these are $\operatorname{div} \operatorname{curl} \vec{A} = 0$ and $-\operatorname{curl} \operatorname{grad} \phi - \partial_t \operatorname{curl} \vec{A} + \partial_t \operatorname{curl} \vec{A} = 0$.
3. $d(A + df) = dA$. The change is $\phi \mapsto \phi - \partial_t f$ and $\vec{A} \mapsto \vec{A} + \nabla f$.
4. $F = 2 \, dx \wedge dy + dz \wedge dt$, and $A = -y \, dx + x \, dy + z \, dt$ has $dA = F$. So $\phi = -z$ and $\vec{A} = (-y, x, 0)$. Check: $-\nabla\phi = (0, 0, 1)$ and $\operatorname{curl}(-y, x, 0) = (0, 0, 2)$.
:::

::: solution exr:dfm-canonical-nondegenerate
1. A covector is $\xi = \sum_i p_i \, dq^i = \sum_j \big( \sum_i p_i \, \partial q^i/\partial \tilde{q}^j \big) d\tilde{q}^j$, which gives $\tilde{p}_j$. On $T^*M$, $d\tilde{q}^j = \sum_l (\partial \tilde{q}^j / \partial q^l) \, dq^l$. So $\sum_j \tilde{p}_j \, d\tilde{q}^j = \sum_{i, l} p_i \big( \sum_j \frac{\partial q^i}{\partial \tilde{q}^j} \frac{\partial \tilde{q}^j}{\partial q^l} \big) dq^l = \sum_i p_i \, dq^i$, since the two Jacobian matrices are inverse.
2. Suppose $\omega(v, \cdot) = 0$ for some $v \ne 0$, and extend $v = e_1$ to a basis $e_1, \dots, e_{2n}$. By @eq:dfm-wedge, $\omega^n(e_1, \dots, e_{2n})$ is a sum of products of $n$ values $\omega(e_a, e_b)$ over the pairs of a partition of the indices. Each product contains a value $\pm\omega(e_1, e_b) = 0$. So $\omega^n = 0$ on a basis, and $\omega^n = 0$.
3. By @eq:dfm-canonical, $\omega^n$ is $\pm n!$ times a basis $2n$-form, which is not $0$. By part 2, $\omega$ is nondegenerate at each point.
:::

::: solution exr:dfm-cartan1899
1. $d\alpha = df \wedge dg$, so $\alpha \wedge d\alpha = f \, dg \wedge df \wedge dg = 0$.
2. $d\alpha = -dp \wedge dx = dx \wedge dp$, and $\alpha \wedge d\alpha = dz \wedge dx \wedge dp - p \, dx \wedge dx \wedge dp = dz \wedge dx \wedge dp$, which is not $0$ at any point. By part 1, $\alpha$ is not $f \, dg$ on any open set.
3. $g_1 = z$, $f = -p$ and $g_2 = x$. So $\alpha$ needs three functions, the most for a $1$-form on $\mathbb{R}^3$.
4. Cartan writes $\omega'$ for the derived expression of a Pfaffian expression $\omega$, built from the differentials of its coefficients. It is our $d\omega$.
:::

::: solution exr:dfm-maxwell1865
1. $\operatorname{div} B = \partial_y \cos(z - t) = 0$. $\operatorname{curl} E = (0, -\sin(z - t), 0)$ and $\partial_t B = (0, \sin(z - t), 0)$, so $\operatorname{curl} E + \partial_t B = 0$ and $dF = 0$ by @eq:dfm-maxwell-df. For ${\star}F$, replace $E$ by $-B$ and $B$ by $E$: $\operatorname{div} E = 0$, and $\operatorname{curl} B = (\sin(z - t), 0, 0) = \partial_t E$. So $d{\star}F = 0$.
2. With $\rho = 0$, $\operatorname{curl} \operatorname{curl} E = \nabla(\operatorname{div} E) - \Delta E = -\Delta E$. With $J = 0$, $\operatorname{curl} \operatorname{curl} E = -\partial_t \operatorname{curl} B = -\partial_t^2 E$. So $\partial_t^2 E = \Delta E$, a wave of speed $1$ in our units.
3. Maxwell compares the ratio of the electric units of Weber and Kohlrausch, $v = 310{,}740{,}000$ metres per second, with the speeds of light found by Fizeau, $314{,}858{,}000$, by Foucault, $298{,}000{,}000$, and from the aberration of stars, $308{,}000{,}000$.
:::

::: solution exr:dfm-compute
1. The program prints `(x2) dx1^dx3 + (x1) dx2^dx3 + (-2*x4) dx1^dx4` and `0`. By hand, $d(x_1 x_2) \wedge dx_3 = x_2 \, dx_1 \wedge dx_3 + x_1 \, dx_2 \wedge dx_3$, and $d(x_4^2) \wedge dx_1 = 2x_4 \, dx_4 \wedge dx_1 = -2x_4 \, dx_1 \wedge dx_4$.
2. All $200$ forms give $d(dw) = 0$ exactly, since the coefficients are polynomials with integer coefficients and the mixed partial derivatives agree.
3. All $100$ trials give $\mathcal{L}_X w = d(i_X w) + i_X(dw)$, and also $\mathcal{L}_X(dw) = d(\mathcal{L}_X w)$.
4. With $q = (x_1, x_2)$ and $p = (x_3, x_4)$, the package gives $\omega \wedge \omega = -2 \, dx_1 \wedge dx_2 \wedge dx_3 \wedge dx_4$. This is @eq:dfm-canonical for $n = 2$, with $(-1)^1 \, 2! = -2$.
:::

::: solution exr:dfm-lean
The lemma `extDeriv_extDeriv` needs the smoothness of class $C^2$ and the condition `minSmoothness ℝ 2 ≤ 2`, which `simp` proves.

```lean
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {k : ℕ}
    (ω : E → E [⋀^Fin k]→L[ℝ] ℝ) (hω : ContDiff ℝ 2 ω) :
    extDeriv (extDeriv ω) = 0 := by
  exact extDeriv_extDeriv hω (by simp)
```
:::
