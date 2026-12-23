---
title: The star operator and the inner product
---

On a Riemann surface lengths of tangent vectors have no meaning, but angles do, since transition maps are conformal. That is enough to turn a covector by a right angle and to define the integral of $|\omega|^2$ over the surface.

## The star operator on 1-forms

On an oriented inner product space of dimension $n$ the [[hodge-star]] maps $\Lambda^k V$ to $\Lambda^{n - k} V$ (@def:wedge-hodge-star). For $n = 2$ and $k = 1$, let $e_1, e_2$ be a positive orthonormal basis. Then $\star e_1 = e_2$ and $\star e_2 = - e_1$: the star is the rotation by $+\pi/2$. This needs angles and an orientation, and no lengths (@fig:sdf-star).

::: definition def:sdf-star (Star operator) {lean="none: Mathlib has no differential forms on a manifold, so it has no star operator on them"}
Let $X$ be a Riemann surface. The *star operator* maps a $1$-form $\omega$ on $X$ to the $1$-form $\star \omega$ that is, in each chart $z = x + iy$,
$$ \star (P \, dx + Q \, dy) = - Q \, dx + P \, dy . $$ {#eq:sdf-star}
By @prop:sdf-star-conformal it does not depend on the chart.
:::

So $\star dx = dy$ and $\star dy = - dx$, $\star \star = -1$, and $\star$ is linear over the smooth functions. By linearity
$$ \star dz = dy - i \, dx = - i \, dz , \qquad \star d\bar{z} = dy + i \, dx = i \, d\bar{z} . $$ {#eq:sdf-star-dz}

::: proposition prop:sdf-star-conformal (The star depends only on the complex structure) {lean="none: the statement uses the star operator on forms on a surface, which Mathlib does not have"}
1. The form $\star \omega$ of @eq:sdf-star is the same in all charts. It is $- i \, \omega^{1,0} + i \, \omega^{0,1}$.
2. For a holomorphic map $F \colon X \to Y$, $F^*(\star \omega) = \star F^* \omega$.
3. Let $m$ be a Riemannian metric on $X$ that is $\lambda \, (dx^2 + dy^2)$ with a function $\lambda > 0$ in each chart. The Hodge star of $m$ on covectors is $\star$.
:::

::: proof
1. By @eq:sdf-star-dz, $\star$ multiplies the forms of type $(1, 0)$ by $-i$ and those of type $(0, 1)$ by $i$. The two parts of $\omega$ do not depend on the chart.
2. $F^*$ keeps the types, so this follows from part 1.
3. For $m$ the covectors $\sqrt{\lambda} \, dx$ and $\sqrt{\lambda} \, dy$ form a positive orthonormal basis. So the Hodge star maps $\sqrt{\lambda} \, dx$ to $\sqrt{\lambda} \, dy$ and $\sqrt{\lambda} \, dy$ to $- \sqrt{\lambda} \, dx$. Dividing by $\sqrt{\lambda}$ gives @eq:sdf-star.
:::

::: figure fig:sdf-star {fig=g6-sdf-star width=0.9}
The star operator turns each covector $P \, dx + Q \, dy$, drawn as the arrow $(P, Q)$, by a right angle. (a) The form $\omega = x \, dx + y \, dy$ at eight points, with $\star \omega = - y \, dx + x \, dy$ in the accent colour. (b) The same two forms in the chart $w = z^2/2$ of a quarter plane. The right angles stay.
:::

For a real function $f$ in a chart, $\star df = - f_y \, dx + f_x \, dy$. So $d \star df = (f_{xx} + f_{yy}) \, dx \wedge dy$, which by @eq:sdf-laplace is $2 i \, \partial \bar{\partial} f$. So $f$ is harmonic when $\star df$ is closed.

## The inner product

Let $\omega = P \, dx + Q \, dy$ and $\eta = R \, dx + S \, dy$ be $1$-forms, with complex coefficients. Then $\star \bar{\eta} = - \bar{S} \, dx + \bar{R} \, dy$, and
$$ \omega \wedge \star \bar{\eta} = (P \bar{R} + Q \bar{S}) \, dx \wedge dy . $$ {#eq:sdf-pointwise}

::: definition def:sdf-inner-product (Inner product of 1-forms) {lean="none: the definition integrates 2-forms over the surface, and Mathlib has no differential forms on a manifold"}
Let $X$ be a Riemann surface. For smooth $1$-forms $\omega$ and $\eta$ on $X$ with compact support,
$$ \langle \omega, \eta \rangle = \int_X \omega \wedge \star \bar{\eta} , \qquad \| \omega \| = \sqrt{\langle \omega, \omega \rangle} . $$ {#eq:sdf-inner-product}
:::

If $X$ is compact, every form has compact support, and the inner product is defined for all smooth $1$-forms on $X$. By @eq:sdf-pointwise it is linear in $\omega$, $\langle \eta, \omega \rangle = \overline{\langle \omega, \eta \rangle}$, and $\langle \omega, \omega \rangle$ is locally the integral of $(|P|^2 + |Q|^2) \, dx \wedge dy$. Charts are positive, so $\langle \omega, \omega \rangle \geq 0$. It is $0$ only for $\omega = 0$, since the integrand is continuous. So this is an inner product on the space of smooth $1$-forms with compact support. Chapter 4 completes it. For a real function $f$ with compact support in a chart, $\| df \|^2 = \int (f_x^2 + f_y^2) \, dx \, dy$, the Dirichlet integral. The star keeps the inner product, $\langle \star \omega, \star \eta \rangle = \langle \omega, \eta \rangle$, since it takes $(P, Q)$ to $(-Q, P)$.

::: theorem thm:sdf-positivity (Positivity) {lean="none: the statement uses the inner product of 1-forms on a surface, which Mathlib does not have"}
Let $\omega$ be a smooth $1$-form of type $(1, 0)$ with compact support on a Riemann surface $X$. Then
$$ \| \omega \|^2 = i \int_X \omega \wedge \bar{\omega} . $$ {#eq:sdf-positivity}
If $X$ is compact and $\omega \neq 0$ is a holomorphic differential on $X$, then $i \int_X \omega \wedge \bar{\omega} > 0$.
:::

::: proof
The form $\bar{\omega}$ has type $(0, 1)$, so $\star \bar{\omega} = i \bar{\omega}$ by @prop:sdf-star-conformal. This gives @eq:sdf-positivity. If $X$ is compact, each holomorphic differential is smooth with compact support, so $\| \omega \|^2 > 0$ for $\omega \neq 0$.
:::

In a chart, with $\omega = f \, dz$, @eq:sdf-area gives $i \, \omega \wedge \bar{\omega} = 2 |f|^2 \, dx \wedge dy$.

::: proposition prop:sdf-orthogonal (Orthogonality of the types) {lean="none: the statement uses the inner product of 1-forms on a surface, which Mathlib does not have"}
Let $\omega$ have type $(1, 0)$ and $\eta$ type $(0, 1)$, both smooth with compact support on $X$. Then $\langle \omega, \eta \rangle = 0$. In particular, on a compact surface the holomorphic differentials are orthogonal to the *antiholomorphic* differentials, the forms $\bar{\theta}$ with $\theta \in \Omega(X)$.
:::

::: proof
The form $\bar{\eta}$ has type $(1, 0)$, so $\star \bar{\eta} = - i \bar{\eta}$ has type $(1, 0)$ too. The wedge product of two forms of type $(1, 0)$ is $0$.
:::

So on a compact surface $\Omega(X) \cap \overline{\Omega(X)} = 0$, and the sum $\Omega(X) \oplus \overline{\Omega(X)}$ consists of closed forms. @exr:sdf-upper-bound shows that no nonzero form in this sum is $dF$ for a smooth function $F$. Chapter 4 proves that the sum fills all of the first cohomology with complex coefficients.

::: example ex:sdf-norms (Norms on two surfaces)
On $X = \mathbb{C}/\Lambda$, $\| dz \|^2 = 2 \int_X dx \wedge dy$, twice the area of a period parallelogram. For $\Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2$ with $\operatorname{Im}(\omega_2/\omega_1) > 0$ this is $2 \operatorname{Im}(\bar{\omega}_1 \omega_2)$. So the norm is given by the periods, which Chapter 7 extends to all compact surfaces.

On $y^2 = x^5 - 1$ let $\zeta = e^{2 \pi i/5}$ and $\sigma(x, y) = (\zeta x, y)$, an automorphism of the affine curve. It extends to $\infty$, where it reads $(u, v) \mapsto (\zeta^{-1} u, \zeta^{-3} v)$. Let $\omega = dx/y$ and $\eta = x \, dx/y$. Then $\sigma^* \omega = \zeta \omega$ and $\sigma^* \eta = \zeta^2 \eta$. Since $\sigma$ is biholomorphic, it keeps the inner product by @prop:sdf-star-conformal. So $\langle \omega, \eta \rangle = \zeta \, \overline{\zeta^2} \, \langle \omega, \eta \rangle = \zeta^{-1} \langle \omega, \eta \rangle$, and $\langle \omega, \eta \rangle = 0$.
:::

::: check chk:sdf-star
1. Compute $\star (dz/z)$ on $\mathbb{C} \setminus \{ 0 \}$ in polar coordinates, and read off $\star (dr/r)$ and $\star d\theta$.
2. Let $\omega = P \, dx + Q \, dy$ be real. Show that $\omega + i \star \omega$ has type $(1, 0)$, and find it as a multiple of $dz$.
3. Find $\| dx \|$ and $\langle dx, dz \rangle$ on the square torus $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$.
:::
