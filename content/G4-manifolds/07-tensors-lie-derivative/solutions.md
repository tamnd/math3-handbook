---
title: Solutions
---

## Check yourself

::: answer chk:tlie-covectors
1. $F^*(x \, dy) = (s + t) \, d(st) = (s + t)(t \, ds + s \, dt)$. So the components are $(s + t)t$ and $(s + t)s$.
2. $\int_c x \, dy = \int_0^{2\pi} \cos t \cdot \cos t \, dt = \pi$. A differential $df$ has the integral $0$ along each closed curve, by rule 2. So $x \, dy$ is not a differential there.
3. Yes. $\partial(2xy)/\partial y = 2x = \partial(x^2)/\partial x$, so @eq:tlie-closed holds, and indeed $\omega = d(x^2 y)$.
:::

::: answer chk:tlie-tensor-bundles
1. $\dim T^3(V^*) = 2^3 = 8$. The symmetric $2$-tensors on $\mathbb{R}^3$ have the dimension $3 \cdot 4/2 = 6$.
2. No: $(dx \otimes dy)(\partial_x, \partial_y) = 1$ and $(dx \otimes dy)(\partial_y, \partial_x) = 0$. By @eq:tlie-symmetric-product, $dx \otimes dy = dx \, dy + \frac12 (dx \otimes dy - dy \otimes dx)$.
3. $c^* dx = -\sin s \, ds$ and $c^* dy = \cos s \, ds$. So $c^*(dx^2 + dy^2) = (\sin^2 s + \cos^2 s) \, ds^2 = ds^2$, and $c^*(x \, dx + y \, dy) = (-\cos s \sin s + \sin s \cos s) \, ds = 0$.
:::

::: answer chk:tlie-metrics
1. The first is $(du + dv)^2$, and $g(\partial_u - \partial_v, \partial_u - \partial_v) = 0$. So it is not positive definite, and not a metric. The second has the matrix $\begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, with the determinant $3/4 > 0$ and the entry $1 > 0$. It is a metric.
2. $\psi(x, y) = (x, y, x^2 + y^2)$ has $\psi_x = (1, 0, 2x)$ and $\psi_y = (0, 1, 2y)$. So $g = (1 + 4x^2) \, dx^2 + 8xy \, dx \, dy + (1 + 4y^2) \, dy^2$.
3. The length is $\int_0^1 2/(1 + t^2) \, dt = 2\arctan 1 = \pi/2$. The curve $\varphi_N^{-1}(t, 0) = (2t/(1 + t^2), 0, (t^2 - 1)/(t^2 + 1))$ runs along a meridian from the south pole to the equator, a quarter of a great circle.
:::

::: answer chk:tlie-gradient
1. $(\partial_x)^\flat = 4 \, dx$ and $(dx)^\sharp = \frac14 \partial_x$. The inverse matrix is $\operatorname{diag}(\frac14, 1)$, so $\operatorname{grad}(x + y) = \frac14 \partial_x + \partial_y$.
2. $\operatorname{grad} h = \mathbf{e}_3 - 0.8 \, p = (-0.48, 0, 0.36)$. Its dot product with $p$ is $-0.288 + 0.288 = 0$, so it is tangent.
3. $df = -\sin v \, dv$ and $g^{vv} = 1/b^2$, so $\operatorname{grad} f = -(\sin v/b^2) \, \partial_v$.
:::

::: answer chk:tlie-lie-derivative
1. $\theta_t^* f = (e^t x)^2 = e^{2t} x^2$, with the derivative $2x^2$ at $t = 0$. Also $Xf = x \cdot 2x = 2x^2$.
2. $\theta_t^* dx = d(x) = dx$ and $\theta_t^* dy = d(y + tx) = dy + t \, dx$. So $\mathcal{L}_X dx = 0$ and $\mathcal{L}_X dy = dx$.
3. The flow is $\theta_t(\mathbf{x}) = e^t \mathbf{x}$. Then $\theta_t^*(dx^2 + dy^2) = e^{2t}(dx^2 + dy^2)$, and $\mathcal{L}_S(dx^2 + dy^2) = 2(dx^2 + dy^2)$.
:::

::: answer chk:tlie-formulas
1. $Xx = -y$ and $Xy = x$. By the product rule and @prop:tlie-lie-d, $\mathcal{L}_X(x \, dy) = (Xx) \, dy + x \, d(Xy) = -y \, dy + x \, dx$.
2. $\mathcal{L}_X(df) = d(Xf) = d0 = 0$. The converse is false: for $X = \partial_x$ and $f = x$, $\mathcal{L}_X dx = d(1) = 0$ but $Xf = 1$. In general $\mathcal{L}_X df = 0$ says that $Xf$ is locally constant.
3. Here $X^1 = x$ and $X^2 = 0$, and $\bar{g}$ has constant components. @eq:tlie-lie-2-tensor gives $(\mathcal{L}_X \bar{g})_{ij} = \partial_i X^j + \partial_j X^i$, so $\mathcal{L}_X \bar{g} = 2 \, dx^2$. This is not $0$, so the flow $(x, y) \mapsto (e^t x, y)$ is not made of isometries, by @thm:tlie-invariance. It stretches the $x$-direction.
:::

::: answer chk:tlie-killing
1. $\partial_x$ and $-y \, \partial_x + x \, \partial_y$ are Killing fields: their matrices $DX$ are $0$ and $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, both antisymmetric. For $x \, \partial_x$, $\mathcal{L}_X \bar{g} = 2 \, dx^2$. For $y \, \partial_x + x \, \partial_y$ the matrix $DX$ is symmetric, and $\mathcal{L}_X \bar{g} = 2(dx \otimes dy + dy \otimes dx)$.
2. By @thm:tlie-killing-sphere a Killing field is $V_{\mathbf{a}}$, and $V_{\mathbf{a}}(\mathbf{e}_3) = \mathbf{a} \times \mathbf{e}_3 = \mathbf{0}$ exactly when $\mathbf{a}$ is a multiple of $\mathbf{e}_3$. So they are the fields $c \, L_z$.
3. $4 \cdot 5/2 = 10$: $6$ rotations and $4$ translations, by @prop:tlie-killing-plane.
:::

## Exercises

::: solution exr:tlie-dtheta-components
With $dx = \cos t \, dr - r\sin t \, dt$ and $dy = \sin t \, dr + r\cos t \, dt$,
$$ x \, dy - y \, dx = r\cos t \, (\sin t \, dr + r\cos t \, dt) - r\sin t \, (\cos t \, dr - r\sin t \, dt) = r^2 \, dt . $$
So the components are $0$ and $r^2$. For the rotation field, $\eta(X) = x \cdot x - y \cdot (-y) = x^2 + y^2$. For the scaling field, $\eta(S) = x \cdot y - y \cdot x = 0$. The test @eq:tlie-closed fails, since $\partial(-y)/\partial y = -1$ and $\partial x/\partial x = 1$. So $\eta$ is not a differential on any open set. Note that $\eta/(x^2 + y^2)$ is the angle form $\omega$.
:::

::: solution exr:tlie-equator-length
The curve $c$ has the speed $|c'| = 1$ and $D = 2$, so its length is $\int_0^{2\pi} 2 \cdot 1/2 \, dt = 2\pi$. Points with $u^2 + v^2 = 1$ have $z = 1 - 2/D = 0$, so $c$ runs once around the equator. For $c_\rho$, the speed is $\rho$ and $D = 1 + \rho^2$, so the length is $4\pi\rho/(1 + \rho^2)$. Its derivative in $\rho$ is $4\pi(1 - \rho^2)/(1 + \rho^2)^2$, so the largest length $2\pi$ is at $\rho = 1$, on the equator.
:::

::: solution exr:tlie-lie-function
The flow is $\theta_t(x, y) = (e^t x, e^{2t} y)$. Then $\theta_t^* f = (e^t x)^2 e^{2t} y = e^{4t} x^2 y$, with the derivative $4x^2 y$ at $t = 0$. Also $Xf = x \cdot 2xy + 2y \cdot x^2 = 4x^2 y$. Next, $\theta_t^* dx = e^t \, dx$ and $\theta_t^* dy = e^{2t} \, dy$. So $\theta_t^*(dx \otimes dy) = e^{3t} \, dx \otimes dy$, and $\mathcal{L}_X(dx \otimes dy) = 3 \, dx \otimes dy$.
:::

::: solution exr:tlie-polar-metric
1. The matrix is $\operatorname{diag}(1, r^2)$. So $(\partial_r)^\flat = dr$, $(\partial_t)^\flat = r^2 \, dt$, $(dr)^\sharp = \partial_r$ and $(dt)^\sharp = r^{-2} \, \partial_t$.
2. $df = f_r \, dr + f_t \, dt$, and the inverse matrix is $\operatorname{diag}(1, r^{-2})$. So $\operatorname{grad} f = f_r \, \partial_r + r^{-2} f_t \, \partial_t$.
3. $\operatorname{grad} t = r^{-2} \, \partial_t$. In Cartesian coordinates $\partial_t = -y \, \partial_x + x \, \partial_y$, so $\operatorname{grad} t = (-y \, \partial_x + x \, \partial_y)/(x^2 + y^2)$. This is the Euclidean gradient of the angle. Its length is $1/r$.
:::

::: solution exr:tlie-round-stereo
1. Let $\sigma(x, y, z) = (x, y, -z)$. It is orthogonal, so it is an isometry of the round metric by @ex:tlie-sphere-isometries. Also $\varphi_N(\sigma(x, y, z)) = (x, y)/(1 + z) = \varphi_S(x, y, z)$. So $\varphi_S^{-1} = \sigma \circ \varphi_N^{-1}$, and $(\varphi_S^{-1})^* g = (\varphi_N^{-1})^* \sigma^* g = (\varphi_N^{-1})^* g$. This is @eq:tlie-round-metric in the coordinates $\mathbf{w}$.
2. Let $\mathbf{w} = \mathbf{u}/|\mathbf{u}|^2$. Its matrix of partial derivatives is $J = |\mathbf{u}|^{-2} (I - 2\mathbf{u}\mathbf{u}^{\mathsf T}/|\mathbf{u}|^2)$. The matrix in the brackets is a reflection, so $J^{\mathsf T} J = |\mathbf{u}|^{-4} I$. The metric in $\mathbf{w}$ has the matrix $4(1 + |\mathbf{w}|^2)^{-2} I$, and $1 + |\mathbf{w}|^2 = (1 + |\mathbf{u}|^2)/|\mathbf{u}|^2$. So @eq:tlie-change-of-components gives
$$ J^{\mathsf T} \, \frac{4 |\mathbf{u}|^4}{(1 + |\mathbf{u}|^2)^2} \, J = \frac{4}{(1 + |\mathbf{u}|^2)^2} \, I , $$
the matrix of the round metric in the north chart. The two charts give the same metric on the overlap, as they must.
:::

::: solution exr:tlie-torus-metric
1. $\mathbf{x}_u = (-(a + b\cos v)\sin u, (a + b\cos v)\cos u, 0)$ and $\mathbf{x}_v = (-b\sin v\cos u, -b\sin v\sin u, b\cos v)$. So $g_{uu} = (a + b\cos v)^2$, $g_{uv} = 0$ and $g_{vv} = b^2$, by @eq:tlie-induced-components.
2. $\sqrt{\det(g_{ij})} = b(a + b\cos v)$, and $\int_0^{2\pi}\int_0^{2\pi} b(a + b\cos v) \, du \, dv = 2\pi \cdot b \cdot 2\pi a = 4\pi^2 ab$.
3. The circle $v = v_0$ has the speed $a + b\cos v_0$ in $u$, so the length $2\pi(a + b\cos v_0)$. This is $2\pi(a + b)$ outside and $2\pi(a - b)$ inside. The circles $u = \text{const}$ have the speed $b$ and the length $2\pi b$.
:::

::: solution exr:tlie-angle-closed
1. The field $T = -y \, \partial_x + x \, \partial_y$ is tangent to $S^1$ and has $(\iota^*\omega)(T) = 1$. Each tangent space of $S^1$ has the dimension $1$, so $\eta = h \, \iota^*\omega$ with $h = \eta(T)$. This $h$ is smooth.
2. Put $\tilde{h}(t) = h(c(t))$, a smooth function with the period $2\pi$. As $(\iota^*\omega)(c'(t)) = 1$, $\int_c \eta = \int_0^{2\pi} \tilde{h}(t) \, dt$. Let $F(t) = \int_0^t (\tilde{h}(s) - k) \, ds$. Then $F(2\pi) = 0$ by the choice of $k$, so $F$ has the period $2\pi$. So $f(c(t)) = F(t)$ defines a function on $S^1$, smooth because $t$ is a coordinate on each arc shorter than the circle. On $c$, $\frac{d}{dt} f(c(t)) = \tilde{h}(t) - k$, which is $(\eta - k \, \iota^*\omega)(c'(t))$. So $df = \eta - k \, \iota^*\omega$.
3. If $\eta = df$, then $\int_c \eta = f(c(2\pi)) - f(c(0)) = 0$. Conversely, if the integral is $0$, then $k = 0$ and $\eta = df$ by item 2.
:::

::: solution exr:tlie-bracket-translation
1. The differential of $\theta_{-t}$ is the identity, so $(\theta_t^* Y)(\mathbf{x}) = Y(\mathbf{x} + t\mathbf{e}_1)$. The derivative at $t = 0$ is $\partial Y/\partial x$. Also $DX = 0$, so $[X, Y] = DY \cdot \mathbf{e}_1 = \partial Y/\partial x$.
2. The flow is the rotation $R_t$ by the angle $t$. Then $(\theta_t^* Y)(\mathbf{x}) = R_{-t} \mathbf{e}_1 = (\cos t, -\sin t)$, so $\theta_t^* Y = \cos t \, \partial_x - \sin t \, \partial_y$ at each point. The derivative at $t = 0$ is $-\partial_y$. By the formula, $[X, Y] = DY \cdot X - DX \cdot Y = -DX \, \mathbf{e}_1 = -(0, 1)$, so $[X, Y] = -\partial_y$ as well.
:::

::: solution exr:tlie-sphere-gradient
In the chart, $h = 1 - 2/D$ with $D = 1 + u^2 + v^2$. So $dh = (4u/D^2) \, du + (4v/D^2) \, dv$. The inverse matrix of the round metric is $(D^2/4) I$, so @eq:tlie-gradient-coordinates gives $\operatorname{grad} h = u \, \partial_u + v \, \partial_v$. At the south pole, $u = v = 0$, and the gradient is $0$. This agrees with @eq:tlie-gradient-height, since $\mathbf{e}_3 - (-1)(-\mathbf{e}_3) = \mathbf{0}$.
:::

::: solution exr:tlie-metric-exists
1. By @thm:pou-whitney there is an embedding $F \colon M \to \mathbb{R}^{2n+1}$. An embedding is an immersion, so $F^*\bar{g}$ is a Riemannian metric, by @prop:tlie-induced-metric.
2. $s g_1 + t g_2$ is a smooth symmetric $2$-tensor field. For $v \ne 0$, $s g_1(v, v) + t g_2(v, v) > 0$, because both terms are $\ge 0$ and one of them is $> 0$.
3. Yes: a sum of two values $\ge 0$ is $\ge 0$. No: $dx^2 - dy^2$ and $dy^2 - dx^2$ on $\mathbb{R}^2$ are nondegenerate, and their sum is $0$. This is why the partitions of unity of @thm:tlie-metric-exists work for metrics, and why they do not give metrics of other signatures.
:::

::: solution exr:tlie-sphere-distance
1. Let $\alpha = \arccos(\mathbf{p} \cdot \mathbf{q})$. If $\mathbf{q} \ne \pm\mathbf{p}$, let $\mathbf{e}$ be the unit vector in the direction of $\mathbf{q} - (\mathbf{p} \cdot \mathbf{q})\mathbf{p}$. The curve $\gamma(s) = \cos s \, \mathbf{p} + \sin s \, \mathbf{e}$, $0 \le s \le \alpha$, has the speed $1$ and ends at $\mathbf{q}$. If $\mathbf{q} = -\mathbf{p}$, take any half great circle. If $\mathbf{q} = \mathbf{p}$, there is nothing to prove.
2. $F(\mathbf{x}) = \arccos(\mathbf{p} \cdot \mathbf{x})$ has $\nabla F = -\mathbf{p}/\sqrt{1 - (\mathbf{p} \cdot \mathbf{x})^2}$ where $|\mathbf{p} \cdot \mathbf{x}| < 1$. By @prop:tlie-gradient-height, $\operatorname{grad} f$ is the projection, $-(\mathbf{p} - (\mathbf{p} \cdot \mathbf{x})\mathbf{x})/\sqrt{1 - (\mathbf{p} \cdot \mathbf{x})^2}$. For $|\mathbf{x}| = 1$ the numerator has the length $\sqrt{1 - (\mathbf{p} \cdot \mathbf{x})^2}$, so the length is $1$.
3. The function $f$ is continuous on $S^2$, with $f(\mathbf{p}) = 0$ and $f(-\mathbf{p}) = \pi$. Let $s$ be the last time with $\gamma(s) = \mathbf{p}$. Let $r$ be the first time after $s$ with $\gamma(r) = -\mathbf{p}$, or $r = b$ if there is none. On $(s, r)$ the curve avoids $\pm\mathbf{p}$, and $|(f \circ \gamma)'| = |\langle \operatorname{grad} f, \gamma' \rangle_g| \le \lvert \gamma' \rvert_g$. Integrate over $[s + \varepsilon, r - \varepsilon]$ and let $\varepsilon \to 0$: $f(\gamma(r)) \le L_g(\gamma)$. If $\gamma(r) = -\mathbf{p}$, then $f(\gamma(r)) = \pi \ge f(\mathbf{q})$. Otherwise $\gamma(r) = \mathbf{q}$. In both cases $L_g(\gamma) \ge \arccos(\mathbf{p} \cdot \mathbf{q})$.
:::

::: solution exr:tlie-killing-stereo
1. The rows of $DX$ are the derivatives of $X^1 = uv$ and $X^2 = \frac12(1 - u^2 + v^2)$, which are $(v, u)$ and $(-u, v)$. Next, $\partial_u \lambda = -16u/D^3$ and $\partial_v \lambda = -16v/D^3$. So $X\lambda = -16(u^2 v + \frac12 v(1 - u^2 + v^2))/D^3 = -8v(1 + u^2 + v^2)/D^3 = -8v/D^2$.
2. With $g_{ij} = \lambda \delta_{ij}$, the first term of @eq:tlie-killing-equation is $(X\lambda)\delta_{ij}$. The other two are $\lambda \, \partial_i X^j$ and $\lambda \, \partial_j X^i$.
3. $DX + DX^{\mathsf T} = 2v \, I$. So the left side is $(-8v/D^2 + (4/D^2) \cdot 2v) \, \delta_{ij} = 0$.
:::

::: solution exr:tlie-tori-not-isometric
1. The parametrization by the angles maps a small open square in $\mathbb{R}^2$ onto an open set of the flat torus, and the metric pulls back to $du^2 + dv^2$. So it is an isometry from an open set of the plane, with the Euclidean metric.
2. Suppose that $F$ is an isometry from the flat torus onto the torus of revolution. Let $q$ lie on the outer circle, and $p = F^{-1}(q)$. By item 1, a neighbourhood $U$ of $p$ is isometric to an open set of the plane. Then $F(U)$ is a neighbourhood of $q$, and $F$ maps $U$ isometrically onto it, so $F(U)$ is isometric to an open set of the plane too. The plane has $K = 0$. By @thm:egr-theorema-egregium, a local isometry keeps $K$, so $K(q) = 0$. But $K(q) = 1/(b(a + b)) > 0$.
3. On the circles $v = \pm\pi/2$, $K = \cos v/(b(a + b\cos v)) = 0$. So the value of $K$ at a point gives no contradiction there. Any point with $\cos v \ne 0$ works.
:::

::: solution exr:tlie-killing-bracket
1. For a function, $\mathcal{L}_{[X, Y]} f = X(Yf) - Y(Xf)$, which is the definition of the bracket. For a covector field $A$, apply @eq:tlie-lie-formula twice:
$$ (\mathcal{L}_X \mathcal{L}_Y A)(Z) = X(Y(A(Z))) - X(A([Y, Z])) - Y(A([X, Z])) + A([Y, [X, Z]]) . $$
Swap $X$ and $Y$ and subtract. The middle terms cancel, and what is left is $[X, Y](A(Z)) - A([X, [Y, Z]] - [Y, [X, Z]])$. By the Jacobi identity, $[X, [Y, Z]] - [Y, [X, Z]] = [[X, Y], Z]$. So the difference is $(\mathcal{L}_{[X, Y]} A)(Z)$, by @eq:tlie-lie-formula again. For $k$ arguments the same computation works, one argument at a time.
2. If $\mathcal{L}_X g = 0$ and $\mathcal{L}_Y g = 0$, then $\mathcal{L}_{[X, Y]} g = \mathcal{L}_X 0 - \mathcal{L}_Y 0 = 0$.
3. By @exr:tlie-bracket-translation, $[-y \, \partial_x + x \, \partial_y, \partial_x] = -\partial_y$, which is a Killing field.
:::

::: solution exr:tlie-riemann
Riemann builds an $n$-fold extended manifold by moving a manifold of $n - 1$ dimensions, so that a point is fixed by $n$ numbers. For the line element he asks that $ds$ be homogeneous of the first degree in the $dx$, and unchanged when all $dx$ change sign. The simplest such expression is the square root of an everywhere positive quadratic form $\sum g_{ij} \, dx^i \, dx^j$, a Riemannian metric. He names the fourth root of a quartic form as the next case, and leaves it aside. The form has $n(n + 1)/2$ functions, and a change of coordinates can choose $n$ of them. So $n(n - 1)/2$ numbers remain at each point. Riemann shows that these numbers are the curvatures at the point in $n(n - 1)/2$ surface directions. The curvature in a surface direction is the Gauss curvature of the surface of geodesics that start in that direction.
:::

::: solution exr:tlie-killing
Killing writes the line element as a quadratic form in the differentials and asks for the infinitesimal transformations $\delta x_i = \xi_i \, \delta t$ that keep it. The condition is a system of $n(n + 1)/2$ linear equations of the first order for the $\xi_i$, one for each pair $(i, j)$. It is @eq:tlie-killing-equation, now called the Killing equation.

For the bound, put $Y_j = \sum_l g_{jl} X^l$. By the product rule, @eq:tlie-killing-equation becomes $\partial_i Y_j + \partial_j Y_i = 2\sum_l \Gamma^l_{ij} Y_l$, where the $\Gamma^l_{ij}$ are functions made from $g$ and its first derivatives. Put $T_{ijk} = \partial_i \partial_j Y_k$, so $T_{ijk} = T_{jik}$. The derivative $\partial_i$ of the equation for $(j, k)$ gives $T_{ijk} + T_{ikj} = R_{ijk}$, where $R_{ijk}$ is linear in $Y$ and $DY$. As in @prop:tlie-killing-plane, $2T_{ijk} = R_{ijk} + R_{jki} - R_{kij}$. So the second derivatives are linear in $(Y, DY)$.

Along a smooth curve $c$ in the chart, $z(s) = (Y(c(s)), DY(c(s)))$ solves a linear system $z' = M(s) z$. If $z(0) = 0$, then $z = 0$, by the uniqueness of solutions. Each point of a chart ball around $p$ is reached by a segment, so $X = 0$ on the ball. Hence the set of points near which $X = 0$ is open. It is closed: at a limit point $q$, $X(q) = 0$ and $DX(q) = 0$ by continuity, and the argument applies at $q$. As $M$ is connected, $X = 0$ on $M$.

So the linear map $X \mapsto (Y(p), DY(p))$ is injective on the Killing fields. The equation says that the symmetric part of $DY(p)$ is determined by $Y(p)$. So the image lies in a space of the dimension $n + n(n - 1)/2 = n(n + 1)/2$.
:::

::: solution exr:tlie-compute
1. The test `TestEllipseOnSphere` gives the length $6.3544750680$ by `Length` with $4096$ steps. The polygon of the image with $200000$ sides has the length $6.3544750676$. They agree to $4 \times 10^{-10}$, as they must: the length of a curve on $S^2$ does not depend on the chart.
2. On $[0, 1]$, Simpson's rule with $n = 4$, $8$, $16$ and $32$ has the errors $-9.822 \times 10^{-5}$, $-6.917 \times 10^{-6}$, $-4.316 \times 10^{-7}$ and $-2.696 \times 10^{-8}$. Each doubling divides the error by about $16$, so the method has the order $4$. The polygon with $100$, $200$ and $400$ sides has the errors $-1.843 \times 10^{-3}$, $-4.609 \times 10^{-4}$ and $-1.152 \times 10^{-4}$, which fall by the factor $4$. A chord is shorter than its arc by a term of the order of the cube of its length, so the error is $O(n^{-2})$. Over the whole period, Simpson's rule converges much faster than order $4$, since the integrand is smooth and periodic. That is why the test uses the interval $[0, 1]$.
3. For $L_x$ the largest entry on the grid is $2.8 \times 10^{-10}$ by the formula and $1.9 \times 10^{-8}$ by the flow. These are rounding errors, and $L_x$ is a Killing field. For the scaling field, both methods give the largest entry $8.000$, at the origin. This is the value of $8(1 - u^2 - v^2)/D^3$ at $0$, and the scaling field is not a Killing field.
:::

::: solution exr:tlie-lean
Define the new inner product as $2 \cdot g$, and check the five fields of the structure.

```lean
example {B : Type*} [TopologicalSpace B] {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F]
    {E : B → Type*} [TopologicalSpace (Bundle.TotalSpace F E)]
    [∀ b, TopologicalSpace (E b)] [∀ b, AddCommGroup (E b)] [∀ b, Module ℝ (E b)]
    [∀ b, IsTopologicalAddGroup (E b)] [∀ b, ContinuousConstSMul ℝ (E b)]
    [FiberBundle F E] [VectorBundle ℝ F E] (g : Bundle.RiemannianMetric E) :
    ∃ g' : Bundle.RiemannianMetric E, ∀ b (v w : E b), g'.inner b v w = 2 * g.inner b v w := by
  refine ⟨{ inner := fun b => (2 : ℝ) • g.inner b
            symm := fun b v w => by simp [g.symm b v w]
            pos := fun b v hv => by
              have := g.pos b v hv
              simp only [smul_apply, smul_eq_mul]
              positivity
            continuousAt := fun b => by
              simpa [smul_apply, smul_eq_mul] using
                (g.continuousAt b).const_mul (2 : ℝ)
            isVonNBounded := fun b => by
              refine (g.isVonNBounded b).subset ?_
              intro v hv
              simp only [Set.mem_ofPred_eq, smul_apply, smul_eq_mul] at hv ⊢
              by_contra h
              push Not at h
              linarith }, ?_⟩
  intro b v w
  simp
```

The fields `symm` and `pos` are the symmetry and the positivity of the metric. `continuousAt` asks that $v \mapsto 2g(v, v)$ is continuous at $0$. `isVonNBounded` asks that the unit ball of the new inner product is bounded in the topology of the fibre. That ball lies inside the unit ball of $g$, since $2g(v, v) < 1$ implies $g(v, v) < 1$.
:::
