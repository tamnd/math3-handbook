---
title: Conjugate points
---

::: definition def:jac-conjugate (Conjugate point)
Let $\gamma \colon [0, b] \to M$ be a geodesic that is not constant, and let $p = \gamma(0)$ and $0 < t_0 \le b$. The point $\gamma(t_0)$ is a **conjugate point along a geodesic** $\gamma$, conjugate to $p$, if there is a Jacobi field $J \ne 0$ along $\gamma$ with $J(0) = 0$ and $J(t_0) = 0$. The dimension of the space of these fields is its multiplicity. The **conjugate locus** of $p$ is the set of the first conjugate points on all geodesics from $p$.
:::

*The multiplicity is at most $n - 1$.* The Jacobi fields with $J(0) = 0$ form a space of dimension $n$, by the choice of $J'(0)$. The field $t\gamma'(t)$ belongs to it and vanishes only at $0$. So the fields that also vanish at $t_0$ form a proper subspace. By @exr:jac-two-zeros they are orthogonal to $\gamma'$.

::: example ex:jac-sphere (Spheres and the other model spaces)
On $S^n$ the fields with $J(0) = 0$ and $J \perp \gamma'$ are $\sin t \, E(t)$ with $E$ parallel. All of them vanish at $t = \pi$, and none before. So the first conjugate point is $-p$, with the multiplicity $n - 1$, the largest possible. The conjugate locus of $p$ is one point. In $\mathbb{R}^n$ and $\mathbb{H}^n$ the functions $t$ and $\sinh t$ have no zero after $0$, and there are no conjugate points.
:::

## Critical values of the exponential map

::: theorem thm:jac-conjugate-critical (Conjugate points)
1. Let $v \in \mathcal{E}_p$ with $v \ne 0$ and $\gamma(t) = \exp_p(tv)$. The point $\gamma(1)$ is conjugate to $p$ along $\gamma$ if and only if $d(\exp_p)_v$ is not invertible. Its multiplicity is $\dim \ker d(\exp_p)_v$. So the points conjugate to $p$, along all geodesics from $p$, are the critical values of $\exp_p$.
2. Along a geodesic $\gamma \colon [0, b] \to M$ there are only finitely many conjugate points of $\gamma(0)$.
:::

::: proof
1. By @prop:jac-dexp $w \in \ker d(\exp_p)_v$ exactly if the Jacobi field with $J(0) = 0$ and $J'(0) = w$ has $J(1) = 0$. So $w \mapsto J$ is an isomorphism from the kernel to the space in @def:jac-conjugate. At $v = 0$ the derivative is the identity, so $0$ is no critical point.

2. We may assume $|\gamma'| = 1$. Let $E_1, \dots, E_{n-1}$ be parallel fields along $\gamma$ that form an orthonormal basis of $\gamma'^\perp$ at each $t$. Let $J_c$ be the Jacobi field with $J_c(0) = 0$ and $J_c'(0) = E_c(0)$, and write
$$ J_c(t) = \sum_a A_{ac}(t) \, E_a(t) . $$ {#eq:jac-matrix}
The $(n-1) \times (n-1)$ matrix $A$ satisfies $A'' + rA = 0$, $A(0) = 0$ and $A'(0) = 1$, with the symmetric matrix $r = (\langle R_\gamma E_b, E_a \rangle)$. For $w \in \mathbb{R}^{n-1}$ the vector $A(t)w$ holds the components of the field with $J'(0) = \sum_c w_c E_c(0)$. So $\gamma(t_0)$ is conjugate to $p$ exactly if $\det A(t_0) = 0$, and the multiplicity is $m = \dim \ker A(t_0)$.

*An identity.* By @lem:jac-wronskian the entries of $A'^{\mathsf{T}} A - A^{\mathsf{T}} A'$ are constant, and at $t = 0$ they vanish. So
$$ A'^{\mathsf{T}} A = A^{\mathsf{T}} A' . $$ {#eq:jac-lagrange}

*Near a conjugate point.* Let $N = \ker A(t_0)$ and $w \in N$. For each $u$, @eq:jac-lagrange gives $\langle A'(t_0) w, A(t_0) u \rangle = \langle A(t_0) w, A'(t_0) u \rangle = 0$. So $A'(t_0)$ maps $N$ into the orthogonal complement of the image of $A(t_0)$. It is injective on $N$, because $A(t_0)w = 0$ and $A'(t_0)w = 0$ make the field zero. Both spaces have the dimension $m$, so $A'(t_0)$ maps $N$ onto the complement.

Take a basis $w_1, \dots, w_{n-1}$ of $\mathbb{R}^{n-1}$ with $w_1, \dots, w_m \in N$. For $t \to t_0$ the vectors $\frac{1}{t - t_0} A(t) w_i$ with $i \le m$ have the limits $A'(t_0) w_i$, and $A(t) w_i$ with $i > m$ have the limits $A(t_0) w_i$. The limits are linearly independent. Hence
$$ \det A(t) = (t - t_0)^m h(t) , \qquad \lim_{t \to t_0} h(t) \ne 0 , $$ {#eq:jac-order}
and $\det A$ has no other zero near $t_0$. Near $0$ we have $A(t) = t(1 + O(t))$, so there is no zero for small $t > 0$. The zeros of $\det A$ in the compact interval $[0, b]$ have no limit point, so there are finitely many.
:::

The identity @eq:jac-lagrange is needed. A curve of matrices $A(t)$ with a given kernel can be singular for all $t$, but the symmetry of $R$ excludes this.

## Conjugate points and shortest curves

Chapter 3 showed that short geodesics are shortest, and a later chapter of this volume proves that a geodesic is not shortest after its first conjugate point. The converse is false: a geodesic can stop being shortest where no conjugate point is.

::: example ex:jac-cylinder (The cylinder)
The cylinder $S^1 \times \mathbb{R}$ is flat, so its Jacobi fields are $(a + bt)E$ and $(\alpha + \beta t)\gamma'$ with parallel $E$. There are no conjugate points. Let $\gamma$ go around the cylinder with the angle $\alpha$ to the circles, where $|\alpha| < \frac{\pi}{2}$. After half a turn, at the length $\pi/\cos\alpha$, it meets the geodesic with the angle $\alpha$ that goes around the other way (@fig:jac-cylinder). Both have the same length. After this point $\gamma$ is not shortest: follow the other geodesic to the meeting point and then $\gamma$. This path has a corner, so by @cor:rgeo-perpendicular a shorter one exists.
:::

::: figure fig:jac-cylinder {fig=g8-jac-cylinder width=0.8}
Two shortest curves from $p$ to $q$ on the cylinder of radius $1$. The point $q$ is on the opposite line, $1.6$ higher. Each curve has the length $\sqrt{\pi^2 + 1.6^2} = 3.526$. A third geodesic with a slightly different start does not come back to them, so $q$ is not conjugate to $p$.
:::

::: example ex:jac-spheroid (The equator of a spheroid)
On the spheroid with the half axes $1, 1, c$ the equator is a geodesic of length $2\pi$, and $K = 1/c^2$ along it (@ex:rcur-spheroid). The equation $f'' + f/c^2 = 0$ has the solution $c \sin(t/c)$. So the first conjugate point is at the length $c\pi$. For $c = \frac{1}{2}$ this is a quarter of the equator. For $c = 2$ it is a full turn, but after half a turn the other half of the equator is as short.
:::

## The envelope in dimension 2

Let $n = 2$, and let $\gamma_\alpha$ be the geodesic of unit speed from $p$ with the angle $\alpha$ to a fixed direction. Then $J_\alpha = \partial_\alpha \gamma_\alpha(t)$ is a Jacobi field with $J_\alpha(0) = 0$ and $|J_\alpha'(0)| = 1$. Suppose that its first zero $\rho(\alpha) > 0$ exists for each $\alpha$. At a zero $J_\alpha' \ne 0$, so $\rho$ is smooth by the implicit function theorem. The conjugate locus is the curve $c(\alpha) = \gamma_\alpha(\rho(\alpha))$, and
$$ c'(\alpha) = J_\alpha(\rho(\alpha)) + \rho'(\alpha) \, \gamma_\alpha'(\rho(\alpha)) = \rho'(\alpha) \, \gamma_\alpha'(\rho(\alpha)) . $$ {#eq:jac-envelope}
So the conjugate locus touches each geodesic $\gamma_\alpha$: it is the envelope of the geodesics from $p$. Where $\rho'$ changes its sign, $c$ turns back and has a cusp. Hence the cusps belong to the directions in which $\rho$ is a strict maximum or minimum.

::: figure fig:jac-conjugate {fig=g8-jac-conjugate width=1.0}
Geodesics from a point of the ellipsoid with the half axes $1$, $1.2$ and $1.5$, seen from the opposite side. (a) Each geodesic is drawn up to its first conjugate point. The thick curve is the conjugate locus, with four cusps. (b) The length $\rho(\alpha)$ up to the conjugate point. It has two maxima and two minima.
:::

On an ellipsoid with three different axes the conjugate locus of each point that is not umbilic has exactly four cusps. Itoh and Kiyohara proved this in [@itohkiyohara2004], and call it Jacobi's last geometric statement [@itohkiyohara2021]. @exr:jac-four-cusps tests it.

::: check chk:jac-conjugate
1. Find the conjugate points of $p$ along a great circle of $S^n$ of length $5\pi$, with multiplicities.
2. Let $\exp_p$ be a diffeomorphism from $B_\rho(0)$ to its image. Can a point of this ball be conjugate to $p$ along a ray in it?
3. In dimension $2$, what is the conjugate locus if $\rho(\alpha)$ is constant?
:::
