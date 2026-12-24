---
title: Solutions
---

## Check yourself

::: answer chk:lgb-angles
1. $\mathbf{x}_r = (\cos\theta, \sin\theta, 0)$ and $\mathbf{x}_\theta = (-r\sin\theta, r\cos\theta, 0)$, so $E = 1$, $F = 0$, $G = r^2$, and the chart normal is $(0, 0, 1)$. Then $\mathbf{e}_1 = (\cos\theta, \sin\theta, 0)$ and $\mathbf{e}_2 = (-\sin\theta, \cos\theta, 0)$. With $F = 0$, @eq:lgb-ab gives $a = -E_\theta/(2r) = 0$ and $b = G_r/(2r) = 1$.
2. Run the circle as $r = r_0$, $\theta = s/r_0$. Its tangent is $\mathbf{e}_2$, so $\varphi = \pi/2$ is constant, and @eq:lgb-kappa-g gives $\kappa_g = 0 + 0 + b\,\frac{d\theta}{ds} = 1/r_0$.
3. $(-\mathbf{w})' \cdot (\mathbf{N} \times (-\mathbf{w})) = \mathbf{w}' \cdot (\mathbf{N} \times \mathbf{w})$, since the two signs cancel.
:::

::: answer chk:lgb-simple-regions
1. At each corner the tangent turns to the right by a right angle, so each exterior angle is $-\pi/2$. The sides are straight, so the left side of @eq:lgb-turning is $4 \cdot (-\pi/2) = -2\pi$. A clockwise curve has the rotation index $-1$.
2. The equator bounds the northern and the southern hemisphere. Each of them contains a pole, and the chart misses both poles. So neither hemisphere is the image of a region of the domain of the chart.
3. With the interior angles $\iota_i$ we have $\theta_i = \pi - \iota_i$, so the exterior angles are $\frac{\pi}{2}$, $\frac{\pi}{2}$ and $\frac{2\pi}{3}$. Their sum is $\frac{5\pi}{3}$, and the sides must make up the remaining $\frac{\pi}{3}$ by their geodesic curvature and the curvature of the region.
:::

::: answer chk:lgb-theorem
1. With $K = 1$, @eq:lgb-gauss-bonnet gives $\pi + A = 2\pi$, so $A = \pi$.
2. $\oint \kappa_g\,ds = \frac1r \cdot 2\pi r = 2\pi$, the plane has $K = 0$, and there are no vertices. The sum is $2\pi$.
3. $\oint \kappa_g\,ds = 2\pi - \iint_R K\,dA$, and $\iint_R K\,dA \le 0$.
:::

::: answer chk:lgb-triangles
1. The excess is $\frac{\pi}{2} + \frac{\pi}{3} + \frac{\pi}{3} - \pi = \frac{\pi}{6}$, and this is the area.
2. No. Two right angles give a sum greater than $\pi$, since the third angle is positive. But @thm:lgb-angle-sum gives a sum of $\pi + \iint K\,dA < \pi$.
3. By @thm:lgb-angle-sum with $n = 4$, $2\pi = 2\pi + \iint K\,dA$, so the total curvature is $0$.
:::

::: answer chk:lgb-holonomy
1. The cap $z \ge \frac12$ lies north of the latitude $v_0 = \pi/6$, and its area is $2\pi(1 - \frac12) = \pi$. So the holonomy angle is $\pi$: the vector comes back reversed.
2. The cylinder has $K = 0$, and a parallel field along the circle keeps a constant angle with the circle, which is a geodesic. So the vector does not turn. @thm:lgb-holonomy does not apply, because the circle does not bound a simple region; here the result is $0$ all the same.
3. $23.93/\lvert\sin v_0\rvert = 47.86$ gives $\lvert\sin v_0\rvert = \frac12$, so at the latitudes $30^\circ$ north and south.
:::

::: answer chk:lgb-consequences
1. No. By @thm:lgb-angle-sum the sum is $\pi + \iint K\,dA$, and the integral is negative, since $K < 0$ on the triangle, which has a positive area.
2. The waist circle goes around the hyperboloid, and it is not the boundary of a simple region. The hyperboloid is not a disc inside the circle.
3. By @prop:lgb-small-loop, $K(\mathbf{p}) \approx -0.003/0.01 = -0.3$.
:::

## Exercises

::: solution exr:lgb-three-right-angles
1. Take the vertices $(0, 0, 1)$, $(1, 0, 0)$ and $(0, 1, 0)$. The sides lie in the coordinate planes, which meet at right angles, so all three angles are $\pi/2$. The excess is $\pi/2$, and the triangle is an eighth of the sphere, with the area $4\pi/8 = \pi/2$.
2. By @thm:lgb-girard the area is $r^2(\frac{3\pi}{2} - \pi) = \pi r^2/2$, and the sphere has the area $4\pi r^2$.
3. No. By @thm:lgb-angle-sum the sum of the angles is $\pi + \iint K\,dA \le \pi$, but three right angles add up to $\frac{3\pi}{2}$.
:::

::: solution exr:lgb-disc
1. The sides have $\kappa_g = 0$, each corner has the exterior angle $\pi/2$, and $K = 0$. The sum is $4 \cdot \frac{\pi}{2} = 2\pi$.
2. Run the diameter from $(-r, 0)$ to $(r, 0)$ and then the half-circle back. The diameter has $\kappa_g = 0$. The half-circle has $\kappa_g = 1/r$ and the length $\pi r$, which gives $\pi$. At $(r, 0)$ the tangent turns from $(1, 0)$ to $(0, 1)$, and at $(-r, 0)$ from $(0, -1)$ to $(1, 0)$, so both exterior angles are $\pi/2$. The sum is $\pi + \pi = 2\pi$.
:::

::: solution exr:lgb-cap-holonomy
1. The cap has the area $2\pi r^2(1 - \cos(\rho/r))$ and $K = 1/r^2$, so the holonomy angle is $2\pi(1 - \cos(\rho/r))$, modulo $2\pi$.
2. The quotient is $1/r^2$ for each $\rho$. This is $K$ at each point, as @prop:lgb-small-loop says in the limit.
3. Since $0 < 1 - \cos(\rho/r) < 2$, the angle is a multiple of $2\pi$ only when $\cos(\rho/r) = 0$, so for $\rho = \pi r/2$: the cap is a hemisphere, and its boundary is a great circle.
:::

::: solution exr:lgb-spherical-area
1. Each triangle has the area $4\pi/4 = \pi$, so its angle sum is $2\pi$. The symmetries of the tetrahedron permute the vertices of one triangle in all ways, so its three angles are equal, and each is $2\pi/3$.
2. Let $A = (1, 1, 1)/\sqrt3$, $B = (1, -1, -1)/\sqrt3$, $C = (-1, 1, -1)/\sqrt3$. Then $A \cdot B = A \cdot C = B \cdot C = -\frac13$. The tangents at $A$ are $\mathbf{t}_B = B + \frac13 A$ and $\mathbf{t}_C = C + \frac13 A$, with $\mathbf{t}_B \cdot \mathbf{t}_C = -\frac13 - \frac29 + \frac19 = -\frac49$ and $\lVert \mathbf{t}_B \rVert^2 = \lVert \mathbf{t}_C \rVert^2 = 1 - \frac29 + \frac19 = \frac89$. So the cosine of the angle is $-\frac12$, and the angle is $2\pi/3$.
3. Each quadrilateral has the area $4\pi/6 = 2\pi/3$. By @thm:lgb-angle-sum with $n = 4$, the angle sum is $2\pi + 2\pi/3$, and by symmetry each angle is $2\pi/3$. Three faces of the cube meet at each vertex, and $3 \cdot 2\pi/3 = 2\pi$, as it must be.
:::

::: solution exr:lgb-pseudosphere-triangle
1. A centre $(c, 0)$ at the same distance from $A$ and $C$ satisfies $c^2 + 2.25 = (1.5 - c)^2 + 6.25$, so $c = 25/12$ and $R_1^2 = 949/144$, $R_1 \approx 2.5672$. For $B$ and $C$, $c^2 + 16 = (1.5 - c)^2 + 6.25$ gives $c = -5/2$ and $R_2^2 = 89/4$, $R_2 \approx 4.7170$.
2. The tangent of a half-circle is at a right angle to its radius. At $A$ the radius is $(-\frac{25}{12}, \frac32)$, so the tangent of $AC$ points along $(\frac32, \frac{25}{12})$, and its angle with the upward direction of $AB$ has the tangent $\frac{3/2}{25/12} = \frac{18}{25}$: $35.75^\circ$. At $B$ the radius is $(\frac52, 4)$ and the tangent of $BC$ points along $(4, -\frac52)$; with the downward direction the tangent of the angle is $\frac85$: $57.99^\circ$. At $C$ the angle between the circles is the angle between the radii $(-\frac{7}{12}, \frac52)$ and $(4, \frac52)$, with the cosine $94/\sqrt{84461} \approx 0.3234$: $71.13^\circ$. The sum is $164.88^\circ$.
3. With $v_1(u) = \sqrt{R_1^2 - (u - \frac{25}{12})^2}$ below and $v_2(u) = \sqrt{R_2^2 - (u + \frac52)^2}$ above, the inner integral is $1/v_1 - 1/v_2$, and
$$ A = \arcsin\frac{25}{\sqrt{949}} - \arcsin\frac{7}{\sqrt{949}} - \arcsin\frac{8}{\sqrt{89}} + \arcsin\frac{5}{\sqrt{89}} \approx 0.26394 . $$
Then $\pi - A \approx 2.87765$, which is $164.88^\circ$.
:::

::: solution exr:lgb-latitude-region
1. The normal is $\mathbf{x}$, the tangent is $\mathbf{e}_1$ (east), and $\mathbf{N} \times \mathbf{e}_1 = \mathbf{e}_2$ points north, into the cap. So the cap lies on the left. The boundary has $\kappa_g = \tan v_0$ and the length $2\pi\cos v_0$, so $\oint \kappa_g\,ds = 2\pi\sin v_0$. The cap has $K = 1$ and the area $2\pi(1 - \sin v_0)$. The sum is $2\pi$.
2. The reversed curve $\boldsymbol{\beta}(s) = \boldsymbol{\alpha}(-s)$ has $\boldsymbol{\beta}' = -\boldsymbol{\alpha}'$ and $\boldsymbol{\beta}'' = \boldsymbol{\alpha}''$, so its geodesic curvature $\boldsymbol{\beta}'' \cdot (\mathbf{N} \times \boldsymbol{\beta}')$ is $-\tan v_0$. The south cap lies on its left, with the area $2\pi(1 + \sin v_0)$. The sum is $-2\pi\sin v_0 + 2\pi(1 + \sin v_0) = 2\pi$.
3. The stereographic chart from the south pole (@prop:rsf-stereographic), in which the cap is a disc about the origin. For the south cap, the chart from the north pole.
:::

::: solution exr:lgb-paris
1. $\sin 48.85^\circ \approx 0.7530$. In a sidereal day the plane turns by $360^\circ \cdot 0.7530 \approx 271.1^\circ$, clockwise, which is $11.33^\circ$ an hour. A full turn takes $23.93/0.7530 \approx 31.8$ hours.
2. The period is $2\pi\sqrt{67/9.81} \approx 16.42$ s. In one swing the plane turns by $11.33^\circ \cdot 16.42/3600 \approx 0.052^\circ$, about $3$ minutes of arc.
3. $360^\circ \lvert\sin v_0\rvert = 90^\circ$ gives $\lvert\sin v_0\rvert = \frac14$, so $v_0 \approx \pm 14.48^\circ$.
:::

::: solution exr:lgb-angle-derivative
Hint. Differentiate: $\mathbf{w}' = \varphi'(-\sin\varphi\,\mathbf{v} + \cos\varphi\,\mathbf{u}) + \cos\varphi\,\mathbf{v}' + \sin\varphi\,\mathbf{u}'$. Since $\mathbf{v}$ and $\mathbf{u}$ are unit vectors, $\mathbf{v}' \cdot \mathbf{v} = \mathbf{u}' \cdot \mathbf{u} = 0$, and since $\mathbf{u} \cdot \mathbf{v} = 0$, $\mathbf{u}' \cdot \mathbf{v} = -\mathbf{v}' \cdot \mathbf{u}$. The dot product with $\cos\varphi\,\mathbf{u} - \sin\varphi\,\mathbf{v}$ is then $\varphi' + (\cos^2\varphi + \sin^2\varphi)\,\mathbf{v}' \cdot \mathbf{u}$, and $\mathbf{v}' \cdot \mathbf{u} = [D\mathbf{v}/dt]$ by @eq:lgb-algebraic.
:::

::: solution exr:lgb-cylinder-geodesics
Hint. The chart is a local isometry from the plane, so the images of the lines $u = 0$ and $v = cu$ are geodesics. At $t = 2\pi$ the helix is at $\mathbf{x}(2\pi, 2\pi c) = \mathbf{x}(0, 2\pi c)$. At both points the angle between them is the angle between $(0, 1)$ and $(1, c)$, which is $\arctan(1/c)$. A simple region bounded by the two arcs would have $K = 0$, $\kappa_g = 0$ and two vertices, so @thm:lgb-gauss-bonnet would give $\theta_1 + \theta_2 = 2\pi$. But each exterior angle is less than $\pi$. The closed curve made of the two arcs goes once around the cylinder, and neither side of it is a compact region, so no simple region exists and @prop:lgb-no-digon says nothing.
:::

::: solution exr:lgb-annulus
Hint. 1. By @exr:lgb-latitude-region, $\oint \kappa_g\,ds$ is $2\pi\sin v_1$ on the lower circle and $-2\pi\sin v_2$ on the upper one. The zone has the area $2\pi(\sin v_2 - \sin v_1)$. The sum is $0$. 2. Each cut is run once in each direction, so the integrals of $\kappa_g$ along the cuts cancel. At each of the four ends of the cuts, the interior angles of $R_1$ and $R_2$ add up to $\pi$, so their exterior angles add up to $2\pi - \pi = \pi$. Adding the two theorems gives $4\pi = \oint_{\partial Z} \kappa_g\,ds + \iint_Z K\,dA + 4\pi$. Chapter 10 puts this together with the theorem for a disc into one formula with the Euler characteristic.
:::

::: solution exr:lgb-holonomy-per-area
Hint. 1. Here $a = \sin v$ and $b = 0$, so $\psi' = -u'\sin v$. On the bottom side $u$ goes from $u_0$ to $u_1$ at $v = v_0$, which adds $-(u_1 - u_0)\sin v_0$. On the top side $u$ goes back at $v = v_1$, which adds $(u_1 - u_0)\sin v_1$. The vertical sides have $u' = 0$. The frame is the same at the start and at the end. 2. The area is $(u_1 - u_0)\big(2(v_1 - v_0) + \sin v_1 - \sin v_0\big)$, and the quotient $(\sin v_1 - \sin v_0)/\big(2(v_1 - v_0) + \sin v_1 - \sin v_0\big)$ tends to $\cos v_0/(2 + \cos v_0) = K$. 3. $v_0 = 1$, $v_1 = \pi - 1$: the positive curvature of the outer part cancels the negative curvature of the inner part.
:::

::: solution exr:lgb-gauss1827
Source: Articles 20 and 26 to 29 of [@gauss1827]. 1. By @thm:gcv-area-ratio the signed area of the image of a small region under $\mathbf{N}$ is about $K$ times its area, and adding over a fine division gives $\iint K\,dA$. 2. For $n = 3$, @thm:lgb-angle-sum says that the angle sum minus $\pi$ is $\iint_T K\,dA$, which is Gauss's statement, since shortest lines are geodesics. 3. On the sphere the excess is the area over $r^2$, and a triangle with sides about $\ell$ has an area of the order of $\ell^2$. An equilateral triangle with the sides $100$ km has the area $\frac{\sqrt3}{4}\,100^2 \approx 4330$ km$^2$, so the excess is $4330/6371^2 \approx 1.067 \cdot 10^{-4}$, about $22''$.
:::

::: solution exr:lgb-bonnet1848
Source: [@bonnet1848]. 1. A part with the geometry of a disc and a smooth boundary is a simple region with no vertices, and the integral curvature is $\iint K\,dA$. 2. At a corner with the exterior angle $\theta$, replace the corner by a small arc along which the tangent turns by $\theta$. The arc adds about $\theta$ to $\oint \kappa_g\,ds$, and the change in the area tends to $0$. In the limit Bonnet's formula becomes @eq:lgb-gauss-bonnet with the vertices, and for a geodesic triangle it gives @thm:lgb-angle-sum. 3. For the zone of @exr:lgb-annulus the sum is $0$, not $2\pi$.
:::

::: solution exr:lgb-foucault1851
Source: [@foucault1851]. 1. With $v_0 = \pi/2$, $\sin v_0 = 1$: the plane turns against the ground by $2\pi$ in each turn of the Earth. 2. By @prop:lgb-foucault the parallel field turns against $\mathbf{e}_1$ by $2\pi\sin v_0$ in each turn, and $2\pi$ is the turn of the Earth. 3. Let $\omega$ be the angular velocity of the Earth along its axis. At the latitude $v_0$ the vertical part is $\omega\sin v_0$ and the horizontal part is $\omega\cos v_0$ along the meridian. The horizontal part tilts the ground about a horizontal axis and does not turn it about the vertical; the vertical part turns the ground under the plane at the rate $\omega\sin v_0$.
:::

::: solution exr:lgb-torus-holonomy-compute
1. With the piece $t \mapsto (2\pi t, v_0)$ the angles are $-3.012320$, $0.996067$, $0.569901$ and $-0.886683$, which are $-2\pi\sin v_0$ reduced to $(-\pi, \pi]$. As in @exr:lgb-holonomy-per-area, integrate $\psi' = -u'\sin v$ around the boundary of $[0, 2\pi] \times [v_0, \pi]$: the vertical sides cover the same meridian in opposite directions, and the side $v = \pi$ adds $0$. The result $2\pi(\sin\pi - \sin v_0)$ is the integral of $\cos v$ over the rectangle, the total curvature of the band between $v = v_0$ and $v = \pi$.
2. All three are $0$: the meridian has $u' = 0$, and $\sin v = 0$ on the two equators.
3. The quotients are about $0.28799$, $0.29109$ and $0.29186$, with the errors $-4.13 \cdot 10^{-3}$, $-1.03 \cdot 10^{-3}$ and $-2.6 \cdot 10^{-4}$ against $K \approx 0.29212$. Each halving of $\rho$ divides the error by $4$.
:::

::: solution exr:lgb-lean
The interior angles of a triangle add up to $\pi$, and the three exterior angles are $\pi$ minus these. With $p_3 = C$ and the fact $B \ne A$, the Mathlib lemma `angle_add_angle_add_angle_eq_pi` gives $\angle A B C + \angle B C A + \angle C A B = \pi$. These are the three angles of the goal, so `linarith` closes it.

```lean
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) (hAB : A ≠ B) (hBC : B ≠ C) (hCA : C ≠ A) :
    (Real.pi - ∠ C A B) + (Real.pi - ∠ A B C) + (Real.pi - ∠ B C A) = 2 * Real.pi := by
  have h := angle_add_angle_add_angle_eq_pi C hAB.symm
  linarith
```
:::
