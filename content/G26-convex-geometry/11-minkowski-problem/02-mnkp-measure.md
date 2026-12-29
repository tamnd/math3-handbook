---
title: The surface area measure
---

## The measure and its first properties

Let $n \ge 2$ and let $K$ be a convex body in $\mathbb{R}^n$. Chapter 6 gives $K$ the measure $S_K = S(K, \dots, K, \cdot)$ on $S^{n-1}$, the mixed area measure of $n - 1$ copies of $K$ (@def:mixv-area-measure). It is the only finite Borel measure on the sphere such that
$$ n V(K[n-1], L) = \int_{S^{n-1}} h_L \, dS_K \quad \text{for every convex body } L , $$ {#eq:mnkp-defining}
by part 1 of @thm:mixv-area-measure. We call $S_K$ the **surface area measure** of $K$. For a polytope $P$ with interior points, part 2 of the same theorem gives
$$ S_P = \sum_{u \in U(P)} |F(P, u)|_{n-1} \, \delta_u , $$
a point mass at each facet normal, of the size of the facet. For the unit ball, $S_B = \sigma$, the surface measure of the sphere (@prop:mixv-ball-measure). In the plane, $S_K$ moves the length of the boundary to the normals: a polygon has the mass $|e|$ at the outer normal of each edge $e$, as in Section 11.1.

The next proposition collects the properties of $S_K$ that the Minkowski problem needs. For an orthogonal map $g$ and a measure $\mu$ on $S^{n-1}$, the image measure $g_* \mu$ is $A \mapsto \mu(g^{-1} A)$, so that $\int f \, d(g_* \mu) = \int f \circ g \, d\mu$. For $v \in \mathbb{R}^n$ and a real number $t$ we write $t_+ = \max(t, 0)$, and $K | v^\perp$ is the orthogonal projection of $K$ onto $v^\perp$.

::: proposition prop:mnkp-area-measure (Properties of the surface area measure) {lean="none: Mathlib has no mixed volumes and no surface area measure"}
Let $n \ge 2$ and let $K$ be a convex body in $\mathbb{R}^n$.

1. The total mass is $S_K(S^{n-1}) = S(K)$, and $\operatorname{vol}(K) = \frac1n \int h_K \, dS_K$.
2. The centroid is $0$: $\int_{S^{n-1}} u \, dS_K(u) = 0$.
3. For each unit vector $v$,
   $$ \int_{S^{n-1}} |\langle u, v \rangle| \, dS_K(u) = 2 |K | v^\perp|_{n-1}, \qquad \int_{S^{n-1}} \langle u, v \rangle_+ \, dS_K(u) = |K | v^\perp|_{n-1} . $$ {#eq:mnkp-shadow}
4. $S_{K + x} = S_K$ for $x \in \mathbb{R}^n$, $S_{\lambda K} = \lambda^{n-1} S_K$ for $\lambda \ge 0$, and $S_{gK} = g_* S_K$ for each orthogonal map $g$.
5. If $K$ has interior points, then $S_K(\{u : \langle u, v \rangle > 0\}) > 0$ for each unit vector $v$.
6. If $\dim K = n - 1$ and $K \subseteq v^\perp + x$ with $|v| = 1$, then $S_K = |K|_{n-1} (\delta_v + \delta_{-v})$. If $\dim K \le n - 2$, then $S_K = 0$.
7. So $K$ has interior points if and only if $S_K$ is not concentrated on a great subsphere $S^{n-1} \cap v^\perp$.
:::

A measure $\mu$ is concentrated on a set $E$ if $\mu(S^{n-1} \setminus E) = 0$.

::: proof
*Part 1.* By part 3 of @thm:mixv-area-measure the mass is $nV(K[n-1], B)$, and this is $S(K)$ by @def:isym-surface-area. Put $L = K$ in @eq:mnkp-defining; then $nV(K, \dots, K) = n \operatorname{vol}(K)$ by @thm:mixv-rules.

*Part 2.* This is part 3 of @thm:mixv-area-measure.

*Part 3.* The first formula is @eq:mixv-cauchy. Since $t_+ = \frac12 (|t| + t)$, the second formula follows from the first and part 2.

*Part 4.* By @thm:mixv-rules (part 3), $nV((K + x)[n-1], L) = nV(K[n-1], L)$ for every body $L$. So $S_K$ satisfies @eq:mnkp-defining for the body $K + x$, and the uniqueness in @thm:mixv-area-measure gives $S_{K + x} = S_K$. By part 2 of @thm:mixv-rules, $V(\lambda K[n-1], L) = \lambda^{n-1} V(K[n-1], L)$, so $\lambda^{n-1} S_K$ satisfies @eq:mnkp-defining for $\lambda K$. For an orthogonal map $g$ we have $h_{g^{-1} L}(u) = \sup_{x \in L} \langle g^{-1} x, u \rangle = h_L(g u)$. By part 4 of @thm:mixv-rules with $|\det g| = 1$,
$$ n V(gK[n-1], L) = n V(K[n-1], g^{-1} L) = \int h_L(g u) \, dS_K(u) = \int h_L \, d(g_* S_K) , $$
and uniqueness gives $S_{gK} = g_* S_K$.

*Part 5.* Let $x$ be an interior point, with $x + rB \subseteq K$ for some $r > 0$. Then $K | v^\perp$ contains a ball of radius $r$ in $v^\perp$, so $|K | v^\perp|_{n-1} > 0$. By @eq:mnkp-shadow, $\int \langle u, v \rangle_+ \, dS_K(u) > 0$. The integrand is $0$ outside the open half $\{\langle u, v \rangle > 0\}$, so this half has positive measure.

*Part 6.* The first claim is @prop:mixv-flat. If $\dim K \le n - 2$, then $S(K) = 0$ by @def:isym-surface-area, so the measure $S_K$ has the mass $0$ by part 1.

*Part 7.* If $K$ has interior points and $v$ is a unit vector, part 5 gives positive mass to $\{\langle u, v \rangle > 0\}$, a set outside $v^\perp$. If $\dim K = n - 1$, then $S_K$ lives on $\{v, -v\}$, and this set lies in $w^\perp$ for each unit vector $w \perp v$. If $\dim K \le n - 2$, then $S_K = 0$ is concentrated on every set.
:::

Parts 2 and 7 are the two necessary conditions of the Minkowski problem. A measure that is not concentrated on a great subsphere is also not concentrated on a closed half of the sphere when its centroid is $0$. Indeed, if $\mu$ is concentrated on $\{\langle u, v \rangle \ge 0\}$, then $0 = \int \langle u, v \rangle \, d\mu \ge 0$ forces $\langle u, v \rangle = 0$ $\mu$-almost everywhere, so $\mu$ is concentrated on $v^\perp$. For a finite set of normals $u_i$ with masses $a_i > 0$ the two conditions say this: $\sum_i a_i u_i = 0$, and the $u_i$ do not lie in a closed half of the sphere.

## A body with a corner and a curve

The measure of a curved body is a limit of the measures of polytopes. By part 5 of @thm:mixv-area-measure, if $K_k \to K$ in the Hausdorff metric, then $S_{K_k} \to S_K$ weakly: $\int f \, dS_{K_k} \to \int f \, dS_K$ for every continuous function $f$ on the sphere (@def:rmk-weak-convergence).

::: example ex:mnkp-half-disc (The half disc)
Let $H = \{x \in \mathbb{R}^2 : |x| \le 1, \; x_2 \ge 0\}$. For a unit vector $u = (\cos\theta, \sin\theta)$ we write $u = u(\theta)$. We claim that
$$ \int_{S^1} f \, dS_H = \int_0^\pi f(u(\theta)) \, d\theta + 2 f(-e_2) \quad \text{for } f \in C(S^1) . $$
For $m \ge 1$ let $P_m$ be the polygon with the vertices $u(k\pi/m)$, $k = 0, \dots, m$. It has the base $[-e_1, e_1]$ of length $2$ with the normal $-e_2$, and $m$ chords of length $2 \sin(\pi/(2m))$ with the normals $u(\theta_k)$, $\theta_k = (k + \frac12)\pi/m$. So
$$ \int f \, dS_{P_m} = 2 f(-e_2) + \frac{2 \sin(\pi/(2m))}{\pi/m} \sum_{k=0}^{m-1} f(u(\theta_k)) \, \frac{\pi}{m} . $$
The fraction tends to $1$ and the sum is a Riemann sum of the continuous function $f(u(\theta))$ on $[0, \pi]$. So the right side tends to the claimed value. The polygon $P_m$ lies in $H$, and $H$ lies in $P_m + (1 - \cos(\pi/(2m))) B$, since each point of an arc lies within this distance of its chord. So $P_m \to H$, and $S_{P_m} \to S_H$ weakly. Two weak limits of one sequence agree on $C(S^1)$, and a finite measure on $S^1$ is fixed by its integrals of continuous functions (@thm:rmk-riesz, @thm:rmk-regular). This proves the claim.

The total mass is $\pi + 2$, the perimeter of $H$. The centroid is
$$ \int_0^\pi (\cos\theta, \sin\theta) \, d\theta + 2(0, -1) = (0, 2) + (0, -2) = 0 , $$
as part 2 says. The measure has a density on the upper half of the circle and an atom at $-e_2$. The atom comes from the flat edge, and the density $1$ is the radius of the curved part.
:::

The same method gives the measure of other bodies made of flat and round pieces. @exr:mnkp-three-bodies asks for a box, a cylinder and a half ball. Section 11.8 gives the density for smooth bodies: it is the reciprocal of the Gauss curvature.

::: pitfall pit:mnkp-area-not-additive (The measure is not additive)
For two bodies $K$ and $L$, the measure $S_{K + L}$ is in general not $S_K + S_L$. By part 4 of @thm:mixv-area-measure, $S_{K + L}$ is a sum of $2^{n-1}$ mixed area measures, and only in the plane, where $n - 1 = 1$, does it reduce to $S_K + S_L$. In $\mathbb{R}^3$, a square $Q$ in the plane $x_3 = 0$ and a segment $I$ along $e_3$ have $S_Q = |Q|(\delta_{e_3} + \delta_{-e_3})$ and $S_I = 0$, but the box $Q + I$ has four more facets. @exr:mnkp-plane-sum treats the plane.
:::

## What the measure does not see

The measure $S_K$ does not change under translations. Part 4 says more: it changes under rotations in the same way as the body. So it can at best determine the body up to a translation, and Section 11.3 proves that it does so for bodies with interior points. For flat bodies it determines little: by part 6, a square and a disc of the same area in one plane of $\mathbb{R}^3$ have the same measure. The disc has $S_D = \pi(\delta_{e_3} + \delta_{-e_3})$, and so has the square of side $\sqrt\pi$ in the same plane.

::: check chk:mnkp-measure

1. Find $S_P$ for the unit square $[0, 1]^2$ and check parts 1 to 3 for it with $v = (1, 1)/\sqrt2$.
2. Let $K$ be a convex body in $\mathbb{R}^3$ with $S_K(\{u_3 > 0\}) = 0$. What can you say about $K$?
3. Use part 4 to find $S_{2B + e_1}$ in $\mathbb{R}^3$.
:::
