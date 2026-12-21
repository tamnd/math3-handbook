---
title: Exercises
---

::: exercise exr:lgb-three-right-angles {level=1}
1. Find a geodesic triangle on the unit sphere with three right angles, and check @thm:lgb-girard for it.
2. Show that on the sphere of radius $r$ each geodesic triangle with three right angles has the area $\pi r^2/2$, an eighth of the sphere.
3. Can a geodesic triangle in the plane, or on a surface with $K \le 0$, have three right angles?
:::

::: exercise exr:lgb-disc {level=1}
Check @thm:lgb-gauss-bonnet in the plane for the following simple regions, with the boundary run counterclockwise.

1. A square with the side $c$.
2. The half-disc $x^2 + y^2 \le r^2$, $y \ge 0$.
:::

::: exercise exr:lgb-cap-holonomy {level=1}
On the sphere of radius $r$, let $C_\rho$ be the circle of the points at the distance $\rho$ from the north pole along the sphere, with $0 < \rho < \pi r$.

1. Use @thm:lgb-holonomy to find the holonomy angle of $C_\rho$, run so that the cap around the north pole lies on its left.
2. Find the holonomy angle divided by the area of the cap, and compare it with @prop:lgb-small-loop.
3. For which $\rho$ is the holonomy angle a multiple of $2\pi$?
:::

::: exercise exr:lgb-spherical-area {level=2}
1. The points $(1, 1, 1)/\sqrt3$, $(1, -1, -1)/\sqrt3$, $(-1, 1, -1)/\sqrt3$ and $(-1, -1, 1)/\sqrt3$ are the vertices of a regular tetrahedron. The great circles through pairs of them cut the unit sphere into four congruent geodesic triangles. Use @thm:lgb-girard to find the angles of these triangles.
2. Check the result of item 1 by finding the angle at one vertex from the tangents of the two sides, as in the proof of @thm:lgb-girard.
3. The great circles through the pairs of neighbouring vertices of a cube cut the unit sphere into six congruent geodesic quadrilaterals. Use @thm:lgb-angle-sum to find their angles, and check the result at a vertex of the cube.
:::

::: exercise exr:lgb-pseudosphere-triangle {level=2}
This exercise checks the numbers of @ex:lgb-pseudosphere-triangle, with $A = (0, 1.5)$, $B = (0, 4)$ and $C = (1.5, 2.5)$ in the half-plane.

1. Find the centres and the radii of the half-circles through $A$ and $C$ and through $B$ and $C$ that have their centres on the $u$-axis.
2. Show that the angles of the triangle are $\arctan\frac{18}{25}$ at $A$, $\arctan\frac85$ at $B$, and the angle between the radii of the two half-circles at $C$. Find them in degrees.
3. Find the area $\iint dv\,du/v^2$ of the triangle in closed form, using $\int du/\sqrt{R^2 - (u - c)^2} = \arcsin\big((u - c)/R\big)$. Check that it is $\pi$ minus the angle sum.
:::

::: exercise exr:lgb-latitude-region {level=2}
Let $-\pi/2 < v_0 < \pi/2$, and use the chart and the results of @ex:lgb-latitude on the unit sphere with the outward normal.

1. Show that the latitude $v = v_0$, run to the east, is the positively oriented boundary of the cap $z \ge \sin v_0$. Check @thm:lgb-gauss-bonnet for the cap.
2. Run the latitude to the west. Show that its geodesic curvature is $-\tan v_0$, and check @thm:lgb-gauss-bonnet for the cap $z \le \sin v_0$.
3. The cap $z \ge \sin v_0$ contains the north pole, which the chart misses. Name a chart in which the cap is a simple region.
:::

::: exercise exr:lgb-paris {level=2}
Use the model of @sec:lgb-holonomy, with the sidereal day of $23.93$ hours.

1. Paris lies at the latitude $48.85^\circ$ north. Find the angle by which the plane of a Foucault pendulum in Paris turns in one sidereal day and in one hour, and the time for one full turn.
2. A pendulum with a wire of length $L = 67$ m swings with the period $2\pi\sqrt{L/g}$, where $g = 9.81\ \mathrm{m/s^2}$. Find the period and the turn of the plane during one swing in Paris.
3. Find the latitudes at which the plane turns by $90^\circ$ in one sidereal day.
:::

::: exercise exr:lgb-angle-derivative {level=3}
Prove @thm:lgb-angle-derivative without a chart. Put $\mathbf{u} = \mathbf{N} \times \mathbf{v}$, so that $\mathbf{w} = \cos\varphi\,\mathbf{v} + \sin\varphi\,\mathbf{u}$ and $\mathbf{N} \times \mathbf{w} = \cos\varphi\,\mathbf{u} - \sin\varphi\,\mathbf{v}$. Compute $\mathbf{w}' \cdot (\mathbf{N} \times \mathbf{w})$, and use the relations between $\mathbf{u}$, $\mathbf{v}$ and their derivatives.
:::

::: exercise exr:lgb-cylinder-geodesics {level=3}
On the cylinder $\mathbf{x}(u, v) = (\cos u, \sin u, v)$, let $\boldsymbol{\gamma}_1(t) = \mathbf{x}(0, t)$ and $\boldsymbol{\gamma}_2(t) = \mathbf{x}(t, ct)$ with $c > 0$.

1. Show that $\boldsymbol{\gamma}_1$ and $\boldsymbol{\gamma}_2$ are geodesics through $\mathbf{x}(0, 0)$ that meet again at $\mathbf{x}(0, 2\pi c)$, and find the angles between them at the two points.
2. Suppose that the two arcs between these points bound a simple region. What would @thm:lgb-gauss-bonnet say? Show that this is false.
3. Explain why there is no contradiction with @prop:lgb-no-digon.
:::

::: exercise exr:lgb-annulus {level=3}
1. Let $-\pi/2 < v_1 < v_2 < \pi/2$, and let $Z$ be the zone $\sin v_1 \le z \le \sin v_2$ of the unit sphere. Run its lower circle to the east and its upper circle to the west, so that $Z$ lies on the left of both. Show that
$$ \oint_{\partial Z} \kappa_g\,ds + \iint_Z K\,dA = 0 . $$
2. Let $Z$ be a region of a surface that two arcs cut into two simple regions $R_1$ and $R_2$, so that each arc joins the outer boundary of $Z$ to the inner one. Apply @thm:lgb-gauss-bonnet to $R_1$ and $R_2$ and add. Show that the sum of $\oint \kappa_g\,ds$ over both boundary curves of $Z$ and $\iint_Z K\,dA$ is $0$, if the boundary curves are smooth.
:::

::: exercise exr:lgb-holonomy-per-area {level=3}
Use the torus $\mathbf{x}(u, v) = ((2 + \cos v)\cos u, \ (2 + \cos v)\sin u, \ \sin v)$ and the rectangle $Q = [u_0, u_1] \times [v_0, v_1]$ of its chart, with $v_1 - v_0 < 2\pi$.

1. Integrate @eq:lgb-parallel along the four sides of the boundary of $Q$, and show that the holonomy angle is $(u_1 - u_0)(\sin v_1 - \sin v_0)$, the value in the table of @sec:lgb-holonomy.
2. Divide by the area of the image of $Q$, and find the limit as $u_1 \to u_0$ and $v_1 \to v_0$. Compare it with $K$.
3. Find a rectangle with $v_0 < v_1$ whose boundary has the holonomy angle $0$, although $K \ne 0$ at almost all its points.
:::

::: exercise exr:lgb-gauss1827 {level=4 source=gauss1827}
In Article 20 of his Disquisitiones of 1827 [@gauss1827], Gauss proves that in a triangle formed by shortest lines on a curved surface, the excess of the sum of the angles over two right angles equals the integral curvature of the triangle. His integral curvature of a region is the area of its image on the auxiliary sphere under the Gauss map, with a sign.

1. Show that his integral curvature is $\iint K\,dA$, by @thm:gcv-area-ratio.
2. State his theorem in the terms of @thm:lgb-angle-sum.
3. In Articles 26 to 29 Gauss compares a small geodesic triangle with the plane triangle that has the same sides, as in @thm:lgb-legendre. On the sphere of radius $r$, show that the excess of a triangle with the sides of length about $\ell$ is of the order of $\ell^2/r^2$, and find the excess of a triangle with three sides of $100$ km on a sphere of radius $6371$ km.
:::

::: exercise exr:lgb-bonnet1848 {level=4 source=bonnet1848}
In his memoir of 1848 [@bonnet1848], Bonnet defines the geodesic curvature of a curve on a surface. Take a part of a surface with the geometry of a disc, bounded by a closed curve with no corners. Bonnet proves that the integral of the geodesic curvature along the boundary and the integral curvature of the part add up to $2\pi$.

1. Show that this is @thm:lgb-gauss-bonnet for a simple region with a smooth boundary.
2. Show that the theorem for a geodesic triangle (@thm:lgb-angle-sum) follows from Bonnet's statement, if the corners of the triangle are rounded off by small arcs of circles in a chart and the arcs shrink to the corners.
3. Explain why Bonnet's statement needs the condition on the geometry of the part, with the example of a zone of the sphere from @exr:lgb-annulus.
:::

::: exercise exr:lgb-foucault1851 {level=4 source=foucault1851}
In his note of 1851 [@foucault1851], Foucault describes a pendulum with a long wire and a heavy ball. He argues that at a pole the plane of the swing stays fixed in space while the Earth turns under it, so that it turns against the ground once in a sidereal day. At a latitude $v_0$ he states that the turn against the ground is the turn of the Earth times the sine of the latitude.

1. Show that his statement at a pole is @prop:lgb-foucault with $v_0 = \pi/2$.
2. Derive his statement at the latitude $v_0$ from @prop:lgb-foucault.
3. Another argument splits the angular velocity of the Earth into a vertical part and a horizontal part at the place of the pendulum. Find the vertical part, and explain why only this part turns the plane of the swing against the ground.
:::

::: exercise exr:lgb-torus-holonomy-compute {level=2 compute=true}
Use `Holonomy`, `Rectangle` and `Circle` of the package `examples/G3/holonomy` with the torus of @sec:lgb-holonomy.

1. Find the holonomy angle of the parallel $v = v_0$ for $v_0 = 0.5$, $1$, $2$ and $3$. Write the parallel as one `Piece`, $t \mapsto (2\pi t, v_0)$. Compare with $-2\pi\sin v_0$, and explain the value by the computation of @exr:lgb-holonomy-per-area for the rectangle $[0, 2\pi] \times [v_0, \pi]$.
2. Find the holonomy angle of the meridian $u = 0$ and of the outer and inner equators $v = 0$ and $v = \pi$.
3. For the circles of radius $\rho = 0.4$, $0.2$, $0.1$ about $(0, 0.6)$ in the $(u, v)$ plane, find the holonomy angle divided by the area of the image, and the error against $K = \cos 0.6/(2 + \cos 0.6)$.
:::

::: exercise exr:lgb-lean {level=2 lean=true}
In the plane, the exterior angles of a triangle add up to $2\pi$, which is @eq:lgb-turning for a triangle. Complete the proof. The lemma `EuclideanGeometry.angle_add_angle_add_angle_eq_pi` helps.

```lean
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) (hAB : A ≠ B) (hBC : B ≠ C) (hCA : C ≠ A) :
    (Real.pi - ∠ C A B) + (Real.pi - ∠ A B C) + (Real.pi - ∠ B C A) = 2 * Real.pi := by
  sorry
```
:::

::: lean exr:lgb-lean
:::
