---
title: Gluing polygons and polyhedra
---

## The gluing theorem

A **convex polygon** in $M_k^2$ is an intersection of finitely many half planes that is compact and has inner points. For $k > 0$ it must also lie in an open hemisphere. A convex polyhedron in $M_k^3$ is defined in the same way.

::: theorem thm:scc-gluing (Gluing)
1. Take finitely many convex polygons in $M_k^2$. Group their sides into pairs of different sides, which may belong to the same polygon, and glue the two sides of each pair by an isometry. If the angles in each class of glued vertices have the sum $2\pi$, then the result $X$ is a closed surface with a metric of constant curvature $k$, which is the given metric on each polygon. It may have several components.
2. Take finitely many convex polyhedra in $M_k^3$. Group their faces into pairs of different faces. For each pair let an isometry of $M_k^3$ that keeps the orientation take one face $F$ of $P$ to the other face $F'$ of $P'$, and $P$ to the side of $F'$ where $P'$ is not. If the dihedral angles in each class of glued edges have the sum $2\pi$, then $X$ is a closed oriented manifold of dimension $3$ with a metric of constant curvature $k$, which is the given metric on each polyhedron.

Each component of $X$ is complete, so it is a quotient of $M_k^2$ or $M_k^3$.
:::

::: proof
*Dimension 2.* A point $x \in X$ is a finite class of points of the polygons. For small $r$ let $U_r(x)$ be the image of all points with a distance less than $r$ from a point of the class. We construct a chart $\varphi_x$ from $U_r(x)$ onto a disc of radius $r$ in $M_k^2$ that is an isometry on the piece in each polygon.

If $x$ is an inner point of a polygon, this is clear. If $x$ is inside a side, the pieces are two half discs. An isometry of $M_k^2$ extends the gluing map and puts the half discs on different sides of the line. If $x$ is a vertex class, the pieces are sectors. Begin with one sector, cross one of its sides to the next sector, leave this one by its other side, and so on. Each sector has two sides, and each side has one partner. So the path closes after it has met each sector of the class once. Put the sectors in this order around a point $o$ of $M_k^2$. The gluing maps keep the distance from the vertex, so sides fit. The sum of the angles is $2\pi$, so the last side falls on the first one, and these two fit too.

For $w \in U_r(x)$ and small $s$ the pieces of $U_s(w)$ lie in $\varphi_x$ as in $\varphi_w$, because the gluing maps are the same. So $\varphi_x$ is there $\varphi_w$ followed by an isometry of $M_k^2$. Hence changes of charts are locally isometries of $M_k^2$, and the metrics of the charts agree. Two different classes $x$, $y$ are finite sets without a common point, so $U_r(x)$ and $U_r(y)$ are disjoint for small $r$, and $X$ is a Hausdorff space. It is the image of a compact set, so it is compact, and by @thm:hori-hopf-rinow each component is complete. The last sentence is @thm:scc-killing-hopf.

*Dimension 3, faces and edges.* For points inside the polyhedra or inside faces the charts are as before. For a point inside an edge $e$ of $P$ we put the polyhedra of the class of $e$ around the edge, as we did with the sectors. The angles have the sum $2\pi$, so the last face falls on the plane of the first. The composition $h$ of the gluing maps is an isometry of $M_k^3$ that takes $e$ to itself, and the first face to itself, and keeps the side of this face on which $P$ lies. So $h$ is $1$, or it reflects in the plane that is orthogonal to $e$ in its midpoint. The second map changes the orientation. So $h = 1$, the gluing closes, and different points of $e$ are not glued.

*Vertices.* Let $x$ be a class of vertices. For a vertex $v$ of $P$ in the class, the unit vectors at $v$ that point into $P$ form a convex polygon in the unit sphere $S^2$ of the tangent space. Its sides belong to the faces at $v$. Its vertices belong to the edges, and its angles are the dihedral angles. The derivatives of the gluing maps glue the sides of these polygons in pairs. By the case of edges, the angles in each class have the sum $2\pi$. By part 1 the result $\Sigma$ is a closed surface with $K = 1$. It is oriented, because the gluing maps keep the orientation. It is connected, because the points of the class $x$ are joined by chains of gluing maps. By @thm:scc-killing-hopf and @thm:scc-even $\Sigma$ is $S^2$ or $\mathbb{R}P^2$. Since it is oriented, there is an isometry $I$ from $\Sigma$ onto the unit sphere of $T_oM_k^3$ for a point $o$. The chart takes the point at the distance $t < r$ from $v$ in the direction $\xi$ to the point at the distance $t$ from $o$ in the direction $I(\xi)$. On each piece $I$ is the restriction of a linear isometry, so the chart is an isometry there. The rest of the proof is the same as in dimension 2.
:::

The condition at the edges is enough: at the vertices nothing remains to be checked. But the orientation is needed for this.

::: corollary cor:scc-genus (All genera)
Each closed orientable surface of genus $g \ge 2$ has a metric with $K = -1$.
:::

::: proof
Take the regular polygon of $\mathbb{H}^2$ with $4g$ sides and the angle $\frac{\pi}{2g}$. It exists by @ex:scc-regular, since $\frac{\pi}{2g} < \pi - \frac{\pi}{2g}$, and $\cosh R = \cot^2\frac{\pi}{4g}$. Glue its sides by the word $a_1b_1a_1^{-1}b_1^{-1} \cdots a_gb_ga_g^{-1}b_g^{-1}$ of $M_g$. They have the same length. By @prop:svk-surfaces all vertices are in one class, and the sum of the angles is $4g \cdot \frac{\pi}{2g} = 2\pi$. Now use @thm:scc-gluing.
:::

::: figure fig:scc-octagon {fig=g8-scc-octagon width=1.0}
(a) The regular octagon with the angles $\frac{\pi}{4}$ in the disc model. The arrows show the pairs of opposite sides. All eight corners become one point. (b) The octagon $P$ and the eight images $a_kP$, which meet it along a side. The dashed line is the axis of $a_0$. Its part inside $P$ becomes a closed geodesic of the length $3.05714$.
:::

::: example ex:scc-octagon (Opposite sides of the octagon)
Let the octagon have the vertices $v_0, \dots, v_7$ and the sides $s_j = v_jv_{j+1}$, with indices modulo $8$. The translation that takes $s_{j+4}$ to $s_j$ takes $v_{j+4}$ to $v_{j+1}$. So $v_i$ is glued to $v_{i-3}$, and since $3$ is prime to $8$, all vertices are in one class. The angle $\frac{\pi}{4}$ gives the sum $2\pi$. Along the boundary the word is $ab^{-1}cd^{-1}a^{-1}bc^{-1}d$. It is orientable, with $\chi = 1 - 4 + 1 = -2$. So the surface has genus $2$ (@thm:cw-classification), and its area is $4\pi$ (@fig:scc-octagon).
:::

## The space of Seifert and Weber

Let $P$ be a regular dodecahedron in $M_k^3$ with the inradius $r$ and the dihedral angle $\delta$. The directions from the centre $o$ to two neighbouring faces have the angle $\omega$ with $\cos\omega = \frac{1}{\sqrt{5}}$. The plane through $o$ with these directions is orthogonal to the common edge. In it, $o$, the centre of a face and the point of the edge form a triangle with the angles $\frac{\omega}{2}$, $\frac{\pi}{2}$ and $\frac{\delta}{2}$. The side $r$ is opposite to $\frac{\delta}{2}$. So @eq:scc-angle-law gives
$$ \cos\frac{\delta}{2} = \sin\frac{\omega}{2}\ \mathrm{cs}_k(r) , \qquad \sin\frac{\omega}{2} = 0.525731 . $$ {#eq:scc-dihedral}

::: example ex:scc-seifert-weber (Three dodecahedra)
For $k = 0$ we get $\delta = 116.565°$ for each $r$. For $k = 1$ the angle grows with $r$, and $\delta = 120°$ gives $\cos r = 0.951057$, so $r = 18°$, as in @prop:scc-poincare. For $k = -1$ it shrinks, and $\delta = 72°$ gives $\cosh r = 1.53884$ and $r = 0.99638$. In the projection of $\mathbb{H}^3$ from $o$ in which hyperbolic lines are straight, a point at the distance $t$ from $o$ has the distance $\tanh t$ from the centre of the unit ball. There $P$ is a Euclidean dodecahedron with the inradius $\tanh r = 0.7600$ and the circumradius $0.7600/0.794654 = 0.956 < 1$. So its vertices are points of $\mathbb{H}^3$, and $P$ is compact.

Glue each face to the opposite one by the translation along the axis by $2r$ and a turn by $\frac{3}{10}$ of the full turn. The $30$ edges form six classes of five (@exr:scc-seifert-weber), and $5 \cdot 72° = 360°$. By @thm:scc-gluing the result is a closed oriented manifold with $K = -1$. It is the **Seifert-Weber space** [@weberseifert1933].
:::

::: check chk:scc-hyperbolic
1. Glue the opposite sides of a regular hexagon of $\mathbb{R}^2$ by translations. How many classes of vertices are there? Is the condition satisfied?
2. Glue the sides of a square of $\mathbb{R}^2$ by the word $aabb$. Is the condition satisfied, and which surface do you get? Which angle must a regular hexagon have for the word $aabbcc$?
3. Which genus do you get from a regular polygon with $12$ sides and one class of vertices, if the word is orientable? Find its angle.
:::
