---
title: Solutions
---

## Check yourself

::: answer chk:lagm-opening
1. There are $6$ coordinates and one equation, so the dimension is $5$. Take the position of the first point and the unit vector from the first point to the second one. This shows $Q = \mathbb{R}^3 \times S^2$.
2. The gradient $(2x, -2y)$ is $\mathbf{0}$ only at $(0, 0)$. This point lies on $g = 0$, so $0$ is not a regular value, and the answer is no. It does not lie on $g = 1$, so $1$ is a regular value, and the answer is yes.
3. $\partial\mathbf{X}/\partial\theta = \ell(\cos\theta\cos\varphi, \cos\theta\sin\varphi, \sin\theta)$ and $\partial\mathbf{X}/\partial\varphi = \ell(-\sin\theta\sin\varphi, \sin\theta\cos\varphi, 0)$. The dot products with $\mathbf{X}$ are $\ell^2(\cos\theta\sin\theta - \sin\theta\cos\theta) = 0$ and $0$. The gradient of $\lvert\mathbf{x}\rvert^2$ is $2\mathbf{X}$, so both vectors are tangent to the sphere by @eq:lagm-tangent.
:::

::: answer chk:lagm-dalembert
1. The acceleration is tangent to the plane, so $\mathbf{R}$ cancels the normal part of the gravity. Its size is $mg\cos\alpha$.
2. In @eq:lagm-multiplier-system we have $\nabla g_1 = 2\mathbf{x}$ and $D^2g_1 = 2I$, so $(4\ell^2/m)\lambda = -2v^2$ and $\lambda = -mv^2/(2\ell^2)$. Then $\mathbf{R} = 2\lambda\mathbf{x} = -(mv^2/\ell^2)\mathbf{x}$. It points to the center and has the size $mv^2/\ell$.
3. The horizontal vector in the plane, across the slope. The block could move that way, though it does not.
:::

::: answer chk:lagm-equations
1. $L = \frac12 m(r'^2 + r^2\theta'^2) - U(r)$. The equations are $mr'' = mr\theta'^2 - U'(r)$ and $(mr^2\theta')' = 0$. The second one is the conservation of the angular momentum.
2. $\partial L/\partial v^2 = \theta_2' + \theta_1'\cos\Delta$, with the derivative $\theta_2'' + \theta_1''\cos\Delta - \theta_1'(\theta_1' - \theta_2')\sin\Delta$. Also $\partial L/\partial\theta_2 = \theta_1'\theta_2'\sin\Delta - \sin\theta_2$. The products $\theta_1'\theta_2'\sin\Delta$ cancel, and $\theta_2'' + \cos\Delta\,\theta_1'' = \sin\Delta\,\theta_1'^2 - \sin\theta_2$ remains.
3. The constant $m\ell^2\sin^2\theta\,\varphi'$ is $0$, so $\varphi' = 0$ as long as $\sin\theta \ne 0$. The bob swings in a vertical plane like the plane pendulum.
:::

::: answer chk:lagm-tq
1. $T = \frac12\sum g_{ij}v^iv^j$ with $T = \theta_1'^2 + \frac12\theta_2'^2 + \theta_1'\theta_2'\cos\Delta$. So $g_{11} = 2$, $g_{12} = g_{21} = \cos\Delta$ and $g_{22} = 1$. This is the matrix @eq:lagm-double-matrix.
2. $W = 3v^2$ is invertible exactly where $v \ne 0$. Lagrange's equation is $\frac{d}{dt}v^3 = 0$. So $q'^3$ is constant, $q'$ is constant, and the motions are the uniform ones.
3. $x' = e^ss'$ gives $L = \frac12me^{2s}s'^2$. The equation is $(e^{2s}s')' = e^{2s}s'^2$, that is $s'' + s'^2 = 0$. On the other side, $x'' = e^s(s'' + s'^2)$, so $x'' = 0$ says the same.
:::

::: answer chk:lagm-energy
1. $E = v(v + a(q)) - L = \frac12v^2 + U(q)$. The linear term does not appear.
2. $\partial L/\partial t = m\ell\ell'v^2 + mg\ell'\cos q = m\ell'(\ell v^2 + g\cos q)$, since the term with $\ell''$ is $0$. By @eq:lagm-energy-rate, $E$ grows when $\ell'(\ell v^2 + g\cos q) < 0$. The bracket times $m$ is the tension. So $E$ grows when the hand shortens a pendulum whose thread is tight.
3. $E = v^2/\sqrt{1 + v^2} - \sqrt{1 + v^2} = -1/\sqrt{1 + v^2}$. The function $L$ does not depend on $t$, so $E$ is constant, and $\lvert q'\rvert$ is constant. A continuous function with a constant absolute value is constant.
:::

::: answer chk:lagm-rotating
1. The point is $\mathbf{y}(t) = A(t)^{-1}\mathbf{x}_0$. It moves on a circle about the axis with the rate $-\Omega$, so $\mathbf{y}' = -\boldsymbol{\Omega} \times \mathbf{y}$ and $\mathbf{y}'' = \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y})$. The right side of @eq:lagm-frame-equation is $m$ times $2\,\boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y}) - \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{y})$, the same vector. The Coriolis force is twice the centrifugal force and points to the axis.
2. To the east, the right side. With $y_2' > 0$ the first equation of @eq:lagm-foucault has the term $2\Omega\sin\beta\,y_2' > 0$.
3. The plane turns at the rate $\Omega\sin\beta$, so $24/\sin\beta = 48$ hours and $\sin\beta = \frac12$. The latitude is $30$ degrees, north or south.
:::

::: answer chk:lagm-magnetic
1. The path is a helix. In the plane the speed is $3$ and $c = 2$, so the radius is $\frac32$. The charge turns clockwise, seen from above, and a turn takes the time $\pi$. Along $z$ it moves with the speed $1$, so it rises by $\pi$ in each turn.
2. $\operatorname{curl}\mathbf{A}_1 = (0, 0, -\partial(-By)/\partial y) = (0, 0, B)$. The difference is $\mathbf{A}_1 - \mathbf{A} = (-By/2, -Bx/2, 0)$, so $\chi = -Bxy/2$.
3. In the coordinate $\xi = x - ut$ the motion in the plane is a circle, and it must have the radius $0$. So $\xi' = 0$ and $y' = 0$: the velocity in the plane is $(E_0/B, 0)$. Any velocity along $z$ can be added.
:::

::: answer chk:lagm-numerics
1. $2a_1 + ca_2 = (2r_1 - 2cr_2 + 2cr_2 - c^2r_1)/D = r_1$ and $ca_1 + a_2 = (cr_1 - c^2r_2 + 2r_2 - cr_1)/D = r_2$. These are the equations @eq:lagm-double-equations.
2. $P_k = v_k = (q_{k+1} - q_k)/h$ and $G_k = 0$. So $r_1 = (v_1 - v_0)/h = (q_2 - 2q_1 + q_0)/h^2$, the second difference of the points.
3. The distance grows by $6$ powers of ten in the time $20.5$. From $10^{-16}$ to $10^{-2}$ there are $14$ powers, so the time is $20.5 \cdot 14/6 \approx 48$.
:::

## Exercises

::: solution exr:lagm-cart
The bob is at $(x + \ell\sin q, -\ell\cos q)$ with the velocity $(x' + \ell q'\cos q, \ell q'\sin q)$. So
$$ L = \tfrac12(m_0 + m)x'^2 + m\ell x'q'\cos q + \tfrac12m\ell^2q'^2 + mg\ell\cos q . $$
Lagrange's equation for $x$ is $\frac{d}{dt}\bigl( (m_0 + m)x' + m\ell q'\cos q \bigr) = 0$. For $q$, the terms $\pm m\ell x'q'\sin q$ cancel, and after division by $m\ell$ we get $\ell q'' + x''\cos q + g\sin q = 0$. The constant is $(m_0 + m)x' + m\ell q'\cos q$, the horizontal momentum of cart and bob. The energy $T + U$ is constant too, by @thm:lagm-energy.
:::

::: solution exr:lagm-torus
Identify $S^1$ with the unit circle by $\theta \mapsto \mathbf{u}(\theta) = (\sin\theta, -\cos\theta)$. The map is $(\mathbf{u}_1, \mathbf{u}_2) \mapsto (\ell\mathbf{u}_1, \ell\mathbf{u}_1 + \ell\mathbf{u}_2)$. Its image lies in $Q$, since $\lvert\mathbf{x}_1\rvert = \ell$ and $\lvert\mathbf{x}_2 - \mathbf{x}_1\rvert = \ell$. The map $(\mathbf{x}_1, \mathbf{x}_2) \mapsto (\mathbf{x}_1/\ell, (\mathbf{x}_2 - \mathbf{x}_1)/\ell)$ sends $Q$ into $S^1 \times S^1$, and the two maps are inverse to each other.

Both maps are restrictions of linear maps of $\mathbb{R}^4$. The sets $S^1 \times S^1$ and $Q$ are embedded submanifolds of $\mathbb{R}^4$, so both restrictions are smooth.
:::

::: solution exr:lagm-parabola
The velocity is $(x', 2kxx')$, so $L = \frac12m(1 + 4k^2x^2)x'^2 - mgkx^2$. Lagrange's equation is
$$ m(1 + 4k^2x^2)x'' + 8mk^2xx'^2 = 4mk^2xx'^2 - 2mgkx , $$
that is $(1 + 4k^2x^2)x'' + 4k^2xx'^2 + 2gkx = 0$.
:::

::: solution exr:lagm-count
1. The dimension is $3$: the position $(x, y)$ of the center of the rod and the angle $\theta$ of the rod with the $x$-axis.

2. The dimension is $1$: the signed distance $r$ of the bead from a fixed point of the wire. The angle of the wire is a given function of $t$, so it is not a coordinate, and the constraint moves.

3. There are $9$ coordinates and $3$ equations, so the dimension is $6$ when the three points do not lie on a line. The points then form a rigid body, and $Q = \mathbb{R}^3 \times SO(3)$. Coordinates are the position of the center of mass and three coordinates of the rotation. For the rotation we can take the two angles of the normal of the triangle and the angle by which the triangle is turned in its plane.
:::

::: solution exr:lagm-spherical
Put $\varphi' = \kappa/\sin^2\theta$ into @eq:lagm-spherical. Then
$$ \theta'' = \frac{\kappa^2\cos\theta}{\sin^3\theta} - \frac{g}{\ell}\sin\theta = -V'(\theta) , $$
since the derivative of $\frac{\kappa^2}{2\sin^2\theta}$ is $-\kappa^2\cos\theta/\sin^3\theta$. We may divide by $\sin\theta$, since $\kappa \ne 0$ keeps $\sin\theta \ne 0$ along the motion.

For $\theta = \theta_0$ constant the first equation of @eq:lagm-spherical gives $\cos\theta_0\,\varphi'^2 = g/\ell$. So $\varphi' = \pm\sqrt{g/(\ell\cos\theta_0)}$, and this needs $\cos\theta_0 > 0$, that is $\theta_0 < \pi/2$. The reason is that the rod pulls along itself. Its vertical part must carry the weight, so the bob must hang below the fixed point.
:::

::: solution exr:lagm-atwood
Let $y_1, y_2$ be the depths of the masses below the pulley, with $y_1 + y_2 = \ell$. Take $q = y_1$. Then
$$ L = \tfrac12(m_1 + m_2)q'^2 + m_1gq + m_2g(\ell - q) , \qquad q'' = \frac{m_1 - m_2}{m_1 + m_2}\,g . $$
For the tension let $g_1(y_1, y_2) = y_1 + y_2$ with $\nabla g_1 = (1, 1)$ and $D^2g_1 = 0$. The known force is $(m_1g, m_2g)$. The system @eq:lagm-multiplier-system is $\bigl( \frac1{m_1} + \frac1{m_2} \bigr)\lambda = -2g$, so
$$ \lambda = -\frac{2m_1m_2g}{m_1 + m_2} . $$
The force on each mass is $\lambda$ in the direction of the depth, so it points up. The tension is $2m_1m_2g/(m_1 + m_2)$. For equal masses it is $m_1g$.
:::

::: solution exr:lagm-gauge
Let $\Lambda(q, v, t) = \partial f/\partial t + \sum_j(\partial f/\partial q^j)v^j$ be the added term. Then $\partial\Lambda/\partial v^i = \partial f/\partial q^i$, and along a curve
$$ \frac{d}{dt}\frac{\partial\Lambda}{\partial v^i} = \frac{\partial^2f}{\partial t\,\partial q^i} + \sum_j\frac{\partial^2f}{\partial q^j\,\partial q^i}(q^j)' . $$
On the other side,
$$ \frac{\partial\Lambda}{\partial q^i} = \frac{\partial^2f}{\partial q^i\,\partial t} + \sum_j\frac{\partial^2f}{\partial q^i\,\partial q^j}(q^j)' . $$
The mixed partial derivatives of a smooth function do not depend on the order, so the two are equal for every curve. Lagrange's equations are linear in $L$, so $\tilde{L} = L + \Lambda$ has the equations of $L$.
:::

::: solution exr:lagm-hoop
By @eq:lagm-hoop-potential,
$$ V'(q) = \sin q\Bigl( \frac{g}{R} - \Omega^2\cos q \Bigr) , \qquad V''(q) = \frac{g}{R}\cos q - \Omega^2\cos 2q . $$
*The equilibria.* $V'(q) = 0$ when $\sin q = 0$ or $\cos q = g/(R\Omega^2)$. The first gives $0$ and $\pi$. The second has solutions other than $0$ exactly when $\Omega^2 > g/R$, and then they are $\pm q_*$.

*The unstable ones.* $V''(\pi) = -g/R - \Omega^2 < 0$ always, and $V''(0) = g/R - \Omega^2 < 0$ when $\Omega^2 > g/R$. By part 3 of @thm:phpl-energy these equilibria are saddles. A saddle has a positive eigenvalue, so solutions leave it, and it is unstable.

*The stable ones.* Let $p$ be an equilibrium at which $V$ has a strict local minimum. Then $\frac12v^2 + V(q) - V(p)$ is $0$ at $(p, 0)$ and positive at all other points near it, and it is constant along each solution. So it is a Lyapunov function, and $(p, 0)$ is stable by @thm:lyap-stability. It remains to find the strict minima.

At $\pm q_*$, with $C = \cos q_* = g/(R\Omega^2)$,
$$ V''(q_*) = \Omega^2C^2 - \Omega^2(2C^2 - 1) = \Omega^2(1 - C^2) = \Omega^2\sin^2q_* > 0 . $$
So $V$ has a strict minimum there, and the linear equation at $q_*$ has the frequency $\sqrt{V''(q_*)} = \Omega\sin q_*$. At $0$ with $\Omega^2 < g/R$ we have $V''(0) > 0$. When $\Omega^2 = g/R$, $V''(0) = 0$ and the second derivative does not decide. But $\cos q + \frac12\sin^2q = 1 - \frac12(1 - \cos q)^2$, so
$$ V(q) - V(0) = \frac{g}{2R}(1 - \cos q)^2 , $$
which is positive for $0 < \lvert q\rvert \le \pi$. The minimum is strict in this case too.
:::

::: solution exr:lagm-lorentz
Write $\mathbf{x} = (x_1, x_2, x_3)$. Then $\partial L/\partial v_i = mv_i + eA_i$, and along a curve
$$ \frac{d}{dt}\frac{\partial L}{\partial v_i} = mx_i'' + e\frac{\partial A_i}{\partial t} + e\sum_j\frac{\partial A_i}{\partial x_j}x_j' , \qquad \frac{\partial L}{\partial x_i} = e\sum_j\frac{\partial A_j}{\partial x_i}x_j' - e\frac{\partial\phi}{\partial x_i} . $$
So Lagrange's equations are
$$ mx_i'' = e\Bigl( -\frac{\partial\phi}{\partial x_i} - \frac{\partial A_i}{\partial t} \Bigr) + e\sum_jx_j'\Bigl( \frac{\partial A_j}{\partial x_i} - \frac{\partial A_i}{\partial x_j} \Bigr) . $$
The first bracket is the entry $E_i$ of the electric field. For $i = 1$ the sum is
$$ x_2'\Bigl( \frac{\partial A_2}{\partial x_1} - \frac{\partial A_1}{\partial x_2} \Bigr) - x_3'\Bigl( \frac{\partial A_1}{\partial x_3} - \frac{\partial A_3}{\partial x_1} \Bigr) = x_2'B_3 - x_3'B_2 , $$
the first entry of $\mathbf{x}' \times \mathbf{B}$. The other two follow by a cyclic change of the indices.
:::

::: solution exr:lagm-leave-sphere
Let $\alpha$ be the angle from the top, so $\theta = \pi - \alpha$ in @eq:lagm-tension. As long as the point is on the ball, it moves like a spherical pendulum. The energy gives $\lvert\mathbf{x}'\rvert^2 = 2g\ell(1 - \cos\alpha)$. Then
$$ \mathbf{R} = -m\bigl( 2g(1 - \cos\alpha) - g\cos\alpha \bigr)\frac{\mathbf{x}}{\ell} = mg(3\cos\alpha - 2)\frac{\mathbf{x}}{\ell} . $$
The ball can push outward, so the motion on the ball needs $3\cos\alpha \ge 2$. The point leaves the ball at $\cos\alpha = \frac23$, that is $48.19$ degrees from the top. The angle does not depend on $m$, $g$ or $\ell$.
:::

::: solution exr:lagm-coordinate-free
Let $\tilde{v}^j = \sum_k(\partial\tilde{q}^j/\partial q^k)v^k$. Two identities follow. First,
$$ \frac{\partial\tilde{v}^j}{\partial v^i} = \frac{\partial\tilde{q}^j}{\partial q^i} . $$
Second, along a curve
$$ \frac{d}{dt}\frac{\partial\tilde{q}^j}{\partial q^i} = \sum_k\frac{\partial^2\tilde{q}^j}{\partial q^k\,\partial q^i}(q^k)' = \frac{\partial\tilde{v}^j}{\partial q^i} \quad \text{at } v = q' . $$
The chain rule for $L(q, v, t) = \tilde{L}(\tau(q), D\tau(q)v, t)$ gives
$$ \frac{\partial L}{\partial v^i} = \sum_j\frac{\partial\tilde{L}}{\partial\tilde{v}^j}\frac{\partial\tilde{q}^j}{\partial q^i} , \qquad \frac{\partial L}{\partial q^i} = \sum_j\frac{\partial\tilde{L}}{\partial\tilde{q}^j}\frac{\partial\tilde{q}^j}{\partial q^i} + \sum_j\frac{\partial\tilde{L}}{\partial\tilde{v}^j}\frac{\partial\tilde{v}^j}{\partial q^i} . $$
Differentiate the first formula along the curve and use the second identity:
$$ \frac{d}{dt}\frac{\partial L}{\partial v^i} = \sum_j\Bigl( \frac{d}{dt}\frac{\partial\tilde{L}}{\partial\tilde{v}^j} \Bigr)\frac{\partial\tilde{q}^j}{\partial q^i} + \sum_j\frac{\partial\tilde{L}}{\partial\tilde{v}^j}\frac{\partial\tilde{v}^j}{\partial q^i} . $$
Subtract $\partial L/\partial q^i$. The sums with $\partial\tilde{v}^j/\partial q^i$ cancel, and $\sum_j(\partial\tilde{q}^j/\partial q^i)\,\tilde{\mathcal{E}}_j$ remains. This is @eq:lagm-covector. The Jacobian matrix of $\tau$ is invertible, so all $\mathcal{E}_i$ vanish exactly when all $\tilde{\mathcal{E}}_j$ vanish.
:::

::: solution exr:lagm-rolling-disk
1. The allowed velocities are the combinations of
$$ X_1 = \frac{\partial}{\partial\varphi} , \qquad X_2 = r\cos\varphi\frac{\partial}{\partial x} + r\sin\varphi\frac{\partial}{\partial y} + \frac{\partial}{\partial\psi} . $$
The two fields are independent at each point, so $\mathcal{D} = \operatorname{span}(X_1, X_2)$ is a distribution of rank $2$. The bracket is
$$ X_3 = [X_1, X_2] = -r\sin\varphi\frac{\partial}{\partial x} + r\cos\varphi\frac{\partial}{\partial y} . $$
It has no part in $\partial/\partial\psi$ and none in $\partial/\partial\varphi$, so it lies in $\mathcal{D}$ only if it is $0$, and it is never $0$. So $\mathcal{D}$ is not involutive, and by @thm:frb-frobenius it is not integrable.

2. The flows of $X_1$ and $X_2$ are allowed motions: the disk turns on the spot, or it rolls straight ahead. So $X_1f = 0$ and $X_2f = 0$ on $M$. Then $X_3f = X_1(X_2f) - X_2(X_1f) = 0$. In the same way $X_4f = 0$ for
$$ X_4 = [X_1, X_3] = -r\cos\varphi\frac{\partial}{\partial x} - r\sin\varphi\frac{\partial}{\partial y} . $$
At each point $X_1 = \partial/\partial\varphi$ and $X_2 + X_4 = \partial/\partial\psi$, and $X_3, X_4$ span the plane of $\partial/\partial x$ and $\partial/\partial y$. So the four fields span the tangent space, and $df = 0$. The manifold $M$ is connected, so $f$ is constant. The same fields show that no equation $f = c$ with $df \ne 0$ is kept by all allowed motions that start on it. Otherwise $X_1$ and $X_2$ would be tangent to the surface $f = c$, and so would their brackets $X_3$ and $X_4$. But four independent vectors do not fit into its tangent spaces of dimension $3$.
:::

::: solution exr:lagm-foucault
*The equations.* On the ground, with the axes east, north and up, $\boldsymbol{\Omega} = \Omega(0, \cos\beta, \sin\beta)$. The first two entries of $-2\,\boldsymbol{\Omega} \times \mathbf{y}'$ are
$$ 2\Omega\sin\beta\,y_2' - 2\Omega\cos\beta\,y_3' , \qquad -2\Omega\sin\beta\,y_1' . $$
The bob is on a sphere, so its height over the lowest point is about $(y_1^2 + y_2^2)/(2\ell)$. So $y_3'$ is of second order in the small quantities $y_1, y_2, y_1', y_2'$, and we drop it. The tension is $mg$ plus terms of first order. Its horizontal part is $-mg\,y_i/\ell$ plus terms of second order. This gives @eq:lagm-foucault.

*The solution.* Let $\omega = \Omega\sin\beta$ and $z = y_1 + iy_2$. The two equations are $z'' + 2i\omega z' + \nu^2z = 0$. Put $z = e^{-i\omega t}w$. Then $z' = e^{-i\omega t}(w' - i\omega w)$ and $z'' = e^{-i\omega t}(w'' - 2i\omega w' - \omega^2w)$. The terms with $w'$ cancel, and
$$ w'' + \mu^2w = 0 , \qquad \mu = \sqrt{\nu^2 + \omega^2} , \qquad z = e^{-i\omega t}\bigl( c_1e^{i\mu t} + c_2e^{-i\mu t} \bigr) . $$
The factor $e^{-i\omega t}$ turns the plane at the rate $-\omega = -\Omega\sin\beta$. In the plane that turns with it, the bob makes the motion $w$, an ellipse about the origin with the frequency $\mu$. When $w'(0)$ is a real multiple of $w(0)$, the ellipse is a segment, and the bob swings in a plane that turns at the rate $-\Omega\sin\beta$. For a start at rest $w'(0) = i\omega w(0)$, and the ellipse has the half axes $\lvert w(0)\rvert$ and $\lvert w(0)\rvert\,\omega/\mu$. For the Earth $\omega/\mu$ is so small that the ellipse looks like a segment.
:::

::: solution exr:lagm-time-energy
$\partial L/\partial v = e^{\gamma t}v$ and $\partial L/\partial q = -e^{\gamma t}q$, so the equation is $q'' + \gamma q' + q = 0$, a damped oscillator. The energy function is $E = e^{\gamma t}\bigl( \frac12v^2 + \frac12q^2 \bigr)$, and by @thm:lagm-energy $E' = -\partial L/\partial t = -\gamma L$.

Let $E$ be constant along a motion. Then $L = 0$, so $q'^2 = q^2$ at all times. Differentiate: $2q'q'' = 2qq'$, and with the equation $q'(-\gamma q' - 2q) = 0$. If $q \ne 0$ at some time, then $q' = \pm q \ne 0$, so $\gamma q' = -2q$ and $\gamma = 2$. But $\gamma < 2$. So $q = 0$ at all times.

Finally, with $q'' = -\gamma q' - q$,
$$ \frac{d}{dt}\Bigl( \frac{\gamma}{2}e^{\gamma t}qq' \Bigr) = \frac{\gamma}{2}e^{\gamma t}\bigl( \gamma qq' + q'^2 + qq'' \bigr) = \frac{\gamma}{2}e^{\gamma t}(q'^2 - q^2) = \gamma L . $$
So the derivative of $E + \frac{\gamma}{2}e^{\gamma t}qq'$ is $-\gamma L + \gamma L = 0$.
:::

::: solution exr:lagm-lagrange1788
1. The displacements that the constraints allow are the vectors $\mathbf{w} = (\delta\mathbf{x}_1, \dots, \delta\mathbf{x}_N) \in T_{\mathbf{x}}Q$. The dot product of $\mathbb{R}^d$ is the sum of the dot products of the points. So the formula is $(m\mathbf{x}'' - \mathbf{F}) \cdot \mathbf{w} = 0$, which is @eq:lagm-dalembert.

2. The derivatives in $t$ and in $s$ commute, so $(\delta\mathbf{x}_i)' = \delta(\mathbf{x}_i')$. The product rule gives
$$ \frac{d}{dt}\sum_im_i\mathbf{x}_i' \cdot \delta\mathbf{x}_i = \sum_im_i\mathbf{x}_i'' \cdot \delta\mathbf{x}_i + \sum_im_i\mathbf{x}_i' \cdot \delta(\mathbf{x}_i') . $$
The last sum is $\delta\bigl( \frac12\sum_im_i\lvert\mathbf{x}_i'\rvert^2 \bigr) = \delta T$.

3. For the family $q(t, s)$ let $\delta q^k$ be the derivative in $s$. Then $\delta\mathbf{x} = \sum_k(\partial\mathbf{X}/\partial q^k)\,\delta q^k$, and as in the proof of @prop:lagm-lagrange-equations $\sum_im_i\mathbf{x}_i' \cdot \delta\mathbf{x}_i = \sum_k(\partial T/\partial v^k)\,\delta q^k$. Also $\delta T = \sum_k\bigl( (\partial T/\partial q^k)\,\delta q^k + (\partial T/\partial v^k)(\delta q^k)' \bigr)$. So part 2 becomes
$$ \sum_im_i\mathbf{x}_i'' \cdot \delta\mathbf{x}_i = \sum_k\Bigl( \frac{d}{dt}\frac{\partial T}{\partial v^k} - \frac{\partial T}{\partial q^k} \Bigr)\delta q^k . $$
The forces give $\sum_i\mathbf{F}_i \cdot \delta\mathbf{x}_i = -\delta U = -\sum_k(\partial U/\partial q^k)\,\delta q^k$. The formula of Lagrange says that the two sides are equal for all $\delta q$. The numbers $\delta q^k$ are free at each time, so for each $k$
$$ \frac{d}{dt}\frac{\partial T}{\partial v^k} - \frac{\partial T}{\partial q^k} + \frac{\partial U}{\partial q^k} = 0 . $$
With $L = T - U$ and $\partial U/\partial v^k = 0$ these are Lagrange's equations.
:::

::: solution exr:lagm-cycloid
1. The velocity is $a s'(1 + \cos s, \sin s)$, with the square of the length $2a^2(1 + \cos s)s'^2 = 4a^2\cos^2(s/2)\,s'^2$. This is $\sigma'^2$ for $\sigma = 4a\sin(s/2)$. The height is $y = 2a\sin^2(s/2) = \sigma^2/(8a)$. So
$$ L = \tfrac12m\sigma'^2 - \frac{mg}{8a}\sigma^2 , \qquad \sigma'' = -\frac{g}{4a}\sigma . $$
This is a harmonic oscillator, and every motion with $\lvert\sigma\rvert < 4a$ has the period $2\pi\sqrt{4a/g} = 4\pi\sqrt{a/g}$.

2. Take the right cheek $C(u) = \bigl( a(u - \sin u), a(3 + \cos u) \bigr)$. It starts at the cusp $C(0) = (0, 4a)$, and
$$ C'(u) = a(1 - \cos u, -\sin u) = 2a\sin(u/2)\bigl( \sin(u/2), -\cos(u/2) \bigr) . $$
The length from the cusp to $C(u)$ is $\int_0^u2a\sin(r/2)\,dr = 4a(1 - \cos(u/2))$. So the free part of the thread has the length $4a\cos(u/2)$, along the unit tangent $\bigl( \sin(u/2), -\cos(u/2) \bigr)$. The bob is at
$$ \begin{aligned} x &= a(u - \sin u) + 4a\cos(u/2)\sin(u/2) = a(u + \sin u) , \\ y &= a(3 + \cos u) - 4a\cos^2(u/2) = a(1 - \cos u) . \end{aligned} $$
This is the cycloid with $s = u$. The other cheek gives $s = -u$ by reflection. The bob moves in the direction $\bigl( \cos(u/2), \sin(u/2) \bigr)$, orthogonal to the free thread, so the pull of the thread is an ideal constraint force. The motion is the one of part 1.
:::

::: solution exr:lagm-compute
Run both starts with the same step, and stop when the length of the difference of $(\theta_1, \theta_2)$ is more than $10^{-2}$. The function `SeparationTime` of the package does this. The times are

| step $h$ | $0.01$ | $0.005$ | $0.001$ |
| --- | --- | --- | --- |
| from $(2.5, 2)$ | $20.55$ | $20.545$ | $20.542$ |
| from $(1, 1)$ | more than $40$ | more than $40$ | more than $40$ |

The three times of the first row agree to $0.01$, so the time does not come from the step. From $(1, 1)$ the energy is lower and the distance grows slowly. It does not reach $10^{-2}$ up to $t = 40$.
:::

::: solution exr:lagm-lean
The derivative of $v^2/2$ comes from the power rule, and the one of $U(x)$ from the chain rule. The last step adds $v \cdot (-U'(x)) + U'(x)\,v = 0$.

```lean
example (U U' x v : ℝ → ℝ) (hU : ∀ q, HasDerivAt U (U' q) q)
    (hx : ∀ t, HasDerivAt x (v t) t) (hv : ∀ t, HasDerivAt v (-U' (x t)) t) (t : ℝ) :
    HasDerivAt (fun s => v s ^ 2 / 2 + U (x s)) 0 t := by
  have hT := ((hv t).pow 2).div_const 2
  have hP := (hU (x t)).comp t (hx t)
  refine (hT.add hP).congr_deriv ?_
  push_cast
  ring
```
:::
