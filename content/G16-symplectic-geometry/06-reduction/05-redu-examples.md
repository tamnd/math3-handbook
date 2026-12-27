---
title: Examples
---

We reduce spaces of matrices, a cotangent bundle and a product of spheres. The last case gives the space of all polygons in space with given side lengths.

## Grassmannians

::: example ex:redu-grassmannian (Planes as a reduced space)
The group $U(k)$ acts on the space $\mathbb{C}^{n \times k}$ of the $n \times k$ matrices by $g \cdot Z = Zg^{-1}$, with the moment map $\mu(Z) = -Z^*Z$ (@ex:momt-unitary). The coadjoint action is the conjugation of Hermitian matrices, so $-I$ is a central value. Its level is
$$ \mu^{-1}(-I) = \{ Z : Z^*Z = I \} , $$ {#eq:redu-stiefel}
the set of the matrices with orthonormal columns. If $Zg^{-1} = Z$, then multiplication by $Z^*$ gives $g = I$. So the action on the level is free. Two such matrices have the same column space exactly if they lie in one orbit. So the reduced space is the set of the complex $k$-planes in $\mathbb{C}^n$, the [[grassmannian|Grassmannian]] $\operatorname{Gr}(k, n)$. Its dimension is $2nk - 2k^2 = 2k(n - k)$. For $k = 1$ this is $\mathbb{C}P^{n-1}$ with $\omega_{\mathrm{FS}}$, since the level is the unit sphere.
:::

## Cotangent bundles

Let $G$ act on a manifold $Q$. The lifted action on $T^*Q$ has the moment map $\mu_\xi(q, p) = p(\xi_Q(q))$ (@eq:momt-lifted).

::: theorem thm:redu-cotangent (Reduction of a cotangent bundle) {lean="none: Mathlib has no symplectic form on a cotangent bundle"}
Let a compact Lie group $G$ act freely on $Q$, and let $\rho \colon Q \to Q/G$ be the projection. Then $T^*Q//G$ is symplectomorphic to $T^*(Q/G)$ with its canonical form. More exactly, a covector $p$ at $q$ with $\mu(q, p) = 0$ is $p = \bar p \circ d\rho_q$ for exactly one covector $\bar p$ at $\rho(q)$. The map $\Psi(q, p) = (\rho(q), \bar p)$ from $\mu^{-1}(0)$ onto $T^*(Q/G)$ induces the symplectomorphism, and it satisfies
$$ \Psi^*\bar\lambda = \iota^*\lambda $$ {#eq:redu-cotangent}
for the tautological forms $\lambda$ of $Q$ and $\bar\lambda$ of $Q/G$.
:::

::: proof
The lifted action moves the point $q$ of $(q, p)$ as $G$ does on $Q$, so it is free. We have $\mu(q, p) = 0$ exactly if $p$ is $0$ on all vectors $\xi_Q(q)$, that is, on the kernel of $d\rho_q$. So $\bar p$ exists and is unique.

By @eq:redu-local-product we may assume $Q = G \times V$ and $\rho(g, v) = v$ near an orbit. A covector of $G \times V$ is a pair of a covector of $G$ and a covector $\bar p$ of $V$. The level $\mu = 0$ consists of the pairs whose first part is $0$. So it is $G \times T^*V$, and $\Psi$ is the projection to $T^*V$. This is a surjective submersion. The lift of $(g, v) \mapsto (hg, v)$ acts on the level by $(g, v, \bar p) \mapsto (hg, v, \bar p)$. So the fibers of $\Psi$ are the orbits of $G$. Both $\Psi$ and $\pi$ are surjective submersions with the same fibers, so by @cor:sie-characteristic $\Psi$ induces a diffeomorphism from $\mu^{-1}(0)/G$ to $T^*(Q/G)$.

Let $\tau$ and $\bar\tau$ be the projections of the two cotangent bundles. Then $\bar\tau \circ \Psi = \rho \circ \tau$. For a tangent vector $a$ of the level at $(q, p)$
$$ \bar\lambda(d\Psi\,a) = \bar p(d\bar\tau\,d\Psi\,a) = \bar p(d\rho\,d\tau\,a) = p(d\tau\,a) = \lambda(a) . $$
This is @eq:redu-cotangent. We apply $-d$ to it. The form that $-d\bar\lambda$ gives on the quotient satisfies @eq:redu-reduced-form, so it is the reduced form.
:::

The two bodies of @sec:redu-opening are the case $Q = \mathbb{R}^6$ with the translations, and $Q/G = \mathbb{R}^3$ is the space of the relative positions. If $G$ acts on itself by left translations, the quotient is a point, so $T^*G//G$ is a point.

## Polygons in space

Let $l_1, \dots, l_n > 0$, $n \ge 3$. A closed polygon in $\mathbb{R}^3$ with these side lengths, up to translations, is a list of side vectors
$$ u = (u_1, \dots, u_n) , \qquad \lvert u_j\rvert = l_j , \qquad u_1 + \dots + u_n = 0 . $$ {#eq:redu-polygon}
Let $S_j$ be the sphere of radius $l_j$ around the origin, with the form of @ex:momt-so3. It is a coadjoint orbit of $SO(3)$ with the area $4\pi l_j$, and its moment map is the inclusion $S_j \to \mathbb{R}^3$. The rotations act on $M = S_1 \times \dots \times S_n$, and the moment map is the sum $\mu(u) = u_1 + \dots + u_n$ (@exr:momt-products). So the closed polygons are the level $\mu = 0$. The **polygon space** is
$$ \operatorname{Pol}(l_1, \dots, l_n) = (S_1 \times \dots \times S_n)//SO(3) , $$ {#eq:redu-polygon-space}
the set of the closed polygons with the side lengths $l_j$, up to rotations and translations.

::: proposition prop:redu-polygon (Polygon spaces) {lean="none: Mathlib has no moment maps and no quotient manifolds"}
1. The group $SO(3)$ acts freely on the closed polygons exactly if no closed polygon with the sides $l_j$ lies on a line, that is, if $\pm l_1 \pm \dots \pm l_n \ne 0$ for all choices of the signs. Then $\operatorname{Pol}(l_1, \dots, l_n)$ is a compact symplectic manifold of the dimension $2n - 6$, or it is empty.
2. Let $n = 4$, let no closed polygon lie on a line, and let $\operatorname{Pol}$ be nonempty. The length $d = \lvert u_1 + u_2\rvert$ of the diagonal is a smooth function on it. Its flow is periodic with the period $2\pi$: it turns the sides $u_1$ and $u_2$ around the diagonal with speed $1$. The values of $d$ fill the interval
$$ [a, b] , \quad a = \max(\lvert l_1 - l_2\rvert, \lvert l_3 - l_4\rvert) , \quad b = \min(l_1 + l_2, l_3 + l_4) . $$ {#eq:redu-diagonal-range}
The space is symplectomorphic to a round sphere of the area $2\pi(b - a)$.
:::

::: proof
*Part 1.* A rotation $R \ne I$ keeps all $u_j$ exactly if all $u_j$ lie on its axis. So a stabilizer is not trivial exactly if the polygon lies on a line, and then $\sum \pm l_j = 0$ for the signs of its sides. Conversely such signs give a polygon on a line. The rest is @thm:redu-mwm. The level is a closed subset of a compact space.

*Part 2, the flow.* If $d = 0$, then $u_2 = -u_1$ and $u_4 = -u_3$, so $l_1 - l_2 + l_3 - l_4 = 0$, which we excluded. So $d > 0$ on the level, and $d$ is smooth near it. Let $m = u_1 + u_2$. This is the moment map of the rotations of the first two factors only. For $w = m/d$ we have $dd = w \cdot dm$, and this is $\omega(\xi_M, \cdot)$ for the field $\xi_M$ of the rotation of $u_1$ and $u_2$ around the fixed axis $w$. So $X_d$ is
$$ u_1' = w \times u_1 , \quad u_2' = w \times u_2 , \quad u_3' = u_4' = 0 . $$ {#eq:redu-bending}
Along this flow $m$ and $w$ are constant, so the flow is the rotation around $w$ with speed $1$. Since $d$ is invariant under $SO(3)$, its flow goes down to $\operatorname{Pol}$ by @prop:redu-dynamics.

*The values.* For a length $d > 0$ of the diagonal there is a triangle with the sides $l_1, l_2, d$ and one with the sides $l_3, l_4, d$ exactly if $d$ lies in $[a, b]$. Here $a > 0$, and $a < b$: if $a = b$, then $l_1 + l_2 = \lvert l_3 - l_4\rvert$ or $l_3 + l_4 = \lvert l_1 - l_2\rvert$, which we excluded. Up to a rotation of space, each triangle is determined by its sides, and a pair of triangles is determined by $d$ and the angle between their planes. If $a < d < b$, no triangle is flat. So the polygons over $d$ are one orbit of the flow @eq:redu-bending. A rotation that keeps $u_3$ and $u_4$ is $I$, so the period on this orbit is $2\pi$ and not less. If $d = a$ or $d = b$, exactly one of the triangles is flat, since the polygon does not lie on a line. Then turning it changes nothing, and there is one point $x_a$ over $a$ and one point $x_b$ over $b$.

*Coordinates.* So $\operatorname{Pol}$ is a compact surface with an action of the circle $\mathbb{R}/2\pi\mathbb{Z}$, free apart from the fixed points $x_a$ and $x_b$, whose Hamiltonian is $d$. By the equivariant Darboux theorem of @sec:darb-tubular there are Darboux coordinates $z$ near $x_a$ in which the circle acts by rotations. The action is free for $z \ne 0$ and $d$ has its minimum at $x_a$, so $d = a + \frac12\lvert z\rvert^2$. In the same way $d = b - \frac12\lvert z\rvert^2$ near $x_b$. Take an invariant metric that is the usual one in the coordinates $z$ near both points. Let $Y$ be the gradient of $d$, divided by its squared length. So $dd(Y) = 1$, and near the two points $Y$ is radial. Start at one point with $a < d < b$, follow the flow of $Y$, and turn by the angle $\theta$ of the circle. Each level of $d$ is one free orbit, so $(\theta, d)$ are coordinates on $\operatorname{Pol}$ without $x_a$ and $x_b$. In them $\omega(\partial_\theta, Y) = dd(Y) = 1$, so
$$ \omega = d\theta \wedge dd . $$ {#eq:redu-polygon-form}

*The sphere.* The sphere of radius $R = \frac12(b - a)$ with the form of @ex:momt-so3 has the same description. Its Hamiltonian is the height plus $\frac12(a + b)$, and the meridians take the place of the curves of $Y$. We map the point with the coordinates $(\theta, d)$ to the point of the sphere with the same coordinates. This keeps the forms. Near an end both spaces have the coordinate $z$, its absolute value depends only on $d$, and its angle is $\theta$ up to a sign and a constant. So near the end the map is a rotation $z \mapsto e^{i\gamma}z$, and it is smooth there too. The area is $4\pi R = 2\pi(b - a)$.
:::

The flow of @eq:redu-bending is the *bending flow*. It treats the diagonal as a hinge.

::: example ex:redu-quadrilateral (A space of quadrilaterals)
Take the sides $1$, $2$, $2$ and $2.5$ in this order. No choice of signs gives $0$, since $1 \pm 2 \pm 2$ is a whole number and $2.5$ is not. The first triangle allows $1 \le d \le 3$, the second allows $0.5 \le d \le 4.5$. So $d$ fills $[1, 3]$, and the space is a sphere of the area $4\pi$. At $d = 1$ and $d = 3$ the first triangle is flat. @fig:redu-quadrilateral shows the space.

The other diagonal $\lvert u_2 + u_3\rvert$ has the range $[1.5, 3.5]$, from the triangles $2, 2, d$ and $2.5, 1, d$. The range is different, but its length is $2$ again. This must be so, since the area is that of the same space.
:::

::: figure fig:redu-quadrilateral {fig=g16-redu-quadrilateral width=1.0}
(a) Quadrilaterals in space with the sides $1$, $2$, $2$, $2.5$ and the diagonal $d = 2$. The triangle of the sides $u_1$ and $u_2$ is bent around the dashed diagonal by the angles $0$, $\frac{\pi}{2}$, $\pi$ and $\frac{3\pi}{2}$. (b) The sphere of all shapes. The height is $d$, and the four shapes are four points of the circle $d = 2$. At the two poles the triangle with the sides $1$ and $2$ is flat.
:::

For five sides the space has dimension $4$. The lengths of two diagonals from one corner generate commuting flows where they are not $0$. For five equal sides a diagonal can have the length $0$. We only state what is known: the space is diffeomorphic to $S^2 \times S^2$, blown up at three points, and it admits no symplectic circle action [@hausmannknutson2000, Sections 1 and 2]. @sec:redu-cuts explains blow-ups. The bending flows on polygon spaces were studied by Kapovich and Millson [@kapovichmillson1996].

::: check chk:redu-examples
1. What is the reduced space at the level $-I$ in @ex:redu-grassmannian for $k = n$? And for $k > n$?
2. Let $G$ be finite and free on $Q$. What does @thm:redu-cotangent say?
3. Find the range of $d = \lvert u_1 + u_2\rvert$ and the area for the sides $3$, $4$, $5$, $5.5$ in this order.
:::
