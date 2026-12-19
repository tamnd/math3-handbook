---
title: Exercises
---

::: exercise exr:apm-symplectic-test {level=1}
Which of the matrices
$$ \begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix}, \quad \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}, \quad \begin{pmatrix} 1 & 1 \\ -1 & 0 \end{pmatrix}, \quad \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} $$
are symplectic? Find the type of each symplectic one by @prop:apm-trace.
:::

::: exercise exr:apm-pi-type {level=1}
Find the type of the fixed point $(\pi, 0)$ of the standard map $T_K$ for every $K > 0$. What happens to its eigenvalues as $K$ passes $4$?
:::

::: exercise exr:apm-circle-two {level=1}
Find all orbits of period $2$ of the billiard in the circle of radius $1$. Compute the derivative of $B^2$ at one of them in the coordinates $(s, \alpha)$, and find its type.
:::

::: exercise exr:apm-inverse {level=2}
Find the inverse of the standard map $T_K$, check that its Jacobian determinant is $1$, and show that it satisfies $\partial\theta'/\partial r < 0$, so it twists the other way.
:::

::: exercise exr:apm-origin {level=2}
Find the eigenvalues of $DT_K$ at the fixed point $(0, 0)$, and the type of the point for $K > 0$ and for $-4 < K < 0$.
:::

::: exercise exr:apm-pendulum {level=2}
Let $\varphi_t$ be the flow of the pendulum $\theta' = v$, $v' = -\sin\theta$.

1. Show that $\varphi_t$ keeps area for every $t$.
2. Find $D\varphi_t$ at the fixed points $(0, 0)$ and $(\pi, 0)$, and their types.
3. Show that $\varphi_t$ has no attracting fixed point.
:::

::: exercise exr:apm-flip {level=2}
Let $K > 0$. Show that the lift of $T_K$ has an orbit of type $0/2$ with the angles $\theta_k = \pi + (-1)^k u$, $u \in (0, \pi)$, exactly when $K > 4$, and that then $4u = K\sin u$. Compare with @exr:apm-pi-type.
:::

::: exercise exr:apm-joachimsthal {level=2}
Let $A = \operatorname{diag}(1/a^2, 1/b^2)$, let $x$ lie on the ellipse $\langle Ax, x \rangle = 1$, and let $v$ be a unit vector with $\langle Ax, v \rangle < 0$.

1. Show that the chord from $x$ along $v$ ends at $x' = x + \tau v$ with $\tau = -2\langle Ax, v \rangle / \langle Av, v \rangle$, and that $\langle Ax', v \rangle = -\langle Ax, v \rangle$.
2. The normal of the ellipse at $x'$ is $Ax'$. Show that the reflected velocity $v'$ has $\langle Ax', v' \rangle = -\langle Ax', v \rangle$, and conclude that $J$ is constant along every orbit.
:::

::: exercise exr:apm-ellipse-two {level=2}
1. Show that the two axes of the ellipse $x_1^2/a^2 + x_2^2/b^2 = 1$, $a > b$, are orbits of period $2$, and that there are no others.
2. Which is the diameter and which the narrowest chord of @thm:apm-billiard-two-periodic? Which is elliptic, by @fig:apm-billiard-phase?
:::

::: exercise exr:apm-ellipse-compute {level=2 compute=true}
Write the billiard map of the ellipse $x_1^2/4 + x_2^2 = 1$ as in @alg:apm-billiard. Follow the orbits of @fig:apm-ellipse for $1000$ bounces, check that $J$ varies by less than $10^{-12}$, and test every chord against the caustic of @prop:apm-ellipse-caustic. The package `symplectic` gives $J = -0.439989324241$ and $-0.681119179680$. Repeat with two orbits $10^{-10}$ apart, in the ellipse and in the stadium.
:::

::: exercise exr:apm-lean {level=2 lean=true}
Prove in Lean that the Jacobian matrix `!![1 + K * Real.cos θ, 1; K * Real.cos θ, 1]` of the standard map has determinant $1$, with `Matrix.det_fin_two_of` and `ring`.
:::

::: exercise exr:apm-eigenvalues-proof {level=3}
Prove parts 1 and 2 of @thm:apm-eigenvalues for every $m$. For part 2, compare the characteristic polynomials of $M$ and of $M^{-1} = J^{-1} M^{\mathsf T} J$.
:::

::: exercise exr:apm-recurrence-flow {level=3}
Let $f$ be a diffeomorphism of $\mathbb{R}^n$ with $\det Df = 1$ that maps a bounded Jordan measurable set $D$ into itself.

1. Prove @thm:apm-recurrence for $f$, with volume in place of area.
2. Let $X$ be a vector field of class $C^1$ on $\mathbb{R}^n$ with $\operatorname{div} X = 0$, whose flow maps $D$ into itself. Use @thm:dep-liouville to show that almost every point of $D$, in the sense of Jordan content, returns close to itself.
:::

::: exercise exr:apm-generating-converse {level=3}
Let $F(x, y) = (x', y')$ be of class $C^2$ with $\partial x'/\partial y > 0$, so that $y$ and $y'$ are functions of $(x, x')$ near each point.

1. Show that there is a function $h$ near each point with $y = -\partial_1 h$ and $y' = \partial_2 h$ if and only if $-\partial y/\partial x' = \partial y'/\partial x$.
2. Show that this holds if and only if $\det DF = 1$. This is the converse of @thm:apm-generating-function.
:::

::: exercise exr:apm-period-three {level=3}
Let $\Gamma$ be a table of @def:apm-billiard.

1. Show that a triangle inscribed in $\Gamma$ with the largest perimeter is an orbit of period $3$ that winds once round the table.
2. Find these triangles for the circle, and the angle $\alpha$ along them.
:::

::: exercise exr:apm-greene-compute {level=3 compute=true}
Compute the orbits of type $F_{n-1}/F_n$ of $T_K$ through $\theta = \pi$, with $F_n$ the Fibonacci numbers up to $377$, by Newton's method on @eq:apm-lagrange, and their residues @eq:apm-residue. Check the table of @sec:apm-kam, and find by bisection the value of $K$ at which the residue of the orbit of type $144/233$ is $0.25$.
:::

::: exercise exr:apm-last-geometric {level=4 source=birkhoff1913a}
Read Birkhoff's proof of the last geometric theorem of Poincaré.

1. Where does the proof use that $F$ keeps area?
2. Give a homeomorphism of the annulus $\mathbb{S} \times [0, 1]$ that turns its two boundary circles in opposite directions, as in @rem:apm-poincare-birkhoff, and has no fixed point.
:::

::: exercise exr:apm-chirikov {level=4 source=chirikov1979}
Near $r = 0$ the standard map is close to the time-one map of the pendulum $H = \frac12 r^2 + K\cos\theta$.

1. Show that the separatrix of this pendulum reaches $|r| = 2\sqrt K$.
2. The same holds near $r = 2\pi$. Show that the two separatrix regions overlap when $K > \pi^2/4$, and compare with Greene's value $0.9716$. Read how Chirikov improves the estimate.
:::
