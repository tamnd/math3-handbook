---
title: Submanifolds
---

The curvature of a submanifold has two sources: the curvature of the space around it, and the way in which it bends there.

## The second fundamental form

Let $N$ be a Riemannian manifold with the connection $\bar{\nabla}$, and let $M \subseteq N$ be a submanifold with the induced metric. At $p \in M$ split $T_pN = T_pM \oplus T_pM^\perp$, and write $v = v^\top + v^\perp$. A normal field $\nu$ has $\nu(p) \in T_pM^\perp$.

::: definition def:rcur-second-form (Second fundamental form)
The **second fundamental form of a submanifold** is $\mathrm{II}(X, Y) = (\bar{\nabla}_X Y)^\perp$ for tangent fields $X, Y$ of $M$. So
$$ \bar{\nabla}_X Y = \nabla_X Y + \mathrm{II}(X, Y) . $$ {#eq:rcur-second-form}
The **mean curvature vector** is its trace $\vec{H} = \sum_i \mathrm{II}(e_i, e_i)$ in an orthonormal basis of $T_pM$. For a normal field $\nu$ let $S_\nu X = -(\bar{\nabla}_X \nu)^\top$.
:::

By @prop:lcc-submanifold the tangential part in @eq:rcur-second-form is the Levi-Civita connection $\nabla$ of $M$. The form $\mathrm{II}$ is a symmetric tensor. In fact $\mathrm{II}(X, Y) - \mathrm{II}(Y, X)$ is the normal part of $\bar{\nabla}_X Y - \bar{\nabla}_Y X = [X, Y]$, and this field is tangent to $M$. The value at $p$ depends only on $X_p$, and by the symmetry only on $Y_p$. From $X \langle Y, \nu \rangle = 0$ we get
$$ \langle S_\nu X, Y \rangle = \langle \mathrm{II}(X, Y), \nu \rangle . $$ {#eq:rcur-shape}
So $S_\nu$ is a symmetric linear map of $T_pM$, and it depends only on $\nu(p)$. @fig:rcur-second-form shows both parts of a derivative.

::: figure fig:rcur-second-form {fig=g8-rcur-second-form width=1.0}
The paraboloid $z = \frac{1}{2}(x^2 + y^2)$ in $\mathbb{R}^3$ and the field $\partial_x + x \partial_z$ along the curve $y = 0$. (a) The derivative $\bar{\nabla}_X X$ (accent) at a point, with its tangent part $\nabla_X X$ and its normal part $\mathrm{II}(X, X)$. (b) The unit normal $\nu$ along the same curve. It turns, and the tangent vector $S_\nu X = -\bar{\nabla}_X \nu$ measures the turn. The arrows in (b) are drawn shorter.
:::

For a surface in $\mathbb{R}^3$ with a unit normal $\nu$ the number $\langle \mathrm{II}(X, Y), \nu \rangle$ is the [[second-fundamental-form|second fundamental form]] of G3. The mean curvature of @def:gcv-mean-curvature is $\frac{1}{2} \langle \vec{H}, \nu \rangle$, since it is an average, and $\vec{H}$ is a sum.

A curve $\gamma$ in $M$ has $\bar{D}_t \gamma' = D_t \gamma' + \mathrm{II}(\gamma', \gamma')$. If $\mathrm{II} = 0$, then the geodesics of $M$ are geodesics of $N$, so $M$ is [[totally-geodesic-submanifold|totally geodesic]]. Conversely, let $M$ be totally geodesic and $v \in T_pM$. The geodesic $\gamma$ of $N$ with $\gamma'(0) = v$ stays in $M$ for a short time, and $\bar{D}_t \gamma' = 0$. So both parts are $0$, and $\mathrm{II}(v, v) = 0$ for all $v$. By symmetry $\mathrm{II} = 0$.

## The equations of Gauss and Codazzi

For a normal field $\nu$ let $\nabla^\perp_X \nu = (\bar{\nabla}_X \nu)^\perp$. Let $(\nabla_X \mathrm{II})(Y, Z)$ be $\nabla^\perp_X (\mathrm{II}(Y, Z)) - \mathrm{II}(\nabla_X Y, Z) - \mathrm{II}(Y, \nabla_X Z)$.

::: theorem thm:rcur-gauss-codazzi (Equations of Gauss and Codazzi)
Let $\bar{R}$ be the curvature tensor of $N$. For vectors $X, Y, Z, W$ tangent to $M$ at a point
$$ R(X, Y, Z, W) = \bar{R}(X, Y, Z, W) + \langle \mathrm{II}(X, W), \mathrm{II}(Y, Z) \rangle - \langle \mathrm{II}(X, Z), \mathrm{II}(Y, W) \rangle , $$ {#eq:rcur-gauss}
$$ \big( \bar{R}(X, Y) Z \big)^\perp = (\nabla_X \mathrm{II})(Y, Z) - (\nabla_Y \mathrm{II})(X, Z) . $$ {#eq:rcur-codazzi}
In particular, for orthonormal $u, v \in T_pM$
$$ K_M(u, v) = K_N(u, v) + \langle \mathrm{II}(u, u), \mathrm{II}(v, v) \rangle - |\mathrm{II}(u, v)|^2 . $$ {#eq:rcur-gauss-sectional}
:::

::: proof
Apply @eq:rcur-second-form twice to tangent fields, and split the derivative of the normal field $\mathrm{II}(Y, Z)$:
$$ \bar{\nabla}_X \bar{\nabla}_Y Z = \nabla_X \nabla_Y Z + \mathrm{II}(X, \nabla_Y Z) + \nabla^\perp_X \big( \mathrm{II}(Y, Z) \big) - S_{\mathrm{II}(Y, Z)} X . $$
Subtract the same formula with $X$ and $Y$ exchanged, and subtract $\bar{\nabla}_{[X, Y]} Z = \nabla_{[X, Y]} Z + \mathrm{II}([X, Y], Z)$. The tangential part of $\bar{R}(X, Y) Z$ is $R(X, Y) Z - S_{\mathrm{II}(Y, Z)} X + S_{\mathrm{II}(X, Z)} Y$. The product with $W$ and @eq:rcur-shape give @eq:rcur-gauss. With $[X, Y] = \nabla_X Y - \nabla_Y X$ the normal part is the right side of @eq:rcur-codazzi. For the last formula put $X = W = u$ and $Y = Z = v$ in @eq:rcur-gauss.
:::

For a surface in $\mathbb{R}^3$ these are the equations of G3 (@thm:egr-gauss-equation, @thm:egr-codazzi), and @eq:rcur-gauss-sectional says that $K$ is the determinant of the second fundamental form in an orthonormal basis of the tangent plane.

::: example ex:rcur-hypersurface (Hypersurfaces of $\mathbb{R}^{n+1}$)
Let $M$ have dimension $n$ and a unit normal field $\nu$, and let $e_1, \dots, e_n$ be an orthonormal basis of eigenvectors of $S_\nu$ with the eigenvalues $\kappa_1, \dots, \kappa_n$. Then $\mathrm{II}(e_i, e_j) = \kappa_i \delta_{ij} \nu$, and
$$ K(e_i, e_j) = \kappa_i \kappa_j \quad (i \ne j) , \qquad \operatorname{scal} = \Big( \sum_i \kappa_i \Big)^2 - \sum_i \kappa_i^2 . $$ {#eq:rcur-hypersurface}
The sphere of radius $r$ with $\nu = x/r$ has $\bar{\nabla}_X \nu = X/r$. So $\mathrm{II}(X, Y) = -\frac{1}{r} \langle X, Y \rangle \nu$, all $\kappa_i = -\frac{1}{r}$, and $K = \frac{1}{r^2}$ again. Its mean curvature vector is $\vec{H} = -\frac{n}{r} \nu$, which points to the centre.
:::

The products $\kappa_1 \kappa_2$, $\kappa_2 \kappa_3$ and $\kappa_1 \kappa_3$ cannot all be negative. So no hypersurface of $\mathbb{R}^4$ has $K < 0$ for all planes at a point.

## The meaning of one plane

Riemann described curvature by surfaces made of geodesics [@riemann1868]. Take a plane $\sigma \subseteq T_pM$, and let $S = \exp_p(D)$ for a small disc $D$ around $0$ in $\sigma$. This embedded surface consists of the short geodesics with directions in $\sigma$.

::: corollary cor:rcur-riemann-meaning (Riemann's definition)
The sectional curvature $K(\sigma)$ is the Gauss curvature at $p$ of the surface $S = \exp_p(D)$ with the induced metric.
:::

::: proof
We have $T_pS = \sigma$, because $d(\exp_p)_0$ is the identity (@prop:rgeo-exp-local). For $v \in \sigma$ the curve $\gamma(t) = \exp_p(tv)$ is a geodesic of $M$ and lies in $S$. As above, $\mathrm{II}(v, v) = 0$. Hence $\mathrm{II} = 0$ at $p$, and @eq:rcur-gauss-sectional gives $K_S(p) = K(\sigma)$.
:::

::: example ex:rcur-heisenberg-discs (Two discs in the Heisenberg group)
On $\mathbb{R}^3$ take the metric $dx^2 + dy^2 + \big( dz - \frac{1}{2}(x \, dy - y \, dx) \big)^2$. The lines through $0$ in the plane $z = 0$ are geodesics (@exr:rcur-heisenberg). So the plane $\sigma$ of $\partial_x$ and $\partial_y$ at $0$ gives a disc in the plane $z = 0$. In polar coordinates $x \, dy - y \, dx = r^2 d\theta$, and the induced metric is $dr^2 + \big( r^2 + \frac{1}{4} r^4 \big) d\theta^2$. With $f = r \sqrt{1 + \frac{1}{4} r^2} = r + \frac{1}{8} r^3 + \dots$ the limit of $-f''/f$ at $r = 0$ is $-\frac{3}{4}$. So $K(\sigma) = -\frac{3}{4}$. The plane of $\partial_x$ and $\partial_z$ has $K = +\frac{1}{4}$. The lengths of the circles show the two signs (@fig:rcur-exp-surface).
:::

::: figure fig:rcur-exp-surface {fig=g8-rcur-exp-surface width=1.0}
Discs of geodesics in the Heisenberg group. (a) The surface $\exp_0(D)$ for the plane of $\partial_x$ and $\partial_z$, with its geodesics from $0$ and its circles. It twists out of the plane of the dashed circle. (b) The length of the circle of radius $r$, divided by $2\pi r$, for this plane and for the plane of $\partial_x$ and $\partial_y$. The dashed parabolas are $1 - \frac{1}{6} K r^2$.
:::

::: check chk:rcur-submanifolds
1. Compute $\mathrm{II}$ of the cylinder $x^2 + y^2 = 1$ in $\mathbb{R}^3$, and find $K$ from it.
2. A surface in $S^3$ is totally geodesic. What is its Gauss curvature?
3. Let $M \subseteq \mathbb{R}^m$ be a surface with $\vec{H} = 0$. Show that $K \le 0$.
:::
