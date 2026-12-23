---
title: Killing fields
---

The isometries of a Riemannian manifold that come in a flow have a field as their velocity. These fields are the Killing fields. This section finds all of them on the plane, on the round sphere and on the two tori of @sec:tlie-metrics. Their count and their brackets describe the symmetry of each metric.

## The Killing equation

::: definition def:tlie-killing (Killing field) {lean="none: the definition uses the Lie derivative, which this library has not defined yet"}
A **Killing field** on a Riemannian manifold $(M, g)$ is a smooth vector field $X$ with $\mathcal{L}_X g = 0$.
:::

By @thm:tlie-invariance, $X$ is a Killing field exactly when each map $\theta_t$ of its flow is an isometry from its domain onto its image. In a chart, @eq:tlie-lie-2-tensor turns the definition into the Killing equation, a linear system of partial differential equations for the components $X^k$:
$$ \sum_k \Big( X^k \, \frac{\partial g_{ij}}{\partial x^k} + g_{kj} \, \frac{\partial X^k}{\partial x^i} + g_{ik} \, \frac{\partial X^k}{\partial x^j} \Big) = 0 \qquad \text{for all } i, j . $$ {#eq:tlie-killing-equation}
The equation is linear in $X$, so the Killing fields form a vector space. @exr:tlie-killing-bracket shows that the bracket of two Killing fields is a Killing field, so they form a Lie algebra.

For the Euclidean metric $\bar{g} = \sum_i (dx^i)^2$ the components $g_{ij} = \delta_{ij}$ are constant, and the equation becomes
$$ \frac{\partial X^j}{\partial x^i} + \frac{\partial X^i}{\partial x^j} = 0 \qquad \text{for all } i, j . $$ {#eq:tlie-killing-euclid}
So the matrix $DX$ is antisymmetric at each point.

::: proposition prop:tlie-killing-plane (Killing fields of Euclidean space) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
Let $U \subseteq \mathbb{R}^n$ be a connected open set with the Euclidean metric. The Killing fields on $U$ are the fields $X(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$, with an antisymmetric $n \times n$ matrix $A$ and a vector $\mathbf{b} \in \mathbb{R}^n$. They form a Lie algebra of the dimension $n(n + 1)/2$.
:::

::: proof
If $X = A\mathbf{x} + \mathbf{b}$, then $DX = A$, and @eq:tlie-killing-euclid says $A + A^{\mathsf T} = 0$. Conversely, let $X$ be a Killing field and put $T_{ijk} = \partial_i \partial_j X^k$. Then $T_{ijk} = T_{jik}$, because mixed partial derivatives agree. The derivative $\partial_i$ of @eq:tlie-killing-euclid gives $T_{ijk} = -T_{ikj}$. Use the two rules in turn:
$$ T_{ijk} = -T_{ikj} = -T_{kij} = T_{kji} = T_{jki} = -T_{jik} = -T_{ijk} . $$
So $T = 0$, and each entry of $DX$ has the derivative $0$ on $U$. As $U$ is connected, $DX$ is a constant matrix $A$, which is antisymmetric. Then $X - A\mathbf{x}$ has the derivative $0$, so it is a constant $\mathbf{b}$. The antisymmetric matrices have the dimension $n(n - 1)/2$, and $n(n - 1)/2 + n = n(n + 1)/2$.
:::

The flow of $A\mathbf{x}$ is $\mathbf{x} \mapsto e^{tA}\mathbf{x}$, and $e^{tA}$ is an orthogonal matrix because $(e^{tA})^{\mathsf T} = e^{-tA}$. The flow of $\mathbf{b}$ is the translation by $t\mathbf{b}$. So the Killing fields of $\mathbb{R}^n$ are the velocities of the rotations and the translations. For $n = 2$ the space has the dimension $3$, with the basis $\partial_x$, $\partial_y$ and $-y \, \partial_x + x \, \partial_y$.

## The round sphere

The rotation field $V_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \times \mathbf{x}$ of Chapter 5 is tangent to $S^2$. Its flow consists of the rotations about the axis $\mathbf{a}$, which are isometries of the round metric by @ex:tlie-sphere-isometries. So each $V_{\mathbf{a}}$ is a Killing field on $S^2$, by @thm:tlie-invariance. @fig:tlie-killing-sphere shows the three fields $L_x$, $L_y$ and $L_z$. The next theorem says that there are no other Killing fields.

::: theorem thm:tlie-killing-sphere (Killing fields of the round sphere) {lean="none: the statement uses the Lie derivative, which this library has not defined yet"}
The Killing fields of $S^2$ with the round metric are exactly the fields $V_{\mathbf{a}}$ with $\mathbf{a} \in \mathbb{R}^3$. They form a Lie algebra of the dimension $3$, with the bracket $[V_{\mathbf{a}}, V_{\mathbf{b}}] = -V_{\mathbf{a} \times \mathbf{b}}$.
:::

::: proof
Let $X$ be a Killing field on $S^2$. As $S^2$ is compact, its flow $\theta$ is defined on $\mathbb{R} \times S^2$, by @thm:vff-compact-complete. Each $\theta_t$ is an isometry, by @thm:tlie-invariance.

The map $\Phi(r, \mathbf{p}) = r\mathbf{p}$ is a diffeomorphism from $(0, \infty) \times S^2$ onto $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, with the inverse $\mathbf{x} \mapsto (|\mathbf{x}|, \mathbf{x}/|\mathbf{x}|)$. Its differential is $d\Phi(s, \mathbf{v}) = s\mathbf{p} + r\mathbf{v}$ for $\mathbf{v} \in T_{\mathbf{p}}S^2$, and $\mathbf{v} \perp \mathbf{p}$. So $|s\mathbf{p} + r\mathbf{v}|^2 = s^2 + r^2|\mathbf{v}|^2$, which says
$$ \Phi^* \bar{g} = dr^2 + r^2 g . $$
Put $\Psi_t(r, \mathbf{p}) = (r, \theta_t(\mathbf{p}))$. Then $\Psi_t^*(dr^2 + r^2 g) = dr^2 + r^2 \, \theta_t^* g = dr^2 + r^2 g$. So the maps $\Phi \circ \Psi_t \circ \Phi^{-1}$, which send $r\mathbf{p}$ to $r\theta_t(\mathbf{p})$, are isometries of $\bar{g}$ on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. They form the flow of the field $\tilde{X}(r\mathbf{p}) = r X(\mathbf{p})$, which is therefore a Killing field of $\bar{g}$.

The set $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ is connected, so @prop:tlie-killing-plane gives $\tilde{X}(\mathbf{x}) = A\mathbf{x} + \mathbf{b}$ with $A$ antisymmetric. By its definition, $\tilde{X}(2\mathbf{x}) = 2\tilde{X}(\mathbf{x})$, so $2A\mathbf{x} + \mathbf{b} = 2A\mathbf{x} + 2\mathbf{b}$, and $\mathbf{b} = \mathbf{0}$. Each antisymmetric $3 \times 3$ matrix is $A\mathbf{x} = \mathbf{a} \times \mathbf{x}$ for one vector $\mathbf{a}$. So $X(\mathbf{p}) = \tilde{X}(\mathbf{p}) = \mathbf{a} \times \mathbf{p}$ on $S^2$. The map $\mathbf{a} \mapsto V_{\mathbf{a}}$ is linear and injective, and @prop:vff-rotation-brackets gives the bracket.
:::

::: figure fig:tlie-killing-sphere {fig=g4-tlie-killing-sphere width=1.0}
The three Killing fields $L_x$, $L_y$ and $L_z$ of the round sphere. Each one turns the sphere about one axis, and it is $0$ at the two points where the axis meets the sphere. Every Killing field of $S^2$ is a linear combination of these three fields.
:::

The Lie algebra of @thm:tlie-killing-sphere is the Lie algebra of the rotation group $\mathrm{SO}(3)$, which Chapter 12 studies. The sphere has the most symmetry possible for a surface: @exr:tlie-killing shows that the Killing fields of a connected $n$-manifold form a space of a dimension at most $n(n + 1)/2$, the dimension for $\mathbb{R}^n$. For $n = 2$ this bound is $3$.

## The two tori

The two metrics on the torus of @sec:tlie-metrics have Killing algebras of different sizes. @fig:tlie-killing-torus shows their Killing fields.

::: example ex:tlie-killing-tori (Killing fields of the two tori)
Let $u$ and $v$ be the angle coordinates on the torus $T^2$.

1. On the flat torus, with $g = du^2 + dv^2$, the Killing fields are the fields $c_1 \, \partial_u + c_2 \, \partial_v$ with constants $c_1$ and $c_2$. They form a space of the dimension $2$.
2. On the torus of revolution, with $g = (a + b\cos v)^2 \, du^2 + b^2 \, dv^2$ and $a > b > 0$, the Killing fields are the fields $c \, \partial_u$. They form a space of the dimension $1$.
:::

::: proof
1. The fields $\partial_u$ and $\partial_v$ have constant components, and so does $g$. By @eq:tlie-killing-equation they are Killing fields. Conversely, the components of a Killing field $X$ in the coordinates $(u, v)$ are smooth functions on $\mathbb{R}^2$ with the period $2\pi$ in each variable. They solve @eq:tlie-killing-euclid on $\mathbb{R}^2$, so $X = A\mathbf{x} + \mathbf{b}$ by @prop:tlie-killing-plane. The period gives $A(2\pi\mathbf{e}_i) = \mathbf{0}$ for $i = 1, 2$, so $A = 0$.
2. The components of $g$ do not depend on $u$, so $\partial_u$ is a Killing field, by @eq:tlie-killing-equation. Conversely, let $X$ be a Killing field. Its flow is made of isometries of the surface in $\mathbb{R}^3$. By the Theorema Egregium (@thm:egr-theorema-egregium) they keep the Gauss curvature $K = \cos v/(b(a + b\cos v))$. So $XK = 0$. The derivative is $dK/dv = -a\sin v/(b(a + b\cos v)^2)$, so $XK = X^v \, dK/dv$, and $X^v = 0$ where $\sin v \ne 0$. By continuity $X^v = 0$ everywhere, and $X = f \, \partial_u$. Now @eq:tlie-killing-equation gives $2(a + b\cos v)^2 \, \partial_u f = 0$ for $(i, j) = (u, u)$, and $(a + b\cos v)^2 \, \partial_v f = 0$ for $(i, j) = (u, v)$. So $f$ is constant.
:::

::: figure fig:tlie-killing-torus {fig=g4-tlie-killing-torus width=1.0}
Killing fields on the two tori. (a) The flat torus, drawn as a square with opposite sides glued: the constant fields $\partial_u$ and $\partial_v$ are Killing fields. (b) The torus of revolution: the field $\partial_u$ turns the torus about its axis, and it is the only Killing field, up to a constant factor.
:::

The flows of the flat torus move each point in two independent directions. The flows of the torus of revolution only turn it about its axis, and they keep each circle $v = \text{const}$. This agrees with the curvature: $K$ is negative on the inner circle $v = \pi$ and positive on the outer circle $v = 0$. The dimensions $3$, $2$ and $1$ of the Killing algebras of the sphere and the two tori do not change under isometries. This gives a second proof that the two metrics on the torus are not isometric, which @exr:tlie-tori-not-isometric proves with the curvature.

::: check chk:tlie-killing
1. Which of the fields $\partial_x$, $x \, \partial_x$, $-y \, \partial_x + x \, \partial_y$ and $y \, \partial_x + x \, \partial_y$ are Killing fields of $dx^2 + dy^2$ on $\mathbb{R}^2$?
2. Which Killing fields of the round $S^2$ are $0$ at the north pole $(0, 0, 1)$?
3. What is the dimension of the space of Killing fields of $\mathbb{R}^4$?
:::
