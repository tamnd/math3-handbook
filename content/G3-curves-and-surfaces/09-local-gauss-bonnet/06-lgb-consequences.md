---
title: Consequences
---

On a surface with $K \le 0$ the integral of $K$ in the local Gauss-Bonnet theorem cannot help the boundary to close up. This section turns that remark into two facts about geodesics, and then reads the holonomy theorem backwards to find $K$ at a point from the turn of small loops.

## Geodesics that meet twice

On the unit sphere two meridians leave the north pole and meet again at the south pole. Together they bound a lune with two vertices, and @thm:lgb-angle-sum with $n = 2$ gives its area: the two angles are equal, say $\alpha$, and $2\alpha = 0 + \iint K\,dA$, so the area is $2\alpha$, as in @sec:lgb-triangles. Where $K \le 0$ this cannot happen.

::: proposition prop:lgb-no-digon (No geodesic digons where $K \le 0$)
Let $S$ be an oriented surface with $K \le 0$ at each point. Then there is no geodesic polygon on $S$ with two vertices. So two arcs of geodesics from a point $\mathbf{p}$ to a point $\mathbf{q} \ne \mathbf{p}$ never bound a simple region together.
:::

::: proof
Let $P$ be a geodesic polygon with two vertices and the exterior angles $\theta_1$ and $\theta_2$, both in $(-\pi, \pi)$. By @thm:lgb-gauss-bonnet with $\kappa_g = 0$ on the sides,
$$ \iint_P K\,dA = 2\pi - \theta_1 - \theta_2 > 0 , $$
but $K \le 0$ on $P$, so the integral is at most $0$.
:::

::: lean prop:lgb-no-digon
:::

@fig:lgb-digon shows the contrast. The proposition does not say that two geodesics from a point never meet again where $K \le 0$. On a cylinder the vertical line and a helix through a point meet again after the helix has gone once around (@exr:lgb-cylinder-geodesics). But the two arcs do not bound a simple region: the curve they form goes around the cylinder.

::: figure fig:lgb-digon {fig=g3-lgb-digon width=1.0}
(a) On the sphere, two geodesics from the north pole meet again at the south pole and bound a lune; here $K > 0$. (b) On the saddle $z = \frac12(x^2 - y^2)$, where $K < 0$, the geodesics from a point spread apart and no two of them meet again near it.
:::

The same argument works for a closed geodesic, with no vertex or with one.

::: corollary cor:lgb-no-closed-geodesic (Closed geodesics where $K \le 0$)
Let $S$ be an oriented surface with $K \le 0$ at each point. Then the boundary of a simple region of $S$ is neither a closed geodesic nor a geodesic with one vertex.
:::

::: proof
With no vertex, @thm:lgb-gauss-bonnet gives $\iint_R K\,dA = 2\pi$. With one vertex and the exterior angle $\theta \in (-\pi, \pi)$, it gives $\iint_R K\,dA = 2\pi - \theta > \pi$. Both are positive.
:::

Closed geodesics do occur where $K < 0$. The neck of the catenoid and the waist circle of the hyperboloid $x^2 + y^2 - z^2 = 1$ are closed geodesics, and both surfaces have $K < 0$. The corollary says that such a curve does not bound a simple region: it goes around the neck, and the surface has no disc inside it. Chapter 10 turns this into a statement about the shape of the whole surface.

On a surface with $K \le 0$, @thm:lgb-angle-sum also says that the angles of a geodesic triangle add up to at most $\pi$. So the geometry inside a simple region of such a surface is at most as round as the plane: triangles are thin, and geodesics from a point do not come together again.

## Curvature from small loops

The holonomy theorem measures the total curvature of a region by the turn of a vector around its boundary. For small regions this gives the curvature at a point.

::: proposition prop:lgb-small-loop (Curvature as holonomy per area)
Let $\mathbf{p}$ be a point of an oriented surface, and let $R_1, R_2, \dots$ be simple regions that contain $\mathbf{p}$, such that the largest distance in space from $\mathbf{p}$ to a point of $R_n$ tends to $0$. Let $\Delta_n \in (-\pi, \pi]$ be the holonomy angle of the positively oriented boundary of $R_n$. Then
$$ K(\mathbf{p}) = \lim_{n \to \infty} \frac{\Delta_n}{A(R_n)} . $$ {#eq:lgb-small-loop}
:::

::: proof
Let $m_n$ and $M_n$ be the smallest and the largest value of $K$ on $R_n$, which is compact. Then $m_n A(R_n) \le \iint_{R_n} K\,dA \le M_n A(R_n)$, and $m_n$ and $M_n$ tend to $K(\mathbf{p})$, since $K$ is continuous. The areas tend to $0$, since the regions lie in smaller and smaller pieces of a chart around $\mathbf{p}$. So for large $n$ the integral lies in $(-\pi, \pi)$. By @thm:lgb-holonomy it differs from $\Delta_n$ by a multiple of $2\pi$, and both lie in $(-\pi, \pi]$, so they are equal. Then $m_n \le \Delta_n/A(R_n) \le M_n$, and the limit follows.
:::

Parallel transport depends only on the first fundamental form, so this is one more proof that $K$ is intrinsic. It is also the way curvature is defined in higher dimensions: in Riemannian geometry (G8) the curvature at a point is the turn of parallel transport around small loops, per unit of area, for each plane of directions.

@fig:lgb-small-loop shows the limit on the torus of @sec:lgb-holonomy. For circles of radius $\rho$ about three points in the $(u, v)$ plane, the program finds the turn of a parallel field around the image of the circle and divides it by the area. Here $E = (2 + \cos v)^2$, $F = 0$ and $G = 1$, so @eq:lgb-ab gives $a = \sin v$ and $b = 0$. By @eq:lgb-frame-derivative a parallel field has $\psi' = -u'\sin v$, and the program solves this equation around the circle. The values agree with those of @alg:lgb-holonomy. As $\rho \to 0$ the quotients go to the values $K = \cos v/(2 + \cos v)$ at the three centres. On the unit sphere the quotient is $1$ for each cap, at once, since there $\iint K\,dA$ is the area.

::: figure fig:lgb-small-loop {fig=g3-lgb-small-loop width=0.8}
The holonomy angle divided by the area, for circles of radius $\rho$ in the $(u, v)$ plane of the torus $((2 + \cos v)\cos u, (2 + \cos v)\sin u, \sin v)$, about the points with $v = 0.6$, $v = 1.8$ and $v = \pi$. The dashed lines are the values of $K$ at the centres. The quotients reach them as $\rho \to 0$, with an error of the order of $\rho^2$.
:::

::: check chk:lgb-consequences
1. Can a geodesic triangle on a surface with $K < 0$ have the angle sum $\pi$?
2. The waist circle of the hyperboloid $x^2 + y^2 - z^2 = 1$ is a closed geodesic, and the hyperboloid has $K < 0$. Why does this not contradict @cor:lgb-no-closed-geodesic?
3. A small loop around a point $\mathbf{p}$ encloses the area $0.01$, and a vector carried around it turns by $-0.003$. Estimate $K(\mathbf{p})$.
:::
