---
title: Cotangent vectors
---

A smooth function $f$ on $M$ has a differential $df_p \colon T_pM \to T_{f(p)}\mathbb{R}$ at each point. The target space is a copy of $\mathbb{R}$, so $df_p$ is a linear functional on $T_pM$. The linear functionals on the tangent spaces form a second family of spaces, as important as the first. Chapter 8 builds the differential forms from them.

## The cotangent space

::: definition def:tgt-cotangent-space (Cotangent space)
The **cotangent space** of $M$ at $p$ is the [[dual-space|dual space]] $T_p^*M$ of $T_pM$, the space of the linear maps $T_pM \to \mathbb{R}$ (@def:dual-space). Its elements are the **covectors** at $p$.
:::

::: lean def:tgt-cotangent-space
:::

For a smooth function $f$, identify $T_{f(p)}\mathbb{R}$ with $\mathbb{R}$ by $c \, d/dt \mapsto c$. Then $df_p$ becomes the covector
$$ df_p(v) = v(f) , \qquad v \in T_pM . $$ {#eq:tgt-df}
Indeed $df_p(v)$ is the derivation $g \mapsto v(g \circ f)$, and its coefficient of $d/dt$ is its value $v(f)$ on the coordinate function $t$ of $\mathbb{R}$. So $df_p$ records the derivatives of $f$ along all tangent vectors at $p$. In $\mathbb{R}^n$, $df_{\mathbf{a}}(\mathbf{v}) = \nabla f(\mathbf{a}) \cdot \mathbf{v}$: the covector is the row of partial derivatives that acts on column vectors.

::: proposition prop:tgt-dual-basis (The dual basis of a chart) {lean="none: this library has not stated it yet"}
Let $(x^i)$ be the coordinates of a smooth chart at $p$. The covectors $dx^1|_p, \dots, dx^n|_p$ form the [[dual-basis|dual basis]] of the basis $\partial/\partial x^1|_p, \dots, \partial/\partial x^n|_p$ (@def:dual-basis). For a smooth $f$ near $p$, and for each covector $\omega \in T_p^*M$,
$$ df_p = \sum_{i=1}^n \frac{\partial f}{\partial x^i}(p) \, dx^i|_p , \qquad \omega = \sum_{i=1}^n \omega\Big( \frac{\partial}{\partial x^i}\Big|_p \Big) \, dx^i|_p . $$ {#eq:tgt-df-coordinates}
If $(\tilde{x}^j)$ are the coordinates of a second chart, then
$$ d\tilde{x}^j|_p = \sum_{i=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, dx^i|_p , \qquad \omega_i = \sum_{j=1}^n \frac{\partial \tilde{x}^j}{\partial x^i}(p) \, \tilde{\omega}_j , $$ {#eq:tgt-covector-change}
where $\omega_i$ and $\tilde{\omega}_j$ are the components of $\omega$ in the two dual bases.
:::

::: proof
By @eq:tgt-df, $dx^i|_p(\partial/\partial x^j|_p) = \partial x^i/\partial x^j = \delta^i_j$. So the $dx^i|_p$ form the dual basis. A linear functional is determined by its values on a basis, which gives the second formula of @eq:tgt-df-coordinates. The first is the case $\omega = df_p$, since $df_p(\partial/\partial x^i|_p) = \partial f/\partial x^i(p)$ by @eq:tgt-coordinate-vector. The first formula of @eq:tgt-covector-change is @eq:tgt-df-coordinates for $f = \tilde{x}^j$. For the second, $\omega_i = \omega(\partial/\partial x^i|_p)$, and we expand $\partial/\partial x^i|_p$ by @eq:tgt-change-basis.
:::

Compare the two rules. The components of a tangent vector change by @eq:tgt-change-components: the new components are the Jacobian matrix times the old ones. The components of a covector change the other way: the old components are the transposed Jacobian matrix times the new ones. Physics calls tangent vectors contravariant and covectors covariant for this reason.

::: example ex:tgt-polar-covectors (Polar coordinates again)
On $\mathbb{R}^2$ minus a ray, with $r = \sqrt{x^2 + y^2}$ and $\theta$ the angle, @eq:tgt-df-coordinates gives
$$ dr = \frac{x \, dx + y \, dy}{r} , \qquad d\theta = \frac{-y \, dx + x \, dy}{r^2} . $$
One checks the dual basis relations against @ex:tgt-polar: $dr(\partial/\partial r) = (x\cos\theta + y\sin\theta)/r = 1$ and $d\theta(\partial/\partial r) = (-y\cos\theta + x\sin\theta)/r^2 = 0$. The covector $d\theta$ is defined on the whole punctured plane by this formula, although $\theta$ itself is not. Chapter 10 shows that no smooth function $f$ on the punctured plane has $df = d\theta$, and this is the first example of de Rham cohomology.
:::

::: example ex:tgt-height-covector (The differential of the height function)
By @ex:tgt-height-differential, in the chart $\varphi_N$,
$$ dh = \frac{4u^1}{(s + 1)^2} \, du^1 + \frac{4u^2}{(s + 1)^2} \, du^2 , $$
which vanishes only at $\mathbf{u} = \mathbf{0}$, the south pole. In $\varphi_S$ it vanishes only at the north pole. So $dh_p = 0$ exactly at the two poles, the minimum and the maximum of $h$. At all other points, $dh_p$ is a nonzero covector whose kernel is the tangent line of the circle of latitude through $p$.
:::

## Covectors as stacks of lines

A tangent vector is an arrow. A covector is best drawn as a family of parallel lines. In $\mathbb{R}^2$, the covector $\omega = a \, dx + b \, dy \ne 0$ has the level lines $ax + by = k$ for $k \in \mathbb{Z}$. The number $\omega(\mathbf{v})$ counts how many of these lines the arrow $\mathbf{v}$ crosses, with a sign. A larger covector has denser lines. For $df_p$, the lines are the level curves of the linear part of $f$ at $p$. They are the tangent lines of the level curves of $f$, with spacing given by the rate of change of $f$. @fig:tgt-covector shows such a stack for $f(x, y) = x^2 + 2y^2$.

::: figure fig:tgt-covector {fig=g4-tgt-covector width=1.0}
A covector as a stack of lines. (a) The level curves $f = 0.25k$ of $f(x, y) = x^2 + 2y^2$ near the point $p = (1, 0.5)$. (b) The covector $df_p = 2 \, dx + 2 \, dy$ drawn as its level lines $2x + 2y = 0.25k$ through the region near $p$, with a tangent vector $\mathbf{v} = (0.25, 0.125)$ at $p$ that ends on the third line after the line through $p$, since $df_p(\mathbf{v}) = 0.75$.
:::

This picture fits the change of coordinates. Stretch the plane by $2$ in the $x$-direction. An arrow gets longer, and its components grow by $2$. A stack of lines gets sparser, and its components shrink by $2$. The number of lines that the arrow crosses does not change.

## The cotangent bundle

::: definition def:tgt-cotangent-bundle (Cotangent bundle)
The **cotangent bundle** of $M$ is the disjoint union $T^*M = \bigsqcup_{p \in M} T_p^*M$ of the cotangent spaces, with the projection $\pi(p, \omega) = p$. For a smooth chart $(U, (x^i))$ its natural chart sends $\big( p, \sum_i \xi_i \, dx^i|_p \big)$ to $(x^1(p), \dots, x^n(p), \xi_1, \dots, \xi_n)$.
:::

::: lean def:tgt-cotangent-bundle
:::

The proof of @thm:tgt-tangent-bundle works again, word for word. The only change is the transition map, which is now
$$ (\mathbf{x}, \boldsymbol{\xi}) \mapsto \Big( \tau(\mathbf{x}), \, \big( D\tau(\mathbf{x})^{\mathsf T} \big)^{-1} \boldsymbol{\xi} \Big) , $$
by @eq:tgt-covector-change. The inverse of an invertible matrix with smooth entries has smooth entries, so this map is smooth. Thus $T^*M$ is a smooth manifold of dimension $2n$, and $\pi$ is smooth.

The tangent space $T_pM$ and the cotangent space $T_p^*M$ both have dimension $n$, so they are isomorphic. But there is no isomorphism that comes from the manifold, since the change rules differ. An inner product on each tangent space gives one, and Chapter 7 calls such a choice a Riemannian metric.

The cotangent bundle is the phase space of classical mechanics. For a system whose positions form a manifold $M$, with coordinates $q^i$, the state is a position together with a momentum, and the momentum is a covector $\sum_i p_i \, dq^i$. Hamilton's equations are a vector field on $T^*M$. The volume on classical mechanics, C8, starts from this picture.

::: check chk:tgt-cotangent
1. Compute $df_{(1, 2)}$ for $f(x, y) = x^2 y$, and evaluate it on $\mathbf{v} = (1, -1)$.
2. Write $dx$ in terms of $dr$ and $d\theta$.
3. What is the dimension of $T^*_pM$ for $M = SO(3)$? For $M = T^*S^2$?
:::
