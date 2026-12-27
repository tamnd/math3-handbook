---
title: Solutions
---

## Check yourself

::: answer chk:cntc-opening
1. We have $\cos\theta \, dx + \sin\theta \, dy = 1$ on $V$ and $0$ on $S$, and $d\theta(S) = 1$, $d\theta(V) = 0$. So $d\alpha(S, V) = 1$. For the second formula, $\sin\theta \, dx \wedge \sin\theta \, d\theta \wedge dy = -\sin^2\theta \, dx \wedge dy \wedge d\theta$, and $-\cos\theta \, dy \wedge \cos\theta \, d\theta \wedge dx = -\cos^2\theta \, dy \wedge d\theta \wedge dx = -\cos^2\theta \, dx \wedge dy \wedge d\theta$. The other two terms are $0$.
2. By @eq:cntc-sideways it ends at $4i$. Each arc has the length $\frac\pi2$, so the path has the length $2\pi$.
3. The skate always moves along the direction $\pm(\cos\theta, \sin\theta)$ of its blade, and $\theta$ is continuous. So the tangent line does not jump. Only the sign of the velocity changes, and this makes a cusp.
:::

::: answer chk:cntc-forms
1. For $\alpha = dz \mp p \, dq$ we have $d\alpha = \pm dq \wedge dp$ and $\alpha \wedge d\alpha = \pm dq \wedge dp \wedge dz$.
2. By @eq:cntc-reeb with $\alpha = e^z\alpha_0$: the vector $e^{-z}(\partial_z - p\,\partial_p)$ has $\alpha = 1$. Moreover $d\alpha = e^z(dz \wedge \alpha_0 + dq \wedge dp) = e^z(-p \, dz \wedge dq + dq \wedge dp)$. On $\partial_z - p\,\partial_p$ this gives $e^z(-p \, dq + p \, dq) = 0$. So this is the Reeb field. It is a multiple of $\partial_z$ exactly where $p = 0$.
3. The lengths are $\sqrt{a^2 + b^2} < 2$ for integers $a$, $b$ without a common divisor. So the directions are $(\pm1, 0)$ and $(0, \pm1)$ with the length $1$, and $(\pm1, \pm1)$ with the length $\sqrt2$.
4. Then $d\alpha = 0$, and $\alpha \wedge (d\alpha)^n = 0$ for $n \ge 1$.
:::

::: answer chk:cntc-symplectization
1. For $n = 1$, $\omega^2 = e^{2s}(ds \wedge \alpha + d\alpha)^2 = e^{2s}\big(2 \, ds \wedge \alpha \wedge d\alpha + (d\alpha)^2\big)$, since $(ds \wedge \alpha)^2 = 0$. The form $(d\alpha)^2$ has the degree $4$ on the manifold $N$ of dimension $3$, so it is $0$.
2. The two circles have the least periods $2$ and $3$. If both coordinates are not $0$, the time must be a multiple of $2$ and of $3$, so the least period is $6$. All orbits are closed.
3. The field $Z + X_K$ is a Liouville field, because $L_{X_K}\omega = 0$. It proves contact type if it is transversal to $S$, for example if $K$ and its derivative are small near $S$. In general it can be tangent to $S$ at some points. But having contact type is a property of $S$: one good field is enough, and $Z$ is one.
4. Such a field would make $\omega = d(i_Z\omega)$ exact. A closed symplectic manifold of positive dimension has no exact symplectic form, as the volume $\int\omega^n$ shows by Stokes' theorem.
:::

::: answer chk:cntc-darboux
1. For $h = q$ the equations @eq:cntc-hamilton-coordinates are $q' = 0$, $p' = 1$, $z' = q$. The flow is $(q, p + t, z + tq)$. For $h = p$ they are $q' = -1$, $p' = 0$, $z' = p - p = 0$, and the flow is $(q - t, p, z)$.
2. If $dh(R) = 0$, then by @eq:cntc-factor the flow $\varphi_t$ of $X_h$ keeps $\alpha$. So it also keeps the field that $\alpha$ determines, $R$. A diffeomorphism that keeps a field commutes with its flow.
3. No, since $\alpha(R) = 1$ at each point.
:::

::: answer chk:cntc-gray
1. Write $C = \cos(2\pi z)$ and $S = \sin(2\pi z)$. Then $d\alpha_t = 2\pi \, dz \wedge (-S \, dx + C \, dy)$. For the field $X_t = \frac{1}{2\pi}(-S \, \partial_x + C \, \partial_y)$ we get $i_{X_t}d\alpha_t = -(S^2 + C^2) \, dz = -dz = -\alpha_t'$, and $g_t = 0$. Also $\alpha_t(X_t) = \frac{1}{2\pi}(-CS + SC) = 0$.
2. Here $\alpha_t' = \alpha_0$ is $0$ on $\xi_t$, so $X_t = 0$. The Reeb field is $R_t = R_0/(1 + t)$, so $g_t = \frac{1}{1 + t}$ and $f_t = \exp\int_0^t\frac{ds}{1 + s} = 1 + t$.
3. In step 2: the equation for $X_t$ has a solution for each $\alpha_t'$ only because $d\alpha_t$ is nondegenerate on $\xi_t$. The Reeb field $R_t$ also needs this.
:::

::: answer chk:cntc-legendrian
1. We have $z' = -2\sin^2t\cos t$ and $pq' = 2\sin t\cos t \cdot (-\sin t)$, and these are equal. The derivative $q' = -\sin t$ is $0$ at $t = 0$ and $t = \pi$, where $q'' = \mp1$. So the cusps are at $(q, z) = (1, 0)$ and $(-1, 0)$.
2. On a closed curve the function $q$ has a maximum, and $q' = 0$ there. This is a cusp in the fronts that we allow, since $q'' \ne 0$.
3. There are six cusps and no crossing, so $\operatorname{tb} = -3$. Each zigzag changes $\operatorname{rot}$ by $\pm1$ (@exr:cntc-stabilize), and the front (a) has $\operatorname{rot} = 0$. So $\operatorname{rot}$ is $-2$, $0$ or $2$, and all three occur.
:::

::: answer chk:cntc-overtwisted
1. $d\eta = -\sin r \, dr \wedge dz + (\sin r + r\cos r) \, dr \wedge d\theta$. So $\eta \wedge d\eta$ is the sum of $\cos r(\sin r + r\cos r) \, dz \wedge dr \wedge d\theta$ and $-r\sin^2r \, d\theta \wedge dr \wedge dz$. With $dz \wedge dr \wedge d\theta = dr \wedge d\theta \wedge dz$ and $d\theta \wedge dr \wedge dz = -dr \wedge d\theta \wedge dz$ the factor is $\sin r\cos r + r$.
2. On these circles $\eta(\partial_\theta) = r\sin r$. For $r = 2\pi$ this is $0$, so the circle is Legendrian. For $r = \frac\pi2$ it is $\frac\pi2$, so the circle is transversal to the planes.
3. For $r < \frac\pi2$ the form $\eta/\cos r = dz + r\tan r \, d\theta$ has the same kernel. The function $\rho(r) = \sqrt{r\tan r} = r\sqrt{\tan r/r}$ is $r$ times a positive smooth function of $r^2$. It increases from $0$ to $\infty$ with a positive derivative. So $(r, \theta, z) \mapsto (\rho(r), \theta, z)$ is a diffeomorphism from the region onto $\mathbb{R}^3$, and it takes the planes to those of $dz + \rho^2 \, d\theta$. This is the standard structure. By @prop:cntc-overtwisted-disc it has no overtwisted disc, if Bennequin's inequality is granted.
:::

::: answer chk:cntc-weinstein
1. On that level $\omega$ restricts to a form that is not exact. So the level does not have contact type, and the field $X_H$ is not a multiple of a Reeb field that comes from a Liouville field.
2. On a ray $z = cu$ with $|u| = 1$ and $c > 0$ we have $H = \pi c^2 + \varepsilon\pi^2c^4u_1^2u_2^2$, where $u_1$, $u_2$ are the values of $q_1$, $q_2$ at $u$. This increases from $0$ to $\infty$ with a positive derivative in $c$. So each ray meets $S_\varepsilon$ in one point $\rho(u)u$, and $\rho$ is smooth by the implicit function theorem.
3. On $S^3$ the form of @ex:cntc-sphere has the closed orbit $(e^{2it}, 0)$. On $T^3$ the form $\alpha_1$ has the closed orbit $(t, 0, 0)$. The case of $\partial E(a, b)$ is again the manifold $S^3$, with another form.
:::

## Exercises

::: solution exr:cntc-first-form
Here $d\alpha = dx \wedge dy$ and $\alpha \wedge d\alpha = dz \wedge dx \wedge dy = dx \wedge dy \wedge dz \ne 0$. The Reeb field is $\partial_z$. The map $q = y$, $p = -x$, $z = z$ is linear and invertible, and it pulls $dz - p \, dq$ back to $dz + x \, dy$.
:::

::: solution exr:cntc-torus-reeb
The Reeb field on the torus $z = c$ is the constant unit vector $(\cos 2\pi c, \sin 2\pi c)$. An orbit is closed with the period $T$ exactly if $T(\cos 2\pi c, \sin 2\pi c)$ is an integer vector. For $c = 0$ the vector is $(1, 0)$, and the least period is $1$. For $c = \frac18$ it is $\frac{1}{\sqrt2}(1, 1)$, and the least period is $\sqrt2$. For $c = \frac{1}{2\pi}$ the slope is $\tan 1$. This number is irrational, a theorem of Lambert that we use without proof. So no orbit on this torus is closed.
:::

::: solution exr:cntc-constant-factor
The kernel $\xi$ stays the same. The field $\frac1fR$ has $f\alpha(\frac1fR) = 1$ and $i_{R/f}d(f\alpha) = i_Rd\alpha = 0$, so it is the Reeb field of $f\alpha$. Its orbits are those of $R$, run through with $1/f$ times the speed. So the periods are multiplied by $|f|$, and for $f < 0$ the direction changes. By @eq:cntc-rescale the form $\alpha \wedge (d\alpha)^n$ is multiplied by $f^{n+1}$.
:::

::: solution exr:cntc-two-points
Let the points be $(q_0, p_0, z_0)$ and $(q_1, p_1, z_1)$. There is exactly one polynomial $g$ of degree at most $3$ with $g(q_i) = z_i$ and $g'(q_i) = p_i$ for $i = 0, 1$. The map that takes a polynomial of degree at most $3$ to these four numbers is linear between spaces of dimension $4$. It is injective, since a polynomial of degree at most $3$ with two double zeros is $0$. The curve $(q, g'(q), g(q))$ is Legendrian and joins the points. If $q_0 = q_1$, the front must turn back. For $0 \le t \le 1$ and $s = 1$ or $s = -1$ put
$$ q = q_0 + st(1 - t) , \qquad p = p_0 + (p_1 - p_0)t + ct(1 - t)(1 - 2t) , $$
and let $z$ be the integral of $pq'$ from $z_0$ on. Its last value is $z_0 + s\big(\frac{c}{30} - \frac{p_1 - p_0}{6}\big)$, so for one $c$ it is $z_1$. The derivative of $q$ is $0$ only at $t = \frac12$. There $p' = -\frac32(p_1 - p_0) - 15s(z_1 - z_0)$. If the points are different, this is not $0$ for at least one sign $s$. So the curve is Legendrian, and its front has one cusp.
:::

::: solution exr:cntc-orientable
Let $n = 2k + 1$. If $\alpha$ and $\alpha'$ are two of the local forms, then $\alpha' = f\alpha$ on the common domain, with a function $f$ without zeros. By @eq:cntc-rescale the volume forms differ by the factor $f^{n+1} = f^{2k+2}$, which is positive, also if $f < 0$. So the local volume forms define the same orientation where they meet, and together they orient the manifold.
:::

::: solution exr:cntc-exact
The form is $\omega = d(e^s\alpha)$. Let $M$ be a closed symplectic submanifold of dimension $2m > 0$. The restriction of $\omega^m$ to $M$ is a volume form, so its integral over $M$ with the orientation of $\omega^m$ is positive. But $\omega^m = d(e^s\alpha \wedge \omega^{m-1})$, and the integral is $0$ by @thm:stk-stokes. This is a contradiction.

The shift $s \mapsto s + 1$ pulls $\omega$ back to $e\,\omega$ and not to $\omega$. So $\omega$ is not a pullback from the quotient $S^1 \times N$.
:::

::: solution exr:cntc-jet
The set is the image of the embedding $\sigma(x) = (x, \beta_x, u(x))$, and it has the dimension $n = \dim Q$. The form $dz - \lambda$ is the contact form of $J^1Q$. We have $\sigma^*dz = du$ and $\sigma^*\lambda = \beta$, by the property of the canonical form that a 1-form pulls $\lambda$ back to itself. So $\sigma^*(dz - \lambda) = du - \beta$. The submanifold is Legendrian exactly if this is $0$.
:::

::: solution exr:cntc-sphere-field
1. The form is $\alpha_z(v) = \frac12\langle iz, v\rangle$. For $R = \frac{2}{r^2}iz$ we have $\alpha(R) = \frac{1}{r^2}|z|^2 = 1$, and $\omega_0(R, v) = \langle iR, v\rangle = -\frac{2}{r^2}\langle z, v\rangle = 0$ for $v$ tangent to $S$. The flow is $z \mapsto e^{2it/r^2}z$. Each orbit has the least period $\pi r^2$, the area of a disc of radius $r$.
2. For $Z' = \sum_j p_j\partial_{p_j}$ we have $i_{Z'}\omega_0 = -\sum_j p_j \, dq_j$, and the derivative of this is $\sum_j dq_j \wedge dp_j = \omega_0$. So $Z'$ is a Liouville field. The derivative of $|z|^2$ along $Z'$ is $2|p|^2$. It is $0$ at the points with $p = 0$, so $Z'$ is not transversal to $S$ there. The form $-\sum_jp_j \, dq_j$ is not a contact form on $S$.
:::

::: solution exr:cntc-tube
On $S$ we have $|J| \le \rho < c$, so $\pi|z_1|^2 > 0$ and the angle $\theta_1 \in \mathbb{R}/\mathbb{Z}$ is defined. The map $z_1 \mapsto (J, \theta_1)$ is a diffeomorphism from $\{0 < \pi|z_1|^2 < 2c\}$ onto $(-c, c) \times \mathbb{R}/\mathbb{Z}$. So $S$ is the product of the circle of $\theta_1$ and the sphere $J^2 + q_2^2 + p_2^2 = \rho^2$.

With $r_1 = |z_1|$ and the angle $2\pi\theta_1$ we get $dq_1 \wedge dp_1 = r_1 \, dr_1 \wedge 2\pi \, d\theta_1 = dJ \wedge d\theta_1$. So $\omega_0 = dJ \wedge d\theta_1 + dq_2 \wedge dp_2$ near $S$. Let
$$ Z = J\partial_J + \tfrac12(q_2\partial_{q_2} + p_2\partial_{p_2}) . $$
Then $i_Z\omega_0 = J \, d\theta_1 + \frac12(q_2 \, dp_2 - p_2 \, dq_2)$, and its derivative is $\omega_0$. The derivative of $J^2 + |z_2|^2$ along $Z$ is $2J^2 + |z_2|^2$, and this is positive on $S$. So $S$ is a regular level, and $Z$ is transversal to it.
:::

::: solution exr:cntc-friction
From @eq:cntc-hamilton-coordinates with $h_p = -p$, $h_q = -V'(q)$ and $h_z = -c$:
$$ q' = p , \qquad p' = -V'(q) - cp , \qquad z' = h + p^2 = \tfrac12p^2 - V(q) - cz . $$
So $q'' = -V'(q) - cq'$, the motion of a mass $1$ with a friction that is proportional to the speed. For $V = -\cos q$ this is the damped pendulum $q'' = -\sin q - cq'$. The energy $\frac12p^2 + V$ has the derivative $-cp^2$.

Here $dh(R) = h_z = -c$ is constant. By @eq:cntc-factor $\varphi_t^*\alpha_0 = e^{-ct}\alpha_0$. The derivative of $h$ along the flow is $dh(R)\,h = -ch$, so $h \circ \varphi_t = e^{-ct}h$.
:::

::: solution exr:cntc-stabilize
Orient the knot so that the piece runs to the right. With the zigzag the curve runs to the right, turns back at a cusp at the right end, runs to the left, and turns at a cusp at the left end. There is no new crossing, and there are two more cusps. By @eq:cntc-tb-front $\operatorname{tb}$ falls by $1$.

Suppose that the curve leaves the first cusp along the lower branch, so this cusp is run through downward. The middle branch then ends at the second cusp. There the last branch is above or below the middle one. If it were above, it would lie between the first and the middle branch near the second cusp, and it runs to the right, beyond the first cusp. There the first and the middle branch are joined, so the last branch would cross one of them. There is no crossing, so the last branch is below. Both cusps are run through downward, and $\operatorname{rot}$ grows by $1$. In the same way, if the first cusp is upward, the second is upward too, and $\operatorname{rot}$ falls by $1$. On a piece that runs to the left the picture is turned by a half turn, and again a zigzag with two downward cusps gives $+1$.
:::

::: solution exr:cntc-rot-one
Take the front with two cusps, oriented so that the lower branch runs to the right. Put a zigzag into the lower branch with two downward cusps, so that the curve runs right, back to the left below, and right again below that. By @exr:cntc-stabilize this gives $\operatorname{rot} = 1$ and $\operatorname{tb} = -2$. The knot is still an unknot, because the front has no crossing, so it is a simple closed curve in the plane apart from its cusps.

A Legendrian unknot with $\operatorname{rot} = 1$ has $\operatorname{tb} \le -1 - 1 = -2$ by @eq:cntc-bennequin with $g = 0$. So $\operatorname{tb} = -1$ is not possible.
:::

::: solution exr:cntc-no-contact-type
The restriction of $\omega$ to $S = T^3$ with the coordinates $x_1$, $x_2$, $x_3$ is $dx_1 \wedge dx_2$. Its kernel is spanned by $\partial_{x_3}$. So the characteristics are the circles on which $x_1$ and $x_2$ are constant.

Suppose that $S$ has contact type, with the field $Z$ near $S$. Then $\omega = d(i_Z\omega)$ near $S$, so $dx_1 \wedge dx_2$ is exact on $S$. By @thm:stk-stokes its integral over the closed surface $\{x_3 = 0\}$ in $S$ is $0$. But this integral is $1$. So there is no such field. All characteristics can be closed without contact type.
:::

::: solution exr:cntc-rational
By @eq:cntc-ellipsoid-flow the flow is $(e^{2\pi it}z_1, e^{\pi it}z_2)$. At the time $2$ it is the identity, so each orbit is closed. If $z_2 = 0$, the least period is $1$, and this is one circle. If $z_2 \ne 0$, then $e^{\pi iT} = 1$ holds first at $T = 2$.

On the set $z_2 \ne 0$ the function $w = z_1/z_2^2$ is constant along the orbits. Let $w \in \mathbb{C}$. The points of $\partial E(1, 2)$ with this value satisfy $z_1 = wz_2^2$ and $\pi|w|^2|z_2|^4 + \frac\pi2|z_2|^2 = 1$. The left side increases with $|z_2|$ from $0$ to $\infty$, so there is exactly one value $|z_2| > 0$. The argument of $z_2$ is free, and the flow runs through all its values. So the points with the value $w$ are exactly one orbit, and the map is a bijection.

Part 2 of @thm:cntc-boothby-wang needs that all orbits have the same least period. A constant factor scales all periods in the same way, so the quotient $2$ of the periods remains. The flow is an action of $\mathbb{R}/2\mathbb{Z}$ that is not free, because the time $1$ fixes the points with $z_2 = 0$.
:::

::: solution exr:cntc-nondegenerate
For the round form the flow is $\varphi_t(z) = e^{2it}z$. Each period $T$ of a closed orbit is a multiple of $\pi$, so $\varphi_T$ is the identity, and $d\varphi_T$ has only the eigenvalue $1$. So no closed orbit is nondegenerate.

Let $a = \pi$ and let $b$ be close to $\pi$ with $a/b$ irrational. By @eq:cntc-sphere-forms the form $f\alpha$ with $f = 1/H_{a,b}$ on $S^3$ corresponds to the ellipsoid $\partial E(a, b)$. On $S^3$ the function $H_{a,b} = |z_1|^2 + \frac\pi b|z_2|^2$ lies between $1$ and $\frac\pi b$. So $|f - 1| < \varepsilon$ if $b$ is close enough to $\pi$.

A diffeomorphism that maps one form to the other keeps the nondegenerate orbits, so we look at $\partial E(a, b)$. Its closed orbits are the two circles, with the periods $ka$ and $kb$ for $k \ge 1$. At a point $x = (z_1, 0)$ the plane $\xi_x$ consists of the vectors $(0, w)$: they are tangent to the ellipsoid, and $\frac12\langle ix, (0, w)\rangle = 0$. There $d\varphi_{ka}$ is the multiplication by $e^{2\pi ika/b}$. This is a rotation with the eigenvalues $e^{\pm2\pi ika/b}$, and they are not $1$, because $ka/b$ is not an integer. In the same way, on the other circle the rotation is by $e^{2\pi ikb/a} \ne 1$. So all closed orbits are nondegenerate, for all periods.
:::

::: solution exr:cntc-torus-covers
1. On $\mathbb{R}^3$ put $C = \cos(2\pi kz)$, $S = \sin(2\pi kz)$ and
$$ q = 2\pi kz , \qquad p = -Sx + Cy , \qquad u = Cx + Sy . $$
Then $du = C \, dx + S \, dy + (-Sx + Cy) \, dq = \alpha_k + p \, dq$. So $\alpha_k = du - p \, dq$. The map $(x, y, z) \mapsto (q, p, u)$ is a diffeomorphism of $\mathbb{R}^3$: for each $z$ the pair $(u, p)$ comes from $(x, y)$ by a rotation.
2. The map $(x, y, z) \mapsto (x, y, kz)$ of $T^3$ is a covering with $k$ sheets, and it pulls $\alpha_1$ back to $\alpha_k$.
3. A diffeomorphism with $\varphi^*\alpha_l = \alpha_k$ maps Reeb orbits to Reeb orbits with the same period. For $\alpha_k$ an orbit has the least period $1$ exactly if $(C, S)$ is an integer vector, so one of $(\pm1, 0)$, $(0, \pm1)$. This happens for $kz \in \frac14\mathbb{Z}$, that is, on $4k$ tori $z = c$. So the set of the points on orbits of least period $1$ has $4k$ components, and $\varphi$ maps the set for $\alpha_k$ onto that for $\alpha_l$. So $4k = 4l$.
4. A contactomorphism only gives $\varphi^*\alpha_l = f\alpha_k$ with a function $f$, and the form $f\alpha_k$ can have a different Reeb flow. So the count of tori says nothing about it. The survey of Geiges states the theorem and names Giroux and Kanda for it [@geiges2006].
:::

::: solution exr:cntc-closed-orbits
The mean is $m = \frac{3}{32}$ for $z_1 = z_2$ and $m = \frac{1}{32}$ for $z_2 = iz_1$.

| Start | $\varepsilon$ | Period minus $1 - \varepsilon m$ | Quotient |
|---|---|---|---|
| $z_1 = z_2$ | $0.1$ | $3.25 \cdot 10^{-4}$ | |
| $z_1 = z_2$ | $0.05$ | $8.33 \cdot 10^{-5}$ | $3.90$ |
| $z_2 = iz_1$ | $0.1$ | $2.90 \cdot 10^{-5}$ | |
| $z_2 = iz_1$ | $0.05$ | $7.29 \cdot 10^{-6}$ | $3.98$ |

The differences fall by a factor close to $4$ when $\varepsilon$ is halved. This is what an error of the order $\varepsilon^2$ gives, and it supports the first order $1 - \varepsilon m$. The test in `examples/G16/contact` does this computation.
:::

::: solution exr:cntc-lean
The value of $\alpha \wedge d\alpha$ on three vectors is $a(u)b(v, w) - a(v)b(u, w) + a(w)b(u, v)$. The terms with $p$ cancel, and what remains is the determinant of the matrix with the rows $u$, $v$, $w$. This is the formula $\alpha \wedge d\alpha = dq \wedge dp \wedge dz$.

```lean
example (p : ℝ) (u v w : Fin 3 → ℝ)
    (h : (Matrix.of ![u, v, w]).det ≠ 0) :
    let a := fun x : Fin 3 → ℝ => x 2 - p * x 0
    let b := fun x y : Fin 3 → ℝ => x 0 * y 1 - x 1 * y 0
    a u * b v w - a v * b u w + a w * b u v ≠ 0 := by
  intro a b
  have e : a u * b v w - a v * b u w + a w * b u v = (Matrix.of ![u, v, w]).det := by
    rw [Matrix.det_fin_three]
    simp [a, b]
    ring
  rw [e]
  exact h
```
:::
