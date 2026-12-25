---
title: Vector fields on manifolds
---

In N2 a vector field on an open set $U$ of $\mathbb{R}^n$ is a map $U \to \mathbb{R}^n$ (@def:vector-field): we attach the vector $\mathbf{F}(\mathbf{p})$ to the point $\mathbf{p}$. On a manifold the vector at $p$ must lie in the tangent space $T_pM$, and these spaces differ from point to point. The tangent bundle $TM$ of @def:tgt-tangent-bundle collects them into one manifold, so a field is a map into $TM$.

::: definition def:vff-vector-field (Vector field)
Let $M$ be a smooth manifold with the tangent bundle $\pi \colon TM \to M$. A **vector field on a manifold** $M$ is a map $X \colon M \to TM$ with $\pi \circ X = \mathrm{id}_M$. So $X$ assigns to each point $p$ a tangent vector $X_p \in T_pM$. It is a **smooth vector field** when $X$ is smooth as a map between the manifolds $M$ and $TM$. The smooth vector fields on $M$ form a vector space $\mathfrak{X}(M)$.
:::

::: lean def:vff-vector-field
:::

The sum and the multiples are taken at each point: $(X + Y)_p = X_p + Y_p$ and $(cX)_p = c X_p$. We may also multiply by a smooth function, $(fX)_p = f(p) X_p$. A point with $X_p = 0$ is a zero of $X$. A field without zeros is called nowhere zero.

In a chart $(U, (x^i))$ each $X_p$ with $p \in U$ has components, by @eq:tgt-components:
$$ X_p = \sum_{i=1}^n X^i(p) \, \frac{\partial}{\partial x^i}\Big|_p , \qquad X^i(p) = X_p(x^i) . $$ {#eq:vff-components}
The functions $X^i \colon U \to \mathbb{R}$ are the component functions of $X$ in the chart. In the natural chart @eq:tgt-natural-chart of $TM$, the local representative of $X$ is $\mathbf{x} \mapsto (\mathbf{x}, X^1, \dots, X^n)$, with the components written as functions of $\mathbf{x}$. So $X$ is smooth exactly when its component functions are smooth in every chart of an atlas. On an open set of $\mathbb{R}^n$ with the identity chart, a smooth vector field is a smooth vector field of N2.

## First examples

::: example ex:vff-coordinate-fields (Coordinate fields)
Let $(U, (x^i))$ be a smooth chart of $M$. The open set $U$ is a manifold, and $p \mapsto \partial/\partial x^i|_p$ is a smooth vector field on $U$, with the components $X^j = \delta^j_i$ for $j = 1, \dots, n$. It is the coordinate vector field $\partial/\partial x^i$. Every field on $U$ is $X = \sum_i X^i \, \partial/\partial x^i$, by @eq:vff-components. A coordinate field lives on $U$ only, and whether it extends beyond $U$ is a real question. On $S^2$ the field $\partial/\partial u^1$ of the chart $\varphi_N$ extends to a smooth field on all of $S^2$, with the value $0$ at the north pole, as @exr:vff-stereographic-coordinate shows.
:::

::: example ex:vff-circle (The rotation field of the circle)
On $S^1$, let $\partial_\theta|_p$ be the velocity at $0$ of the curve $t \mapsto (\cos(\theta + t), \sin(\theta + t))$, for $p = (\cos\theta, \sin\theta)$, as in @ex:tgt-circle-bundle. In each angle chart this field is the coordinate field $\partial/\partial\theta$, with the component $1$. So $\partial_\theta$ is a smooth vector field on $S^1$ with no zero. As a vector of $\mathbb{R}^2$ it is $(-y, x)$ at $(x, y)$, the field of panel (a) of @fig:vff-odd-sphere.
:::

Many fields on manifolds in $\mathbb{R}^N$ come from fields of $\mathbb{R}^N$. Let $M \subseteq \mathbb{R}^N$ be an embedded submanifold (@def:sie-embedded-submanifold). By @prop:sie-tangent-subspace, each $T_pM$ is a subspace of $T_p\mathbb{R}^N = \mathbb{R}^N$, the space of the velocities of the curves in $M$ through $p$.

::: proposition prop:vff-restriction (Restricting a field of the surrounding space) {lean="none: this library has not stated it yet"}
Let $M \subseteq \mathbb{R}^N$ be an embedded submanifold, and let $V \colon W \to \mathbb{R}^N$ be a smooth vector field on an open set $W \supseteq M$ with $V(p) \in T_pM$ for each $p \in M$. Then $p \mapsto V(p)$ is a smooth vector field on $M$.
:::

::: proof
Let $\varphi$ be a chart of $M$ with the inverse $\psi = \varphi^{-1} \colon U' \to M \subseteq \mathbb{R}^N$. Then $\psi$ is smooth into $\mathbb{R}^N$, and $d\psi$ sends $\partial/\partial u^i$ to the column $\partial\psi/\partial u^i$ of $D\psi$. These columns are a basis of $T_{\psi(\mathbf{u})}M$, so $D\psi(\mathbf{u})$ has rank $n$. The vector $V(\psi(\mathbf{u}))$ lies in this tangent space, so $V(\psi(\mathbf{u})) = D\psi(\mathbf{u}) \, \mathbf{c}(\mathbf{u})$ for exactly one $\mathbf{c}(\mathbf{u}) \in \mathbb{R}^n$, namely
$$ \mathbf{c}(\mathbf{u}) = \big( D\psi^{\mathsf T} D\psi \big)^{-1} D\psi^{\mathsf T} \, V(\psi(\mathbf{u})) . $$
The matrix $D\psi^{\mathsf T} D\psi$ is invertible, since $D\psi$ has rank $n$. So $\mathbf{c}$ is smooth, and its entries are the component functions of the field in the chart $\varphi$.
:::

::: example ex:vff-sphere-rotation (The rotation field of the sphere)
Let $Z(x, y, z) = (-y, x, 0)$ on $\mathbb{R}^3$. At $p \in S^2$ we have $p \cdot Z(p) = -xy + yx = 0$, so $Z(p)$ lies in $T_pS^2 = p^\perp$. By @prop:vff-restriction, $Z$ is a smooth vector field on $S^2$, the field of panel (a) of @fig:vff-opening. Its length is $\sqrt{x^2 + y^2}$, so its only zeros are the poles $(0, 0, \pm 1)$. In the same way $X(x, y, z) = (0, -z, y)$ and $Y(x, y, z) = (z, 0, -x)$ are fields on $S^2$ that turn the sphere about the $x$-axis and the $y$-axis.
:::

::: example ex:vff-torus-fields (Constant fields on the torus)
Let $T^2$ be the torus of revolution @eq:smf-torus with the angle charts of @ex:smf-torus. Two angle charts differ by a translation by a multiple of $2\pi$ in each angle, whose Jacobian matrix is the identity. So for constants $a$ and $b$ the field $a \, \partial/\partial u + b \, \partial/\partial v$ is the same in every angle chart, and it is a smooth vector field on $T^2$. It has no zero if $(a, b) \ne (0, 0)$. Panel (b) of @fig:vff-opening shows the case $a = 1$, $b = \frac12$. As a vector of $\mathbb{R}^3$ it is $a \, \mathbf{x}_u + b \, \mathbf{x}_v$.
:::

## Nowhere zero fields on odd spheres

The circle and the torus carry fields without zeros. So does every sphere of odd dimension.

::: proposition prop:vff-odd-spheres (Odd spheres) {lean="none: this library has not stated it yet"}
On $S^{2n - 1} \subseteq \mathbb{R}^{2n}$ the field
$$ X(x_1, x_2, \dots, x_{2n - 1}, x_{2n}) = (-x_2, x_1, \dots, -x_{2n}, x_{2n - 1}) $$ {#eq:vff-odd-field}
is a smooth vector field with $\lVert X(p) \rVert = 1$ at each point. In particular it has no zero.
:::

::: proof
The map $X$ is linear on $\mathbb{R}^{2n}$, so it is smooth. At $p \in S^{2n - 1}$ the terms of $p \cdot X(p)$ cancel in pairs, $-x_1 x_2 + x_2 x_1 = 0$ and so on. So $X(p) \in p^\perp = T_pS^{2n - 1}$, and @prop:vff-restriction applies. The length of $X(p)$ is the length of $p$, which is $1$.
:::

With $z_k = x_{2k - 1} + i x_{2k}$, the field @eq:vff-odd-field is the multiplication by $i$ on $\mathbb{C}^n$. For $n = 1$ it is the rotation field of the circle. For $n = 2$ it is the field $(-x_2, x_1, -x_4, x_3)$ on $S^3$, which we call the Hopf field. Its curves are the circles $t \mapsto e^{it} z$, the fibres of the Hopf map of @prop:sie-hopf-map. @fig:vff-odd-sphere draws them in the stereographic view of $S^3$, where they become linked circles.

::: figure fig:vff-odd-sphere {fig=g4-vff-odd-sphere width=1.0}
(a) The rotation field of $S^1$, the case $n = 1$ of @eq:vff-odd-field. (b) The Hopf field on $S^3$, the case $n = 2$, after the stereographic projection from $(0, 0, 0, 1)$ into $\mathbb{R}^3$. The arrows lie along five circles $t \mapsto e^{it}z$. Each pair of these circles is linked.
:::

On an even sphere this idea fails, since $\mathbb{R}^{2n + 1}$ has odd dimension and is not a complex space. G3 proved that every field on $S^2$ has a zero, the last section of this chapter recalls that theorem, and Chapter 10 proves it for every even sphere.

## Fields as derivations

A tangent vector differentiates functions at one point. A field differentiates them at all points at once. For $f \in C^\infty(M)$ define the function
$$ (Xf)(p) = X_p f . $$ {#eq:vff-xf}
In a chart, @eq:vff-components and the definition of $\partial/\partial x^i$ give $Xf = \sum_i X^i \, \partial \hat{f}/\partial x^i$, where $\hat{f} = f \circ \varphi^{-1}$ and the partial derivatives are evaluated at $\varphi(p)$. On $S^2$, the rotation field of @ex:vff-sphere-rotation applied to $f(x, y, z) = x$ gives $Zf = -y$. As a point $(\cos\theta, \sin\theta)$ of the equator turns to $(\cos(\theta + t), \sin(\theta + t))$, its first coordinate has the derivative $-\sin\theta = -y$ at $t = 0$.

::: proposition prop:vff-derivation (Fields are derivations) {lean="none: this library has not stated it yet"}
Let $X$ be a smooth vector field on $M$.

1. For $f \in C^\infty(M)$, the function $Xf$ is smooth. The map $f \mapsto Xf$ is linear on $C^\infty(M)$ and obeys $X(fg) = f \, Xg + g \, Xf$.
2. Conversely, let $D \colon C^\infty(M) \to C^\infty(M)$ be linear with $D(fg) = f \, Dg + g \, Df$. Then there is exactly one smooth vector field $X$ with $Xf = Df$ for each $f$.
:::

::: proof
1. In a chart, $Xf = \sum_i X^i \, \partial \hat{f}/\partial x^i$ is a sum of products of smooth functions. The rule for $fg$ is @eq:tgt-leibniz at each point.
2. For $p \in M$, the map $X_p f = (Df)(p)$ is linear and satisfies $X_p(fg) = f(p) X_p g + g(p) X_p f$. So $X_p$ is a derivation at $p$, a vector of $T_pM$. This defines $X$, and it is unique since $X_p f$ is given for each $f$. To see that $X$ is smooth, take a chart $(U, (x^i))$ and a point $q \in U$. By @lem:tgt-bump there is a $\beta \in C^\infty(M)$ with support in $U$ that is $1$ on a neighbourhood $U_0$ of $q$. The functions $\beta x^i$ extend by $0$ to smooth functions on $M$. For $p \in U_0$, the function $\beta x^i$ agrees with $x^i$ near $p$, so by @prop:tgt-local the component $X^i(p) = X_p(x^i)$ equals $X_p(\beta x^i) = D(\beta x^i)(p)$. This is smooth in $p$, so the components are smooth near $q$.
:::

So we may treat a smooth field as a derivation of the algebra $C^\infty(M)$, and we write both as $X$. This view gives the Lie bracket of @sec:vff-bracket.

::: check chk:vff-fields
1. Is $(x, y, z) \mapsto (y, -x, 1)$ tangent to $S^2$ at each point? Is $(x, y, z) \mapsto (-z, 0, x)$?
2. Write the field $\partial/\partial u$ of the torus @eq:smf-torus as a vector of $\mathbb{R}^3$, and find its length.
3. For the field $Z$ of @ex:vff-sphere-rotation and $f(x, y, z) = xy$, compute $Zf$.
:::
