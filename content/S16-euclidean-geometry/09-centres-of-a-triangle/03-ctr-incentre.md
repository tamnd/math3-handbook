---
title: The incentre
---

A farmer has a field in the shape of a triangle and wants to put the largest round pond in it. The centre of such a pond must be equally far from the three sides. By the angle bisector theorem of Chapter 4 (@thm:iso-angle-bisector), a point equally far from two sides lies on the bisector of the angle between them. So we ask whether the three angle bisectors of a triangle meet (@fig:ctr-incentre). Chapter 4 began this proof in @ex:iso-incentre-preview, and left one step open: the condition on the feet in part (b) of the theorem.

::: theorem thm:ctr-incentre (The angle bisectors are concurrent)
The bisectors of the three angles of a triangle $ABC$ meet at one point $I$ in the interior of the triangle. The feet $X$, $Y$, $Z$ of the perpendiculars from $I$ to the lines $BC$, $CA$, $AB$ lie on the sides $BC$, $CA$, $AB$, and $IX = IY = IZ$.
:::

::: figure fig:ctr-incentre {fig=s16-ctr-incentre width=0.57}
The bisectors of the angles, dashed, meet at $I$. The feet $X$, $Y$, $Z$ of the perpendiculars from $I$ lie on the sides, and the circle with the centre $I$ through them touches each side at one point.
:::

::: proof
A triangle has at most one angle that is not acute (@cor:pll-one-obtuse). We name the vertices so that $\angle A < 90^\circ$. This costs nothing, because the statement is the same for every naming.

The bisector of $\angle B$ is a ray in the interior of $\angle ABC$, so it meets the side $AC$ at a point $D$ between $A$ and $C$ (@lem:ctr-crossbar). In the same way, the bisector of $\angle C$ meets the side $AB$ at a point $E$ between $A$ and $B$. By @lem:ctr-cevians-cross, the segments $BD$ and $CE$ meet at a point $I$ in the interior of $\angle BAC$, between $B$ and $D$ and between $C$ and $E$.

The point $I$ is on the bisector of $\angle B$ and $I \ne B$. By @thm:iso-angle-bisector (a), the foot $Z$ lies on the ray $BA$, the foot $X$ lies on the ray $BC$, and $IZ = IX$. In the same way, at the vertex $C$, the foot $X$ lies on the ray $CB$, the foot $Y$ lies on the ray $CA$, and $IX = IY$. So $IY = IZ$.

Now look at the vertex $A$. The point $I$ is in the interior of $\angle BAC$, and $\angle BAC < 90^\circ$. By @exr:iso-feet-on-arms, the feet $Z$ and $Y$ lie on the rays $AB$ and $AC$ and differ from $A$. These are the conditions of @thm:iso-angle-bisector (b), and $IY = IZ$, so $I$ lies on the bisector of $\angle A$.

Finally, $X$ lies on the ray $BC$ and on the ray $CB$, so it lies on the segment $BC$. In the same way, $Y$ lies on the side $CA$ and $Z$ on the side $AB$. The point $I$ is between $B$ and $D$, so it is on the side of $BC$ that contains $A$ (@lem:prf-ray-one-side), and likewise for the other two sides: $I$ is in the interior of the triangle.
:::

The naming step in the proof is where we use the remark of Chapter 4 (@rem:iso-feet). For an obtuse angle the feet of a point in its interior can fall outside the arms. In a triangle, two of the three angles are acute, and the proof applies part (b) only at an acute angle.

::: definition def:ctr-incentre (Incentre and incircle)
The point $I$ of @thm:ctr-incentre is the **incentre** of the triangle $ABC$. The circle with the centre $I$ and the radius $r = IX$ is the **incircle** of the triangle, and $r$ is the inradius.
:::

The incircle touches each side at one point, and the rest of the side lies outside it. Take the side $BC$. Its point $X$ is on the circle. For every other point $P$ of the line $BC$ we have $IP > IX$ by @thm:iso-shortest, so $P$ is outside the circle. So the line $BC$ meets the incircle at exactly one point: it is a tangent to the circle (@def:cir-tangent). The incircle answers the question of the farmer: no larger circle fits into the triangle (@exr:ctr-largest-circle).

## The inradius and the area

The incentre cuts the triangle into three triangles $IBC$, $ICA$ and $IAB$. Each of them has the height $r$ on a side of $ABC$, because the feet $X$, $Y$, $Z$ lie on the sides. Write $a = BC$, $b = CA$ and $c = AB$. The area of $ABC$ is the sum of the three areas (S7; Chapter 10 proves this from the area axioms), so
$$ \operatorname{area}(ABC) = \tfrac{1}{2} a r + \tfrac{1}{2} b r + \tfrac{1}{2} c r = \tfrac{1}{2} (a + b + c)\, r . $$
With the half perimeter $s = \tfrac{1}{2}(a + b + c)$ this reads $\operatorname{area}(ABC) = r s$.

::: example ex:ctr-inradius (The inradius of a right triangle)
The triangle with the sides 3, 4 and 5 cm has a right angle between the sides 3 and 4, so its area is $\tfrac{1}{2} \cdot 3 \cdot 4 = 6\ \text{cm}^2$. Its half perimeter is $s = 6$ cm, so $r = 6 / 6 = 1$ cm. The incircle has the diameter 2 cm.
:::

::: example ex:ctr-angle-bic (The angle at the incentre)
In the triangle $ABC$, let $\angle A = 50^\circ$. In the triangle $IBC$, the angles at $B$ and $C$ are $\tfrac{1}{2} \angle B$ and $\tfrac{1}{2} \angle C$, so
$$ \angle BIC = 180^\circ - \tfrac{1}{2} (\angle B + \angle C) = 180^\circ - \tfrac{1}{2} (180^\circ - 50^\circ) = 115^\circ . $$
For every triangle the same steps give $\angle BIC = 90^\circ + \tfrac{1}{2} \angle A$.
:::

::: check chk:ctr-incentre
1. A triangle has the area $30\ \text{cm}^2$ and the perimeter 30 cm. Find its inradius.
2. In the proof of @thm:ctr-incentre, why do we choose the vertex $A$ so that $\angle A < 90^\circ$?
3. If $\angle A = 80^\circ$, find $\angle BIC$.
4. The incircle and the circumcircle of a triangle: which one passes through the vertices, and which one touches the sides?
:::
