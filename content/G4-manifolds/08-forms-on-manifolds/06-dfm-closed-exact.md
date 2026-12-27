---
title: Closed and exact forms
---

Walk once around the origin of the plane and keep track of the angle. You come back to your start, but the angle has grown by $2\pi$. Walk around a loop that does not enclose the origin, and the angle comes back to its first value. @fig:dfm-angle shows both loops. The angle form $d\theta$ has $d(d\theta) = 0$, yet it is not the differential of a function on the punctured plane. This gap between "closed" and "exact" measures holes in the manifold.

::: figure fig:dfm-angle {fig=g4-dfm-angle width=1.0}
The angle form on $\mathbb{R}^2 \setminus \{0\}$. (a) The level rays of the angle $\theta$ at the multiples of $\pi/6$, with two closed loops. The loop $A$ is the ellipse $(0.2 + 1.3 \cos s, -0.1 + 0.9 \sin s)$ around the origin. The loop $B$ is the circle of radius $0.5$ about $(1.6, 1.2)$, which does not go around it. (b) The angle measured continuously along each loop, as a function of $s \in [0, 2\pi]$. Along $A$ it grows by $2\pi$, the integral of $d\theta$ over $A$. Along $B$ it goes up and down and comes back to its start, so the integral over $B$ is $0$.
:::

## Closed and exact

The two words are the ones of N2 (@def:closed-form, @def:exact-form), now on a manifold.

::: definition def:dfm-closed (Closed form) {lean="none: the definition uses the exterior derivative on a manifold, which this library has not defined yet"}
A form $\omega \in \Omega^k(M)$ is closed if $d\omega = 0$.
:::

::: definition def:dfm-exact (Exact form) {lean="none: the definition uses the exterior derivative on a manifold, which this library has not defined yet"}
A form $\omega \in \Omega^k(M)$ with $k \ge 1$ is exact if $\omega = d\eta$ for some $\eta \in \Omega^{k-1}(M)$.
:::

Each exact form is closed, since $d(d\eta) = 0$ by @thm:dfm-dd-zero. Both properties survive a pullback: if $d\omega = 0$ then $d(F^*\omega) = F^*(d\omega) = 0$, and if $\omega = d\eta$ then $F^*\omega = d(F^*\eta)$, by @thm:dfm-pullback-d. Each $k$-form with $k = \dim M$ is closed, since there are no nonzero forms of a higher degree. So the area form $\omega$ of $S^2$ and the form $d\theta \wedge d\varphi$ of $T^2$ are closed. A closed $0$-form is a function with $df = 0$, which is constant on each component of $M$.

The closed forms of degree $k$ form a vector space, and the exact ones form a subspace. The question of this section is when the two spaces agree.

## The angle form

The angle form $d\theta = (-y \, dx + x \, dy)/(x^2 + y^2)$ on $\mathbb{R}^2 \setminus \{0\}$ is closed, and it is not exact (@prop:tlie-angle-form). Its pullback to the circle $S^1$ is the $1$-form $d\theta$ of the circle. On $S^1$ every $1$-form is closed, and the closed forms can be listed.

::: proposition prop:dfm-angle-form (The closed forms of the circle) {lean="none: this library has not stated it yet"}
Let $\eta$ be a $1$-form on $S^1$, and let $c = \frac{1}{2\pi} \int_{S^1} \eta$, the line integral of @def:tlie-line-integral once around in the sense of increasing $\theta$. Then there is a smooth function $f$ on $S^1$, unique up to a constant, with
$$ \eta = c \, d\theta + df . $$ {#eq:dfm-circle-forms}
So $\eta$ is exact if and only if its integral is $0$, and $d\theta$ is not exact.
:::

::: proof
Since $d\theta$ has no zero, $\eta = g \, d\theta$ for a smooth function $g$ on $S^1$. Write $\gamma(t) = (\cos t, \sin t)$. Then $\int_{S^1} \eta = \int_0^{2\pi} g(\gamma(t)) \, dt$, and $\int_0^{2\pi} \big( g(\gamma(t)) - c \big) \, dt = 0$. Set $f(\gamma(t)) = \int_0^t \big( g(\gamma(s)) - c \big) \, ds$. The integrand has the period $2\pi$, and the integral over one period is $0$. So the right side has the period $2\pi$, and $f$ is a well defined function on $S^1$. It is smooth, since $f \circ \gamma$ is smooth and $\gamma$ has a smooth local inverse near each point of $S^1$, an angle chart. Then $df = (g - c) \, d\theta$, which gives @eq:dfm-circle-forms. If $df_1 = df_2$, then $f_1 - f_2$ is constant, since $S^1$ is connected. The integral of $df$ over the closed loop is $0$ by @def:tlie-line-integral, so $\eta$ is exact exactly when $c = 0$. For $d\theta$ itself, $c = 1$.
:::

The closed $1$-forms of $S^1$ modulo the exact ones are thus a line, spanned by the class of $d\theta$. The number $c$ is the one that panel (b) of @fig:dfm-angle reads off along a loop. On the torus $T^2 = S^1 \times S^1$ the same argument, done on each factor, shows that $d\theta$ and $d\varphi$ are closed and that no combination $a \, d\theta + b \, d\varphi$ with $(a, b) \ne (0, 0)$ is exact. The integrals over the two circles of the torus give $2\pi a$ and $2\pi b$. Chapter 10 makes these counts into the de Rham cohomology of $S^1$ and $T^2$.

## The area form of the sphere

The area form $\omega$ of $S^2$ is closed. It is the pullback of a closed form on $\mathbb{R}^3 \setminus \{0\}$ that is the flux form of the field $p/\lvert p \rvert^3$ of a point charge.

::: proposition prop:dfm-area-form-closed (The area form is closed) {lean="none: this library has not stated it yet"}
Let $r = \lvert p \rvert$, and let $\sigma = \Phi / r^3$ on $\mathbb{R}^3 \setminus \{0\}$, with $\Phi$ as in @eq:dfm-area-form-r3.

1. $\sigma$ is closed.
2. The pullback of $\sigma$ to $S^2$ is the area form $\omega$, which is closed.
3. The pullback $h^*\omega$ by the Hopf map $h \colon S^3 \to S^2$ is exact on $S^3$:
$$ h^*\omega = d\alpha , \qquad \alpha = -2 \, (x_1 \, dy_1 - y_1 \, dx_1 + x_2 \, dy_2 - y_2 \, dx_2) . $$ {#eq:dfm-hopf-exact}
:::

::: proof
For 1, $d(r^{-3}) = -3 r^{-5} (x \, dx + y \, dy + z \, dz)$, and $(x \, dx + y \, dy + z \, dz) \wedge \Phi = r^2 \, dx \wedge dy \wedge dz$. With $d\Phi = 3 \, dx \wedge dy \wedge dz$ from @eq:dfm-d-phi, the product rule gives
$$ d\sigma = -3 r^{-3} \, dx \wedge dy \wedge dz + 3 r^{-3} \, dx \wedge dy \wedge dz = 0 . $$
For 2, $r = 1$ on $S^2$, so the pullback of $\sigma$ is the pullback of $\Phi$, which is $\omega$ by @sec:dfm-forms. It is closed, as a pullback of a closed form and as a top form. For 3, $d(x_j \, dy_j - y_j \, dx_j) = 2 \, dx_j \wedge dy_j$, so $d\alpha = -4 (dx_1 \wedge dy_1 + dx_2 \wedge dy_2)$ on $\mathbb{R}^4$. Its pullback to $S^3$ is $h^*\omega$ by @eq:dfm-hopf-pullback.
:::

Is $\omega$ exact on $S^2$? If $\omega = d\eta$, then Stokes's theorem of Chapter 9 gives $\int_{S^2} \omega = 0$. But the area of $S^2$ is $4\pi$. So $\omega$ is closed and not exact, and the sphere has a hole of dimension $2$, as the punctured plane has one of dimension $1$. The same argument shows that $\sigma$ is not exact on $\mathbb{R}^3 \setminus \{0\}$. Part 3 shows that the Hopf map kills the hole: the closed form $\omega$ that is not exact on $S^2$ pulls back to an exact form on $S^3$. Chapter 10 proves that every closed $2$-form on $S^3$ is exact.

## The Poincaré lemma {#sec:dfm-closed-exact-link-n2 link=N2}

On a star-shaped open set of $\mathbb{R}^n$, each closed $k$-form with $k \ge 1$ is exact (@thm:poincare-lemma-forms). N2 states this with a cone operator $K$ that integrates along the rays from the centre, and it proves the case $k = 1$. Chapter 10 proves it for each $k$ (@thm:drc-poincare-lemma). Since each point of a manifold has a chart onto a ball, a closed form on $M$ is exact near each point. The obstruction to exactness on all of $M$ is global, as the angle form and the area form show. Gluing local primitives fails in those examples because the primitives differ by closed forms on the overlaps, which need not be exact. For the forms of N2, see [[closed-form|closed forms]] and [[exact-form|exact forms]].

::: check chk:dfm-closed-exact
1. Is $\eta = x \, dy - y \, dx$ closed on $\mathbb{R}^2$? Is its pullback to $S^1$ exact?
2. Find a function $f$ on $S^1$ with $\iota^*\big( (1 + x) \, d\theta \big) = d\theta + df$.
3. Is $x \, dy \wedge dz$ exact on $\mathbb{R}^3$? If so, find a primitive.
:::
