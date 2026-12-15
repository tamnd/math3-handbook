---
title: The angles of a polygon
---

S12 found the angle sum of a polygon by cutting it into triangles. The cut is easy to draw, but a proof must say why the triangles fill the polygon and why their angles fill its angles. We do this for the polygons that have no dents.

::: definition def:pll-convex (Convex polygon)
A polygon is a **convex polygon** when, for each of its sides, all its other vertices lie on the same side of the line through that side.
:::

A rectangle, a regular hexagon and every triangle are convex. An arrowhead with a dent is not: the line through one of the sides at the dent has vertices on both sides of it.

In a convex polygon $A_1 A_2 \dots A_n$, each vertex $A_k$ with $3 \le k \le n - 1$ lies inside the angle $\angle A_2 A_1 A_n$. Indeed, $A_k$ is on the side of the line $A_1 A_2$ where $A_n$ is, and on the side of the line $A_n A_1$ where $A_2$ is, by the definition. This is the fact that the proof needs.

::: theorem thm:pll-polygon-sum (The angle sum of a convex polygon)
The interior angles of a convex polygon with $n$ sides add up to $(n - 2) \cdot 180^\circ$.
:::

::: proof
Let the polygon be $A_1 A_2 \dots A_n$. Draw the diagonals $A_1 A_3, A_1 A_4, \dots, A_1 A_{n-1}$ from the vertex $A_1$ (@fig:pll-polygon (a)). They cut the polygon into the $n - 2$ triangles
$$ A_1 A_2 A_3, \quad A_1 A_3 A_4, \quad \dots, \quad A_1 A_{n-1} A_n. $$
Each triangle has the angle sum $180^\circ$ by @thm:pll-angle-sum, so all their angles add up to $(n - 2) \cdot 180^\circ$. We show that these angles fill the angles of the polygon exactly.

At $A_1$: the rays $A_1 A_3, \dots, A_1 A_{n-1}$ lie inside the angle $\angle A_2 A_1 A_n$, by the fact above, in this order. By angle addition, @def:prf-axiom-protractor, the angles of the triangles at $A_1$ add up to $\angle A_2 A_1 A_n$. At a vertex $A_k$ with $3 \le k \le n - 1$: two triangles meet there, $A_1 A_{k-1} A_k$ and $A_1 A_k A_{k+1}$, and the diagonal $A_k A_1$ lies inside the angle $\angle A_{k-1} A_k A_{k+1}$ by the same argument at the vertex $A_k$. So their two angles add up to the angle of the polygon at $A_k$. At $A_2$ and $A_n$ only one triangle has a vertex, and its angle is the angle of the polygon. So the angles of the triangles add up to the angles of the polygon.
:::

::: figure fig:pll-polygon {fig=s16-pll-polygon width=0.87}
(a) The diagonals from one vertex cut a convex hexagon into $6 - 2 = 4$ triangles. (b) A convex pentagon with one exterior angle at each vertex. The exterior angles are the turns that you make as you walk round the pentagon.
:::

At each vertex of a convex polygon, extend one side beyond the vertex, all in the same direction round the polygon, as in @fig:pll-polygon (b). The angle between the extension and the next side is an exterior angle of the polygon. It forms a linear pair with the interior angle.

::: corollary cor:pll-exterior-sum (The exterior angles add up to $360^\circ$)
The exterior angles of a convex polygon, one at each vertex, add up to $360^\circ$.
:::

::: proof
At each vertex the interior angle and the exterior angle add up to $180^\circ$, so all of them together add up to $n \cdot 180^\circ$. The interior angles add up to $(n - 2) \cdot 180^\circ$ by @thm:pll-polygon-sum. So the exterior angles add up to $n \cdot 180^\circ - (n - 2) \cdot 180^\circ = 360^\circ$.
:::

The result does not depend on $n$. If you walk round the polygon, you turn by the exterior angle at each vertex, and at the end you face the way you started: one full turn.

::: corollary cor:pll-regular (The angles of a regular polygon)
In a regular polygon with $n$ sides, each interior angle is $\dfrac{(n - 2) \cdot 180^\circ}{n}$ and each exterior angle is $\dfrac{360^\circ}{n}$.
:::

Here a regular polygon is a convex polygon with all its sides equal and all its angles equal, as are the regular polygons of S7. The formula follows from @thm:pll-polygon-sum and @cor:pll-exterior-sum, since the $n$ angles are equal.

::: example ex:pll-how-many-sides
Each interior angle of a regular polygon is $150^\circ$. How many sides does it have? Each exterior angle is $180^\circ - 150^\circ = 30^\circ$, and by @cor:pll-regular, $\frac{360^\circ}{n} = 30^\circ$. So $n = 12$. With the interior angles: $(n - 2) \cdot 180 = 150n$ gives $30n = 360$, the same answer.
:::

::: example ex:pll-pentagon-ratio
The angles of a convex pentagon are in the ratio $2 : 3 : 3 : 4 : 6$. The sum is $3 \cdot 180^\circ = 540^\circ$, and $2 + 3 + 3 + 4 + 6 = 18$ parts, so one part is $30^\circ$. The angles are $60^\circ$, $90^\circ$, $90^\circ$, $120^\circ$ and $180^\circ$. But an angle of $180^\circ$ is not an angle of a polygon: the two sides there would lie on one line. So no convex pentagon has angles in this ratio. A computation can give an answer that the figure does not allow, and the last step of a solution is to check the answer.
:::

::: remark rem:pll-non-convex (Polygons with dents)
@thm:pll-polygon-sum is true for every polygon, convex or not, if an angle at a dent is measured as a reflex angle, more than $180^\circ$. The proof is harder, because a diagonal from a vertex can leave the polygon. It needs the fact that every polygon has a diagonal that lies inside it. @exr:pll-dart does the case of a quadrilateral.
:::

::: check chk:pll-polygons
1. Find the angle sum of a convex octagon, and each angle of a regular octagon.
2. Can a regular polygon have an exterior angle of $25^\circ$? Of $24^\circ$?
3. In the proof of @thm:pll-polygon-sum, where do we use that the polygon is convex?
:::
