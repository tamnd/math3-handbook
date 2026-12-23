---
title: The Poincaré lemma
---

Each exact form is closed. This section asks for the converse. The answer depends on the shape of the set $U$, as it did for closed fields in Chapter 12.

## A closed form that is not exact

On $U = \mathbb{R}^2 \setminus \{\mathbf{0}\}$, let $d\theta$ be the 1-form of the angle field of @def:angle-field:
$$ d\theta = \frac{-y \, dx + x \, dy}{x^2 + y^2} . $$ {#eq:df-angle-form}
The name says that near each point it is the differential of a polar angle $\theta$. It is closed: $d(d\theta) = \big( \partial_x \frac{x}{x^2 + y^2} + \partial_y \frac{y}{x^2 + y^2} \big) \, dx \wedge dy = 0$. It is not exact. Let $c(t) = (\cos 2\pi t, \sin 2\pi t)$ be the unit circle as a singular 1-cube. Then $\int_c d\theta = \int_0^1 2\pi \, dt = 2\pi$. If $d\theta = df$ for a function $f$ on $U$, then @thm:stokes-cube would give $\int_c df = f(c(1)) - f(c(0)) = 0$, since $c(1) = c(0)$. This is @prop:angle-form-not-exact in the language of forms. @fig:df-closed-not-exact draws $d\theta$ as a stack of level lines, as in @fig:df-one-form-levels. The level lines are rays from the origin, and they do not fit together into the level curves of one function on $U$.

::: figure fig:df-closed-not-exact {fig=n2-closed-not-exact width=0.55}
The angle form $d\theta$ on the plane without the origin, drawn as the rays $\theta = 2\pi j / 16$. Near each point the rays are the level lines of a polar angle. The unit circle crosses all 16 rays, and $\int d\theta = 2\pi$ around it. A function $\theta$ with $d\theta$ as its differential would increase by $2\pi$ along the circle, so it would jump somewhere, as along the dashed ray.
:::

## Star-shaped sets

Recall from @def:star-shaped that $U$ is star-shaped with respect to $\mathbf{c}$ if the segment from $\mathbf{c}$ to each point of $U$ lies in $U$. Move $\mathbf{c}$ to the origin. For a $k$-form $\omega$ on $U$ with $k \ge 1$, define the $(k - 1)$-form $K\omega$ by
$$ (K\omega)(\mathbf{x})(\mathbf{v}_1, \dots, \mathbf{v}_{k-1}) = \int_0^1 t^{k-1} \, \omega(t\mathbf{x})(\mathbf{x}, \mathbf{v}_1, \dots, \mathbf{v}_{k-1}) \, dt . $$ {#eq:df-cone}
For $k = 1$, $K\omega(\mathbf{x}) = \int_0^1 \omega(t\mathbf{x})(\mathbf{x}) \, dt$ is the integral of $\omega$ along the segment from $\mathbf{0}$ to $\mathbf{x}$, the potential of @eq:li-poincare. For larger $k$ there is a picture, the cone construction of @fig:df-star-shaped-homotopy. Let $s$ be a singular $(k - 1)$-cube in $U$, and let $C(t, \mathbf{u}) = t \, s(\mathbf{u})$ be the cone over $s$ with the tip at the origin, a singular $k$-cube. The derivative of $C$ takes $\mathbf{e}_1$ to $s(\mathbf{u})$ and the other basis vectors to $t$ times the partial derivatives of $s$. By @eq:df-pullback-value this gives $\int_s K\omega = \int_C \omega$. So $K\omega$ measures a piece of dimension $k - 1$ by the integral of $\omega$ over the cone on that piece.

::: figure fig:df-star-shaped-homotopy {fig=n2-star-shaped-homotopy width=0.6}
A set that is star-shaped with respect to the origin, a curve $s$ inside it, and the cone $C(t, u) = t \, s(u)$ over $s$, filled with the segments from the origin to the points of $s$. The operator $K$ of @eq:df-cone turns a 2-form $\omega$ into the 1-form whose integral along $s$ is the integral of $\omega$ over the cone.
:::

::: theorem thm:poincare-lemma-forms (Poincaré lemma) {lean="none: the proof needs differentiation under the integral sign for the operator K, and it is long"}
Let $U \subseteq \mathbb{R}^n$ be open and star-shaped with respect to $\mathbf{0}$, and let $\omega$ be a $k$-form on $U$ with $k \ge 1$. Then
$$ \omega = d(K\omega) + K(d\omega) . $$ {#eq:df-homotopy-formula}
In particular, each closed $k$-form on $U$ is exact: $\omega = d(K\omega)$.
:::

We do not prove the formula here. For $k = 1$ it is @thm:poincare-lemma of Chapter 12, and @exr:df-poincare-one rewrites that proof with forms. The case of general $k$ is @exr:df-poincare-k. The proof differentiates under the integral sign in @eq:df-cone, as in Chapter 12, and the only new work is the bookkeeping of the signs.

In $\mathbb{R}^3$, with the dictionary of @fig:df-forms-table, the lemma gives three statements on a star-shaped open set. A field with curl $\mathbf{0}$ is a gradient. A field with divergence 0 is the curl of a field, its vector potential, which extends @prop:sg-vector-potential from boxes to star-shaped sets. Each function is the divergence of a field, because each 3-form on $\mathbb{R}^3$ is closed.

## Where the holes are

On a set that is not star-shaped, a closed form need not be exact. The angle form shows this for the plane without a point. In $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ the flux form of the inverse square field $\mathbf{x} / \lVert \mathbf{x} \rVert^3$ is closed, since the field has divergence 0. But its flux through the unit sphere is $4\pi$ (@ex:surf-inverse-square), and @exr:df-sphere-not-exact shows that it is not exact. The closed $k$-forms modulo the exact $k$-forms on a set measure its holes of dimension $k$. The volume G4 Manifolds builds on this idea: it defines forms on curved spaces, proves Stokes's theorem for manifolds with a boundary, and computes these spaces of forms for spheres and tori.

::: check chk:df-poincare
1. Let $\omega = dx \wedge dy$ on $\mathbb{R}^2$. Use @eq:df-cone to compute $K\omega$, and check that $d(K\omega) = \omega$.
2. Let $U$ be the plane without the closed half line $\{(x, 0) : x \le 0\}$. Is $d\theta$ exact on $U$? Give a function $f$ with $df = d\theta$ on $U$, or a reason.
:::
