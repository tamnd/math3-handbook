---
title: A body and its polar
---

## Regular polygons

In this chapter $\operatorname{vol}$ is Lebesgue measure on $\mathbb{R}^n$, $B$ is the closed unit ball, $\kappa_n = \operatorname{vol}(B)$ and $S^{n-1}$ is the unit sphere. On $S^{n-1}$ the measure $\sigma$ is the surface measure of @def:cvar-surface-measure, with $\sigma(S^{n-1}) = n \kappa_n$. A convex body is a nonempty compact convex set (@def:cbod-convex-body), and $h_K$ is its support function (@def:cbod-support-function). The polar of a set $A \subseteq \mathbb{R}^n$ is the set $A^\circ$ of the $y$ with $\langle x, y \rangle \le 1$ for all $x \in A$ (@def:pltp-polyhedral-cone). A polytope is the convex hull of finitely many points.

We start with the plane. Let $P_m$ be the regular polygon with the $m \ge 3$ vertices $v_k = (\cos(2\pi k/m), \sin(2\pi k/m))$. By part 1 of @thm:pltp-polar its polar is
$$ P_m^\circ = \{ y \in \mathbb{R}^2 : \langle v_k, y \rangle \le 1 \text{ for } k = 1, \dots, m \} . $$
This is again a regular polygon with $m$ vertices. Its edges touch the unit circle at the points $v_k$, as in @fig:plbd-polygons.

The polygon $P_m$ falls into $m$ triangles with two sides of length $1$ and the angle $2\pi/m$ between them. The polygon $P_m^\circ$ falls into $2m$ right triangles with the legs $1$ and $\tan(\pi/m)$. So
$$ \operatorname{vol}(P_m) = \frac{m}{2} \sin \frac{2\pi}{m} , \qquad \operatorname{vol}(P_m^\circ) = m \tan \frac{\pi}{m} , \qquad \operatorname{vol}(P_m) \operatorname{vol}(P_m^\circ) = m^2 \sin^2 \frac{\pi}{m} . $$ {#eq:plbd-polygons}
For the last formula write $\sin(2\pi/m) = 2 \sin(\pi/m) \cos(\pi/m)$. The table gives the first values.

| $m$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $m^2 \sin^2(\pi/m)$ | $6.75$ | $8$ | $8.6373$ | $9$ | $9.2245$ | $9.3726$ |

The products grow with $m$. Since $m \sin(\pi/m) \to \pi$, they tend to $\pi^2 \approx 9.8696$, which is $\operatorname{vol}(B) \operatorname{vol}(B^\circ) = \pi \cdot \pi$ for the disc. The triangle has the smallest product of the table and the disc has the largest.

::: figure fig:plbd-polygons {fig=g26-plbd-polygons width=0.9}
(a) The regular pentagon $P_5$ with its vertices on the unit circle, and its polar $P_5^\circ$, whose edges touch the circle at these vertices. (b) The products $\operatorname{vol}(P_m) \operatorname{vol}(P_m^\circ) = m^2 \sin^2(\pi/m)$ for $m = 3, \dots, 8$, below the line at $\pi^2$.
:::

## Linear maps and translations

A linear map does not change the product. If $T$ is an invertible linear map, then $(TK)^\circ = (T^{\mathsf T})^{-1} K^\circ$, as we show in @prop:plbd-polar-rules. The volume of $TK$ is $|\det T| \operatorname{vol}(K)$ and the volume of $(TK)^\circ$ is $|\det T|^{-1} \operatorname{vol}(K^\circ)$, so the factors cancel. Each ellipse has the product $\pi^2$, and each affine image of a regular polygon at its centre has the product of @eq:plbd-polygons.

A translation changes the product, because the polar depends on the place of $0$. Let $Q = [-1, 1]^2$ and let $z = (a, b)$ with $|a|, |b| < 1$. Then $Q - z$ is the box
$$ \{ x : x_1 \le q_1, \ -x_1 \le p_1, \ x_2 \le q_2, \ -x_2 \le p_2 \} , \qquad p_1 = 1 + a, \ q_1 = 1 - a, \ p_2 = 1 + b, \ q_2 = 1 - b . $$
By part 3 of @thm:pltp-polar its polar is the convex hull of $(1/q_1, 0)$, $(-1/p_1, 0)$, $(0, 1/q_2)$ and $(0, -1/p_2)$. This quadrilateral has its diagonals on the axes, so its area is half the product of their lengths. With $1/p_1 + 1/q_1 = 2/(1 - a^2)$ and $1/p_2 + 1/q_2 = 2/(1 - b^2)$ we get
$$ \operatorname{vol}(Q - z) \operatorname{vol}((Q - z)^\circ) = 4 \cdot \frac12 \cdot \frac{2}{1 - a^2} \cdot \frac{2}{1 - b^2} = \frac{8}{(1 - a^2)(1 - b^2)} . $$ {#eq:plbd-square}
At $z = (0.5, 0)$ the product is $32/3 \approx 10.6667$, and at $z = (0.3, 0.4)$ it is $8/0.7644 \approx 10.4657$. The product is least at the centre, where it is $8$, and it tends to infinity when $z$ goes to the boundary.

So a fair comparison needs a choice of the point $0$. For each body $K$ with interior points we take the least value of $\operatorname{vol}((K - z)^\circ)$ over the interior points $z$. This least value is reached at exactly one point, the Santaló point of $K$ (@sec:plbd-santalo-point).

## The questions of this chapter

The polygons suggest two questions. Which bodies have the largest product, and which bodies have the smallest? The answers in this chapter are as follows.

- The product is at most $\kappa_n^2$, the product of the ball. This is the Blaschke-Santaló inequality (@sec:plbd-inequality), and equality holds exactly for ellipsoids (@sec:plbd-equality).
- Mahler conjectured that the product is at least $4^n/n!$ for bodies with a centre, the value of the cube, and at least $(n + 1)^{n+1}/(n!)^2$ for all bodies, the value of the simplex. In the plane these are the values $8$ of the square and $6.75$ of the triangle. In general they are still conjectures (@sec:plbd-mahler, @sec:plbd-lower).
- The conjectures hold for bodies with the symmetries of the cube (@sec:plbd-mahler), in the plane and for zonoids (@sec:plbd-cases). The best general lower bound is stated in @sec:plbd-lower.

The tools are the polar body and its volume as an integral over the sphere (@sec:plbd-polar), Steiner symmetrization from Chapter 8 and the inequality of Brunn and Minkowski from Chapter 5.

::: check chk:plbd-opening

1. Find $\operatorname{vol}(P_8)$, $\operatorname{vol}(P_8^\circ)$ and their product, and compare the product with the table.
2. Find the vertices of $(Q - z)^\circ$ for $Q = [-1, 1]^2$ and $z = (0.5, 0)$, and check that its area is $8/3$.
3. Why is $m^2 \sin^2(\pi/m) < \pi^2$ for each $m \ge 3$?
:::
