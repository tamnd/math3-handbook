---
title: Geodesic triangles
---

In the plane the angles of a triangle add up to $\pi$. Draw a triangle on a ball with three arcs of great circles, and the sum is larger. For example, the triangle with one corner at the north pole and two on the equator, $90^\circ$ of longitude apart, has three right angles. On a saddle the sum is smaller. The local Gauss-Bonnet theorem gives the exact amount, and @fig:lgb-triangles shows the three cases.

## The angle sum

::: definition def:lgb-geodesic-triangle (Geodesic triangle)
A **geodesic polygon** is a simple region whose positively oriented boundary is a curvilinear polygon with sides that are arcs of geodesics (@def:geo-geodesic). A **geodesic triangle** is a geodesic polygon with three vertices. The interior angles of a geodesic polygon are the numbers $\pi - \theta_i$, where $\theta_i$ are its exterior angles.
:::

The interior angles lie in $(0, 2\pi)$, since the exterior angles lie in $(-\pi, \pi)$. A geodesic with unit speed has $\kappa_g = 0$ at each point, so along the sides of a geodesic polygon the first sum of @eq:lgb-gauss-bonnet is $0$.

::: theorem thm:lgb-angle-sum (The angle sum of a geodesic polygon) {lean="none: this library has only the step from the local Gauss-Bonnet formula, which is a hypothesis here"}
Let $P$ be a geodesic polygon with $n$ vertices and the interior angles $\alpha_1, \dots, \alpha_n$. Then
$$ \alpha_1 + \dots + \alpha_n = (n - 2)\pi + \iint_P K\,dA . $$ {#eq:lgb-angle-sum}
In particular a geodesic triangle $T$ with the interior angles $\alpha$, $\beta$, $\gamma$ has $\alpha + \beta + \gamma = \pi + \iint_T K\,dA$.
:::

::: proof
The sides have $\kappa_g = 0$, so @thm:lgb-gauss-bonnet gives $\iint_P K\,dA + \sum_{i=1}^{n} (\pi - \alpha_i) = 2\pi$. Solve for the sum of the $\alpha_i$.
:::

So the sign of $K$ decides the sign of the difference. Where $K > 0$ the angles of a geodesic triangle add up to more than $\pi$, where $K < 0$ to less, and on a surface with $K = 0$ to exactly $\pi$. The angles and the curvature are intrinsic, so a surveyor who measures the angles of large triangles on the ground can find the total curvature of the land inside them without leaving it.

::: figure fig:lgb-triangles {fig=g3-lgb-triangles width=1.0}
Three geodesic triangles. (a) On the unit sphere, with the vertices at the north pole and at the longitudes $0^\circ$ and $70^\circ$ of the equator. The angles are $70^\circ$, $90^\circ$ and $90^\circ$, and the sum exceeds $180^\circ$ by $70^\circ$, which is the area $7\pi/18$. (b) On a cylinder: the sides are two helices and a circle, and the sum is $180^\circ$. (c) On the pseudosphere, the triangle of @ex:lgb-pseudosphere-triangle: the sum is $164.9^\circ$, short of $180^\circ$ by the area $0.264$.
:::

::: example ex:lgb-cylinder-triangle (A triangle on a cylinder)
On the cylinder $\mathbf{x}(u, v) = (\cos u, \sin u, v)$ the coefficients are $E = G = 1$ and $F = 0$, so the chart is a local isometry from the plane, and $K = 0$. The geodesics are the images of the lines of the plane: the circles $v = \text{const}$, the vertical lines and the helices. Take the triangle of the plane with the vertices $(0, 0)$, $(2, 0)$ and $(1, 1.5)$. Its image is a geodesic triangle whose sides are an arc of the circle $v = 0$ and two arcs of helices. The chart keeps angles, so the interior angles are those of the plane triangle, and they add up to $\pi$, as @thm:lgb-angle-sum says for $K = 0$.
:::

## Girard's theorem

On a sphere of radius $r$ the curvature is the constant $1/r^2$, and the geodesics are the great circles. Then @thm:lgb-angle-sum turns into a formula for the area.

::: theorem thm:lgb-girard (Girard's theorem) {lean="none: this library has only the step from the angle sum of a geodesic triangle, which is a hypothesis here"}
A geodesic triangle $T$ on a sphere of radius $r$ with the interior angles $\alpha$, $\beta$, $\gamma$ has the area
$$ A(T) = r^2\,(\alpha + \beta + \gamma - \pi) . $$ {#eq:lgb-girard}
:::

::: proof
By @thm:lgb-angle-sum, $\alpha + \beta + \gamma - \pi = \iint_T r^{-2}\,dA = A(T)/r^2$.
:::

The number $\alpha + \beta + \gamma - \pi$ is the [spherical excess]{.idx} of the triangle. The theorem has a second proof that uses no curvature at all, and @fig:lgb-girard shows it. Two great half-circles from a point $\mathbf{p}$ to the opposite point $-\mathbf{p}$ cut the sphere into two [lunes]{.idx}. A lune with the angle $\alpha$ at its corners has the area $2\alpha r^2$. Indeed a rotation about the axis through $\mathbf{p}$ moves lunes onto lunes with the same angle, so the area of a lune is proportional to $\alpha$. For $\alpha = \pi$ the lune is a hemisphere, with the area $2\pi r^2$.

Now extend the three sides of $T$ to great circles. Each pair of these circles cuts the sphere into four lunes. At the vertex with the angle $\alpha$ take the lune that contains $T$ and the opposite lune, which contains the antipodal triangle $-T$. This gives two lunes with the angle $\alpha$, and in the same way two with the angle $\beta$ and two with $\gamma$. These six lunes cover the sphere. They cover each point of $T$ and of $-T$ three times, and each other point once, apart from the arcs of the three circles, which have no area. So
$$ 2(2\alpha r^2 + 2\beta r^2 + 2\gamma r^2) = 4\pi r^2 + 2A(T) + 2A(-T) = 4\pi r^2 + 4A(T) , $$
and this is @eq:lgb-girard. The two proofs agree, as they must: for the sphere, the local Gauss-Bonnet theorem and the cutting into lunes measure the same thing.

::: figure fig:lgb-girard {fig=g3-lgb-girard width=1.0}
The proof of Girard's theorem by lunes. (a) A geodesic triangle $T$ and the three great circles of its sides. (b) The two lunes with the angle $\alpha$: the lune that contains $T$ and the opposite one, which contains $-T$. (c) All six lunes together: they cover $T$ and $-T$ three times each, and the rest of the sphere once.
:::

::: example ex:lgb-icosahedron (The spherical icosahedron)
Project the twenty faces of a regular icosahedron from its centre onto the circumscribed sphere of radius $r$. This gives twenty congruent geodesic triangles that cover the sphere, five at each of the twelve vertices. So each angle is $2\pi/5$, and by @eq:lgb-girard each triangle has the area $r^2(6\pi/5 - \pi) = \pi r^2/5$. The twenty triangles have the area $4\pi r^2$, the area of the sphere, as they must.
:::

## Triangles of negative curvature

Chapter 12 shows that the pseudosphere has $K = -1$, and that the region $v > 1$ of the upper half-plane with the metric $(du^2 + dv^2)/v^2$ maps onto it by a local isometry (@ex:ccs-pseudosphere-map). In this chart the geodesics are the vertical lines and the half-circles with their centres on the $u$-axis (@thm:ccs-hyperbolic-geodesics). The angles are the angles of the plane, since the metric is a multiple of the dot product.

::: example ex:lgb-pseudosphere-triangle (A triangle on the pseudosphere)
Take the points $A = (0, 1.5)$, $B = (0, 4)$ and $C = (1.5, 2.5)$ in the half-plane. The side $AB$ lies on the line $u = 0$. The side $AC$ lies on the half-circle through $A$ and $C$ with its centre on the $u$-axis, which is the point $(25/12, 0)$, and the side $BC$ on the half-circle with the centre $(-5/2, 0)$. The three arcs stay in $v > 1$, so their images bound a geodesic triangle on the pseudosphere. The angles between the tangents of the arcs at the vertices are about $35.75^\circ$, $57.99^\circ$ and $71.13^\circ$, with the sum $164.88^\circ$. The area of the triangle is
$$ \int_0^{1.5} \int_{v_1(u)}^{v_2(u)} \frac{dv\,du}{v^2} \approx 0.26394 , $$
where $v_1$ and $v_2$ describe the two half-circles. Since $K = -1$, @thm:lgb-angle-sum says that the sum of the angles is $\pi - 0.26394$, which is $164.88^\circ$. @exr:lgb-pseudosphere-triangle asks for the details.
:::

On the pseudosphere every geodesic triangle has an angle sum less than $\pi$, and its area is $\pi$ minus the sum, so it is less than $\pi$ however long its sides are (@prop:ccs-hyperbolic-area).

## Small triangles

The angle sum also tells how far a small geodesic triangle is from a triangle of the plane. On a sphere the answer is a classical rule of the surveyors.

::: theorem thm:lgb-legendre (Legendre's theorem)
Let $T$ be a geodesic triangle on a sphere of radius $r$, with the sides $a$, $b$, $c$, the angles $\alpha$, $\beta$, $\gamma$ and the spherical excess $\varepsilon = \alpha + \beta + \gamma - \pi$. Let $\alpha'$, $\beta'$, $\gamma'$ be the angles of the triangle of the plane with the same sides $a$, $b$, $c$. If all three sides are at most $\ell$, then
$$ \alpha' = \alpha - \frac{\varepsilon}{3} + O\Big( \frac{\ell^4}{r^4} \Big) , $$
and the same holds for $\beta'$ and $\gamma'$.
:::

We do not prove the theorem here. Its message is that, to the order $\ell^2/r^2$, the sphere takes the excess $\varepsilon$ evenly from the three angles. By @eq:lgb-girard the excess is the area divided by $r^2$, and the area is close to the area of the plane triangle. So a surveyor can solve a spherical triangle as a plane triangle: subtract a third of the excess from each measured angle and use the plane formulas. A triangle on the Earth ($r \approx 6371$ km) with three sides of $50$ km has the area of about $1083$ km$^2$, and its excess is about $2.67 \times 10^{-5}$, or $5.5$ seconds of arc. This is small, but larger than the errors of good instruments of the eighteenth century.

::: check chk:lgb-triangles
1. A geodesic triangle on the unit sphere has the angles $\frac{\pi}{2}$, $\frac{\pi}{3}$ and $\frac{\pi}{3}$. Find its area.
2. Can a geodesic triangle on a surface with $K < 0$ have two right angles?
3. A geodesic quadrilateral on a surface has four right angles. What is its total curvature?
:::
