---
title: The gradient and the musical isomorphisms
---

In N2 the [[gradient|gradient]] of a function on $\mathbb{R}^n$ is the vector of its partial derivatives, and the differential is the linear map $\mathbf{v} \mapsto \nabla f \cdot \mathbf{v}$. The dot product turns the covector $df_{\mathbf{p}}$ into the vector $\nabla f(\mathbf{p})$. On a manifold there is no dot product, and $df$ has no vector to go with it. A Riemannian metric supplies one.

## Lowering and raising

Let $V$ be a vector space with an inner product $\langle \cdot, \cdot \rangle$. Each vector $v$ gives the covector $v^\flat = \langle v, \cdot \rangle$. The map $v \mapsto v^\flat$ from $V$ to $V^*$ is linear and injective, since $v^\flat(v) = \lvert v \rvert^2 > 0$ for $v \ne 0$. The two spaces have the same dimension, so it is an isomorphism. We write $\omega \mapsto \omega^\sharp$ for its inverse: $\omega^\sharp$ is the vector with $\langle \omega^\sharp, w \rangle = \omega(w)$ for all $w$. In a basis with the matrix $G = (g_{ij})$ of the inner product and the inverse matrix $G^{-1} = (g^{ij})$,
$$ (v^\flat)_i = \sum_j g_{ij} \, v^j , \qquad (\omega^\sharp)^i = \sum_j g^{ij} \, \omega_j . $$ {#eq:tlie-musical}
The components of a vector carry their labels up and those of a covector carry them down, so $\flat$ lowers the label and $\sharp$ raises it. In an orthonormal basis $G = I$, and the two maps keep the components.

Let $(M, g)$ be a Riemannian manifold. On each tangent space, $g_p$ gives the maps $\flat \colon T_pM \to T_p^*M$ and $\sharp \colon T_p^*M \to T_pM$. In a chart they are given by @eq:tlie-musical, where the $g_{ij}$ are smooth and so are the $g^{ij}$, by the formula for the inverse matrix with the cofactors and the determinant. So $\flat$ is a smooth map $TM \to T^*M$, linear and bijective on each fibre, with the smooth inverse $\sharp$. It is an isomorphism of vector bundles (@lem:vbd-fibrewise-iso). These two maps are the **musical isomorphisms**, named after the signs $\flat$ and $\sharp$ of music. A smooth vector field $X$ gives the smooth covector field $X^\flat$, and a smooth covector field $\omega$ gives the smooth vector field $\omega^\sharp$.

For $\bar{g}$ on $\mathbb{R}^n$, $g_{ij} = \delta_{ij}$, so a vector field and its covector field have the same components. This is why N2 can write the line integral of a vector field $\mathbf{F}$ as the integral of the form $F_1 \, dx^1 + \dots + F_n \, dx^n$. On a Riemannian manifold the line integral of $X^\flat$ along $\gamma$ is $\int_a^b \langle X, \gamma' \rangle_g \, dt$, the work of the field $X$ along $\gamma$.

## The gradient

::: definition def:tlie-gradient (Gradient)
Let $(M, g)$ be a Riemannian manifold and $f \in C^\infty(M)$. The **Riemannian gradient** of $f$ is the smooth vector field $\operatorname{grad} f = (df)^\sharp$. So at each point $p$,
$$ \langle \operatorname{grad} f(p), v \rangle_g = df_p(v) = v f \qquad \text{for all } v \in T_pM . $$ {#eq:tlie-gradient}
:::

::: lean def:tlie-gradient
:::

In a chart, @eq:tlie-musical and the components $\partial f/\partial x^j$ of $df$ give
$$ \operatorname{grad} f = \sum_{i, j} g^{ij} \, \frac{\partial f}{\partial x^j} \, \frac{\partial}{\partial x^i} . $$ {#eq:tlie-gradient-coordinates}
For $\bar{g}$ this is the gradient of N2. In polar coordinates, with $g = dr^2 + r^2 \, dt^2$ and $g^{-1} = \operatorname{diag}(1, r^{-2})$, it is $\operatorname{grad} f = f_r \, \partial_r + r^{-2} f_t \, \partial_t$. The term $r^{-2}$ shows that the gradient is not the vector of partial derivatives, unless the chart is orthonormal.

The properties of the gradient in N2 come from @eq:tlie-gradient and hold on each Riemannian manifold.

1. $\operatorname{grad} f(p) = 0$ exactly when $df_p = 0$, that is, at the critical points of $f$.
2. If $v$ is tangent to the level set of $f$ through $p$, then $vf = 0$, so $v$ is orthogonal to $\operatorname{grad} f(p)$.
3. For a unit vector $v$, $vf = \langle \operatorname{grad} f, v \rangle_g \le \lvert \operatorname{grad} f \rvert_g$ by the Cauchy-Schwarz inequality, with equality when $v$ is the unit vector in the direction of the gradient. So the gradient points in the direction of fastest increase, and its length is that rate.
4. Along an integral curve $\gamma$ of $\operatorname{grad} f$, $(f \circ \gamma)' = df(\gamma') = \lvert \operatorname{grad} f \rvert_g^2 \ge 0$, so $f$ increases.

The gradient depends on the metric, while the differential does not. On a submanifold of $\mathbb{R}^N$ with the induced metric it is a projection.

::: proposition prop:tlie-gradient-height (The gradient of the height on the sphere) {lean="none: this library has not stated it yet"}
Let $M \subseteq \mathbb{R}^N$ be an embedded submanifold with the induced metric, and let $f = F|_M$ for a smooth function $F$ on an open set of $\mathbb{R}^N$ that contains $M$. Then $\operatorname{grad} f(p)$ is the orthogonal projection of $\nabla F(p)$ onto $T_pM$. For the height $h(x, y, z) = z$ on the round $S^2$,
$$ \operatorname{grad} h(p) = \mathbf{e}_3 - z \, p , \qquad p = (x, y, z) . $$ {#eq:tlie-gradient-height}
This field is $0$ only at the poles. At every other point it is tangent to the meridian through $p$, it points to the north pole, and it has the length $\sqrt{1 - z^2}$.
:::

::: proof
Let $P \nabla F(p)$ be the projection. For $v \in T_pM$, $\langle P\nabla F(p), v \rangle = \nabla F(p) \cdot v = dF_p(v) = df_p(v)$, since $\nabla F(p) - P\nabla F(p)$ is orthogonal to $T_pM$. By @eq:tlie-gradient, $P\nabla F(p) = \operatorname{grad} f(p)$. On $S^2$, $T_pS^2 = p^\perp$, and the projection of $\nabla h = \mathbf{e}_3$ is $\mathbf{e}_3 - (\mathbf{e}_3 \cdot p) \, p = \mathbf{e}_3 - zp$. Its squared length is $1 - 2z^2 + z^2 = 1 - z^2$, which is $0$ only for $z = \pm 1$. At other points, the vector lies in the plane through $0$, $p$ and $\mathbf{e}_3$, which cuts $S^2$ in the meridian through $p$. It is tangent to $S^2$, so it is tangent to this great circle. Its product with $\mathbf{e}_3$ is $1 - z^2 > 0$, so it points north.
:::

So the integral curves of $\operatorname{grad} h$ are the meridians, run from the south pole to the north pole. Each curve tends to the minimum of $h$ as $t \to -\infty$ and to the maximum as $t \to +\infty$. It never reaches a pole, since the field is $0$ there. In the stereographic chart $\varphi_N$ from the north pole, the gradient is the radial field $u \, \partial_u + v \, \partial_v$ (@exr:tlie-sphere-gradient). Its integral curves are the rays $t \mapsto e^t (u_0, v_0)$, which leave the origin and go to infinity.

::: example ex:tlie-torus-gradient (The gradient of the height on the torus)
Let $T$ be the upright torus @eq:sie-upright-torus, with the height $h = (2 + \cos v) \sin u$ of @ex:sie-torus-height. It is the torus @eq:smf-torus with $a = 2$ and $b = 1$, with the axes $y$ and $z$ exchanged. This exchange keeps the dot product, so the induced metric is $(2 + \cos v)^2 \, du^2 + dv^2$ by @eq:tlie-torus-metric. By @eq:tlie-gradient-coordinates,
$$ \operatorname{grad} h = \frac{\cos u}{2 + \cos v} \, \frac{\partial}{\partial u} - \sin u \sin v \, \frac{\partial}{\partial v} . $$ {#eq:tlie-torus-gradient}
It is $0$ exactly where $\cos u = 0$ and $\sin v = 0$: at the four critical points of @ex:sie-torus-height, with the heights $3$, $1$, $-1$ and $-3$. @fig:tlie-gradient draws the field and some of its integral curves.
:::

::: figure fig:tlie-gradient {fig=g4-tlie-gradient width=1.0}
The gradient of the height on the upright torus. (a) The torus with arrows of $\operatorname{grad} h$ and its four zeros: the top, the top and the bottom of the hole, and the bottom. (b) The field @eq:tlie-torus-gradient in the square of the angles $(u, v)$, with integral curves. Most curves tend to the minimum $(-\pi/2, 0)$ as $t \to -\infty$ and to the maximum $(\pi/2, 0)$ as $t \to +\infty$. At each zero with the height $\pm 1$, two curves tend to it as $t \to -\infty$, and two as $t \to +\infty$.
:::

Most integral curves of the gradient flow come from the bottom and tend to the top. A few tend to one of the two points at the heights $\pm 1$, where the level curve of $h$ crosses itself. No curve reaches a zero in finite time. At these points the height of a curve through the point goes up in some directions and down in others, as on a saddle. Morse theory studies a manifold through such pictures: the number of zeros of each kind, here one minimum, two saddles and one maximum, is tied to the shape of $M$.

::: check chk:tlie-gradient
1. On $\mathbb{R}^2$ with the metric $g = 4 \, dx^2 + dy^2$, find $(\partial_x)^\flat$, $(dx)^\sharp$ and $\operatorname{grad}(x + y)$.
2. Use @eq:tlie-gradient-height to find the gradient of $h$ at $p = (0.6, 0, 0.8)$ on $S^2$, and check that it is tangent to $S^2$.
3. On the torus @eq:tlie-torus-metric, find $\operatorname{grad} f$ for the function $f = \cos v$.
:::
