---
title: Jacobi's equation
---

## Two derivatives along a surface

Let $f(s, t)$ be a smooth map from an open set of the plane to $M$, and let $V(s, t) \in T_{f(s, t)}M$ depend smoothly on $s, t$. We write $D_s$ and $D_t$ for the covariant derivatives along the curves $s \mapsto f(s, t)$ and $t \mapsto f(s, t)$. By @eq:lcc-symmetry, $D_s \partial_t f = D_t \partial_s f$. On second derivatives the order matters.

::: lemma lem:jac-commute (Exchange of $D_s$ and $D_t$)
$$ D_s D_t V - D_t D_s V = R(\partial_s f, \partial_t f) V . $$ {#eq:jac-commute}
:::

::: proof
$V$ is a section of the bundle $f^*TM$, and $D_s, D_t$ are the derivatives of the connection $f^*\nabla$ (part 5 of @prop:lcc-induced) in the directions $\partial_s, \partial_t$. The left side is the curvature of $f^*\nabla$ on $\partial_s, \partial_t$, because $[\partial_s, \partial_t] = 0$. Let $\omega$ be the matrix of connection forms of $\nabla$ in a local frame. Then $f^*\nabla$ has the matrix $f^*\omega$, and by @thm:lcc-structure the curvature matrix
$$ d(f^*\omega) + f^*\omega \wedge f^*\omega = f^*(d\omega + \omega \wedge \omega) = f^*\Omega . $$
Its value on $\partial_s, \partial_t$ is $\Omega(\partial_s f, \partial_t f)$, the matrix of $R(\partial_s f, \partial_t f)$.
:::

## The equation

Let $\gamma \colon I \to M$ be a geodesic. For a field $J$ along $\gamma$ write $J' = D_t J$ and $J'' = D_t D_t J$. Let
$$ R_\gamma X = R(X, \gamma') \gamma' . $$ {#eq:jac-r-gamma}
At each $t$ this is a linear map of $T_{\gamma(t)}M$ with $R_\gamma \gamma' = 0$. It is symmetric: by parts 3 and 1 of @prop:rcur-symmetries
$$ \langle R_\gamma X, Y \rangle = R(X, \gamma', \gamma', Y) = R(\gamma', Y, X, \gamma') = R(Y, \gamma', \gamma', X) = \langle X, R_\gamma Y \rangle . $$ {#eq:jac-symmetric}

::: definition def:jac-field (Jacobi field)
A **Jacobi field** along the geodesic $\gamma$ is a smooth vector field $J$ along $\gamma$ with
$$ J'' + R(J, \gamma') \gamma' = 0 . $$ {#eq:jac-equation}
This is the **Jacobi equation along a Riemannian geodesic**.
:::

*The sign.* Let $M$ have the constant curvature $k$, let $|\gamma'| = 1$ and $J \perp \gamma'$. By @eq:rcur-constant, $R(J, \gamma')\gamma' = k \big( \langle \gamma', \gamma' \rangle J - \langle J, \gamma' \rangle \gamma' \big) = kJ$. The equation is $J'' = -kJ$, with the solutions $\sin$ and $\cos$ on the unit sphere, as in @eq:jac-surface.

::: theorem thm:jac-equation (Variation fields are Jacobi fields)
Let $\gamma \colon [a, b] \to M$ be a geodesic.

1. Let $f \colon (-\delta, \delta) \times [a, b] \to M$ be smooth with $f(0, t) = \gamma(t)$, and let each curve $t \mapsto f(s, t)$ be a geodesic. Then $J(t) = \partial_s f(0, t)$ is a Jacobi field.
2. For $u, w \in T_{\gamma(a)}M$ there is exactly one Jacobi field with $J(a) = u$ and $J'(a) = w$. The Jacobi fields along $\gamma$ form a vector space of dimension $2n$.
3. Each Jacobi field along $\gamma$ is the field $\partial_s f(0, \cdot)$ of a family as in part 1.
:::

::: proof
1. We exchange derivatives, first with @eq:lcc-symmetry and then with @eq:jac-commute for $V = \partial_t f$:
$$ D_t D_t \partial_s f = D_t D_s \partial_t f = D_s D_t \partial_t f - R(\partial_s f, \partial_t f) \partial_t f . $$
The curves in $t$ are geodesics, so $D_t \partial_t f = 0$. At $s = 0$ the equation is $J'' = -R(J, \gamma')\gamma'$.

2. Let $E_1, \dots, E_n$ be parallel fields along $\gamma$ that are orthonormal at $a$, and so at each $t$. Write $J = J^i E_i$. Then $J'' = (J^i)'' E_i$, and @eq:jac-equation is the linear system
$$ (J^i)'' + r_{ij}(t) J^j = 0 , \qquad r_{ij} = \langle R_\gamma E_j, E_i \rangle , $$ {#eq:jac-system}
with smooth coefficients on $[a, b]$. As a system of first order for $(J^i, (J^i)')$ it is linear, so it is Lipschitz with one constant on all of $[a, b]$. By @thm:cmap-picard-lindelof there is one solution on $[a, b]$ for each pair of initial values. Sums and multiples of solutions are solutions. So $J \mapsto (J(a), J'(a))$ is a linear isomorphism onto $T_{\gamma(a)}M \times T_{\gamma(a)}M$.

3. Let $J$ be a Jacobi field, and let $\sigma(s)$ be a smooth curve with $\sigma(0) = \gamma(a)$ and $\sigma'(0) = J(a)$. Let $W(s) \in T_{\sigma(s)}M$ be the parallel transport of $\gamma'(a) + s J'(a)$ along $\sigma$ from $0$ to $s$. This is smooth in $s$, with $W(0) = \gamma'(a)$ and $D_s W(0) = J'(a)$. Define
$$ f(s, t) = \gamma_{W(s)}(t - a) . $$ {#eq:jac-family}
By part 2 of @thm:rgeo-geodesic-flow the pairs $(t, v)$ for which $\gamma_v(t)$ exists form an open set, on which $\gamma_v(t)$ is smooth. The set contains the compact set of all $(t - a, W(0))$ with $a \le t \le b$. So it contains $(t - a, W(s))$ for all $t \in [a, b]$ if $|s|$ is small, and $f$ is defined and smooth there.

By part 1, $\partial_s f(0, \cdot)$ is a Jacobi field. Its value at $a$ is $\sigma'(0) = J(a)$. Its derivative there is $D_t \partial_s f = D_s \partial_t f = D_s W(0) = J'(a)$. By part 2 it is $J$.
:::

::: figure fig:jac-variation {fig=g8-jac-variation width=1.0}
A family of geodesics on the surface $z = \frac{1}{4}(x^2 - y^2)$ that starts on a curve $\sigma$, as in @eq:jac-family. The thick curve is $\gamma$. The arrows are the Jacobi field $J$, the velocity in the direction of $s$, multiplied by $0.4$.
:::

## The tangential part

For a Jacobi field $\langle J, \gamma' \rangle'' = \langle J'', \gamma' \rangle = -\langle R_\gamma J, \gamma' \rangle = -\langle J, R_\gamma \gamma' \rangle = 0$. So
$$ \langle J, \gamma' \rangle = \alpha + \beta t , \qquad \alpha, \beta \in \mathbb{R} . $$ {#eq:jac-tangential}
For $|\gamma'| = 1$ the field $(\alpha + \beta t)\gamma'$ is itself a Jacobi field, since its second derivative and $R_\gamma \gamma'$ vanish. The rest $J - (\alpha + \beta t) \gamma'$ is a Jacobi field orthogonal to $\gamma'$. The tangential part comes from a shift and a change of the speed, $f(s, t) = \gamma(t + s(\alpha + \beta t))$. Only the orthogonal part sees curvature.

::: lemma lem:jac-wronskian (A constant for two Jacobi fields)
If $J$ and $V$ are Jacobi fields along the same geodesic, then $\langle J', V \rangle - \langle J, V' \rangle$ is constant.
:::

The derivative of this function is $\langle J'', V \rangle - \langle J, V'' \rangle$, and it vanishes because $R_\gamma$ is symmetric. @exr:jac-wronskian asks for the details. For $n = 2$ and fields $J = xE$, $V = yE$ with a parallel unit field $E \perp \gamma'$ it is the Wronski determinant $x'y - xy'$.

::: check chk:jac-equation
1. On the unit sphere let $E$ be parallel along a unit speed geodesic, with $|E| = 1$ and $E \perp \gamma'$. Find the Jacobi field with $J(0) = E(0)$ and $J'(0) = 0$. From which family of great circles does it come?
2. Which Jacobi fields along $\gamma$ have $J(a) = 0$ and $J'(a) = \gamma'(a)$?
3. What would @eq:jac-equation be with the other sign convention for $R$?
:::
