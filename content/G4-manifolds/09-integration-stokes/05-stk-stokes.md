---
title: Stokes's theorem
---

The fundamental theorem of calculus says that $\int_a^b f'(t) \, dt = f(b) - f(a)$. Read it with forms: $f' \, dt = df$ is a $1$-form on the oriented interval $M = [a, b]$, and its boundary is the point $b$ with the sign $+1$ and the point $a$ with the sign $-1$ (@sec:stk-volume-forms). So the right side is the integral of the $0$-form $f$ over $\partial M$, and
$$ \int_M df = \int_{\partial M} f . $$
Stokes's theorem says the same for every dimension.

::: theorem thm:stk-stokes (Stokes's theorem) {lean="none: Mathlib has no Stokes theorem on manifolds"}
Let $M$ be an oriented manifold of dimension $n \ge 1$ with boundary, and give $\partial M$ the boundary orientation. For each $(n - 1)$-form $\omega$ on $M$ with compact support,
$$ \int_M d\omega = \int_{\partial M} \omega . $$ {#eq:stk-stokes}
If $\partial M$ is empty, the right side is $0$.
:::

The right side is the integral of $\iota^*\omega$ for the inclusion $\iota \colon \partial M \to M$. This is **Stokes's theorem for manifolds**. The proof first treats the half-space, where it is the fundamental theorem of calculus in each variable (@fig:stk-half-space), and then moves to $M$ by charts and a partition of unity.

::: figure fig:stk-half-space {fig=g4-stk-half-space width=1.0}
The proof in the half-space $\mathbb{H}^2 = \{y \ge 0\}$. (a) A form with compact support in the interior $(-R, R) \times [0, R)$ of the box $[-R, R] \times [0, R]$ relative to $\mathbb{H}^2$. The integrals of $\partial_x \omega_1$ along horizontal lines are $0$, since the coefficient vanishes at both ends. (b) Along each vertical line the integral of $\partial_y \omega_2$ is $-\omega_2(x, 0)$, the value at the bottom. (c) What is left is the integral of $\omega$ along the boundary line, run from left to right, which is the boundary orientation of @eq:stk-half-space-boundary for $n = 2$.
:::

::: proof
1. Let $M = \mathbb{H}^n$, and write $\omega = \sum_{i=1}^n \omega_i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$, where the hat means that $dx^i$ is left out. Then
$$ d\omega = \sum_{i=1}^n (-1)^{i-1} \frac{\partial \omega_i}{\partial x^i} \, dx^1 \wedge \dots \wedge dx^n . $$
Let the support of $\omega$ lie in the interior $(-R, R)^{n-1} \times [0, R)$ of the box $Q = [-R, R]^{n-1} \times [0, R]$ relative to $\mathbb{H}^n$. Integrate the term $i$ over $Q$ by Fubini's theorem, first in $x^i$. For $i < n$ the inner integral is $\omega_i(\dots, R, \dots) - \omega_i(\dots, -R, \dots) = 0$. For $i = n$ it is $\omega_n(x', R) - \omega_n(x', 0) = -\omega_n(x', 0)$, with $x' = (x^1, \dots, x^{n-1})$. So
$$ \int_{\mathbb{H}^n} d\omega = (-1)^{n-1} \cdot \Big( -\int_{\mathbb{R}^{n-1}} \omega_n(x', 0) \, dx' \Big) = (-1)^n \int_{\mathbb{R}^{n-1}} \omega_n(x', 0) \, dx' . $$
On $\partial \mathbb{H}^n$ we have $x^n = 0$, so $\iota^* dx^n = 0$, and $\iota^*\omega = \omega_n(x', 0) \, dx^1 \wedge \dots \wedge dx^{n-1}$. By @eq:stk-half-space-boundary the boundary orientation is $(-1)^n$ times the standard one, so $\int_{\partial \mathbb{H}^n} \omega$ is the same number. On $\mathbb{R}^n$ the same computation has no boundary term, and $\int_{\mathbb{R}^n} d\omega = 0$.
2. Let the support of $\omega$ lie in the domain $U$ of one chart $x$ with the sign $\epsilon$, with values in $\mathbb{R}^n$ or in $\mathbb{H}^n$. Extend $(x^{-1})^*\omega$ by $0$. The pullback commutes with $d$ (@thm:dfm-pullback-d), so $\int_M d\omega = \epsilon \int d\big((x^{-1})^*\omega\big)$. The chart maps outward vectors to outward vectors. If $\epsilon = 1$ it preserves the orientation, so its restriction to $U \cap \partial M$ preserves the boundary orientations. If $\epsilon = -1$ it reverses both orientations. Part 1 gives $\epsilon \int d\big((x^{-1})^*\omega\big) = \epsilon \int_{\partial \mathbb{H}^n} (x^{-1})^*\omega = \int_{\partial M} \omega$, and $0$ for an interior chart, whose domain misses $\partial M$.
3. In general, take a partition of unity $\{\rho_\alpha\}$ for an atlas of charts that are positive or negative. Only finitely many $\rho_\alpha \omega$ are not $0$, and each has support in one chart. Since $\omega = \sum_\alpha \rho_\alpha \omega$ and $d$ is linear, part 2 gives $\int_M d\omega = \sum_\alpha \int_M d(\rho_\alpha \omega) = \sum_\alpha \int_{\partial M} \rho_\alpha \omega = \int_{\partial M} \omega$.
:::

The proof needs only the fundamental theorem of calculus and the bookkeeping of orientations. The work went into the definitions of $d$, of the boundary orientation and of the integral.

## Corners

The cube $[0, 1]^3$ and the solid cylinder are not smooth submanifolds with boundary of $\mathbb{R}^3$: near an edge they are not the image of an open set of $\mathbb{H}^3$ under a diffeomorphism of $\mathbb{R}^3$. They are manifolds with corners, with charts onto open sets of the quadrant $\{x^{n-1} \ge 0, \ x^n \ge 0\}$ and its relatives. Stokes's theorem holds for them, with $\partial M$ the union of the smooth faces, each with the boundary orientation. The edges form a set of measure zero in $\partial M$ and contribute nothing. We do not give the proof, which is the proof above with a quadrant in part 1 [@lee2013, Theorem 16.25]. @exr:stk-square-corners does the case of the square. The theorem for cubes, @thm:stokes-cube of N2, is a case.

## First consequences

::: proposition prop:stk-exact-zero (Exact forms integrate to zero) {lean="none: the statement uses the integral of a form over a manifold, which this library has not defined yet"}
Let $M$ be a compact oriented manifold without boundary, of dimension $n$. If $\omega = d\eta$ is an exact $n$-form, then $\int_M \omega = 0$. If $M$ has a boundary and $\eta$ is a closed $(n - 1)$-form on $M$, then $\int_{\partial M} \eta = 0$.
:::

::: proof
Both are @eq:stk-stokes: in the first case $\partial M$ is empty, and in the second case $d\eta = 0$.
:::

The area form $\omega$ of $S^2$ is closed (@prop:dfm-area-form-closed), and $\int_{S^2} \omega = 4\pi$ (@prop:stk-sphere-area). So $\omega$ is not exact, as Chapter 8 promised. In the same way @eq:stk-angle-integral gives a second proof that $d\theta$ on $S^1$ is not exact, and $d\theta \wedge d\varphi$ on $T^2$ is not exact since its integral is $4\pi^2$. The integral of an $n$-form over a compact oriented manifold without boundary depends only on the form up to an exact form. Chapter 10 makes this into a statement about de Rham cohomology.

::: proposition prop:stk-no-retraction (No retraction onto the boundary) {lean="none: the proof needs the Stokes theorem on manifolds, which Mathlib does not have"}
Let $M$ be a compact orientable manifold with a nonempty boundary. There is no smooth map $r \colon M \to \partial M$ with $r(p) = p$ for each $p \in \partial M$.
:::

::: proof
Orient $M$, and give $\partial M$ the boundary orientation. Take a positive volume form $\mu$ on $\partial M$ (@thm:stk-volume-form-orientable). Then $\int_{\partial M} \mu > 0$ by @thm:stk-integral-well-defined, since $\partial M$ is not empty. For $n = 1$, $\partial M$ is a finite set of points with signs. There we take for $\mu$ the function equal to the sign at each point, and $\int_{\partial M} \mu$ is the number of points. Suppose that $r$ exists. The form $r^*\mu$ on $M$ has $d(r^*\mu) = r^* d\mu = 0$, since $d\mu$ is an $n$-form on the $(n - 1)$-manifold $\partial M$. By Stokes's theorem and $r \circ \iota = \mathrm{id}$,
$$ 0 = \int_M d(r^*\mu) = \int_{\partial M} \iota^* r^*\mu = \int_{\partial M} \mu > 0 , $$
a contradiction.
:::

Chapter 4 proved this for the closed ball with the degree modulo $2$ (@prop:pou-no-retraction), and drew from it Brouwer's fixed point theorem. Here an integral replaces the count.

::: check chk:stk-stokes
1. Check @eq:stk-stokes for $M = [0, 2\pi]$ and $\omega = \sin t$.
2. Let $\omega = -y \, dx$ on the closed unit disc. Compute both sides of @eq:stk-stokes.
3. Does @prop:stk-exact-zero show that $x \, dy - y \, dx$ restricted to $S^1$ is not exact?
:::
