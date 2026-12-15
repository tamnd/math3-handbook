---
title: Cyclic quadrilaterals
---

By @prop:cir-three-points, the three vertices of each triangle lie on a circle. Four points need not: the circle through three of them can miss the fourth. A quadrilateral whose four vertices do lie on one circle has a special property.

::: definition def:cir-cyclic (Cyclic quadrilateral)
A **cyclic quadrilateral** is a convex quadrilateral whose four vertices lie on one circle.
:::

::: theorem thm:cir-cyclic (Opposite angles of a cyclic quadrilateral)
In a cyclic quadrilateral $ABCD$, the opposite angles add up to $180^\circ$:
$$\angle A + \angle C = 180^\circ \quad \text{and} \quad \angle B + \angle D = 180^\circ.$$
:::

@fig:cir-cyclic (a) shows a cyclic quadrilateral with its angles at $A$ and $C$.

::: figure fig:cir-cyclic {fig=s16-cir-cyclic width=0.85}
(a) A cyclic quadrilateral $ABCD$: $\angle A + \angle C = 180^\circ$. (b) The proof of the converse. The circle through $A$, $B$ and $D$ meets the line $AC$ again at $C'$, and $C$ is outside it. Then $\angle BC'D > \angle BCD$.
:::

::: proof
The quadrilateral is convex, so by @lem:pgm-diagonals the vertices $A$ and $C$ are on opposite sides of the line $BD$. If the centre $O$ is on the line $BD$, then $BD$ is a diameter, and $\angle A = \angle C = 90^\circ$ by @cor:cir-semicircle. Otherwise $O$ is on the side of one of the two vertices; name the vertices so that it is the side of $C$. By @thm:cir-inscribed, $\angle C = \angle BCD = \tfrac{1}{2}\angle BOD$ and $\angle A = \angle BAD = 180^\circ - \tfrac{1}{2}\angle BOD$. So $\angle A + \angle C = 180^\circ$. The four angles of a convex quadrilateral add up to $360^\circ$ (@thm:pll-polygon-sum), so $\angle B + \angle D = 180^\circ$ too.
:::

The proof used only one fact about $A$ and $C$: they are points of the circle on opposite sides of the line $BD$. So for any two such points, $\angle BAD + \angle BCD = 180^\circ$. Another form of the theorem: an exterior angle of a cyclic quadrilateral is equal to the interior angle at the opposite vertex. Indeed, the exterior angle at $A$ is $180^\circ - \angle A$, and this is $\angle C$.

The converse is a test for four points on a circle.

::: theorem thm:cir-cyclic-converse (A test for a cyclic quadrilateral)
If a convex quadrilateral $ABCD$ has $\angle A + \angle C = 180^\circ$, then it is cyclic.
:::

::: proof
Let the circle through $A$, $B$ and $D$ (@prop:cir-three-points) have centre $O$. We show that $C$ is on it. By @lem:pgm-diagonals, the diagonals meet at a point $M$ that is between $A$ and $C$ and between $B$ and $D$. By @lem:cir-inside, $M$ is inside the circle. So the line $AC$ is a secant (@prop:cir-line-distance), and it meets the circle at $A$ and at a second point $C'$, with $M$ between $A$ and $C'$. The points $C$ and $C'$ are both on the ray from $M$ opposite to $MA$, so by @lem:prf-ray-one-side they are on the side of the line $BD$ opposite to $A$.

The points $A$ and $C'$ are on the circle and on opposite sides of the line $BD$, so, as in the proof of @thm:cir-cyclic, $\angle BC'D = 180^\circ - \angle A = \angle BCD$.

Suppose that $C \ne C'$. Both points are on the same ray from $M$, so one of them is between $M$ and the other. Say $C'$ is between $M$ and $C$, as in @fig:cir-cyclic (b). The angle $\angle BC'M$ is an exterior angle of the triangle $BC'C$, so it is larger than the remote interior angle $\angle BCC'$, by @thm:pll-exterior-inequality. In the same way $\angle DC'M > \angle DCC'$. The point $M$ is between $B$ and $D$, so it is inside both angles $\angle BC'D$ and $\angle BCD$. Adding gives
$$\angle BC'D = \angle BC'M + \angle MC'D > \angle BCM + \angle MCD = \angle BCD.$$
This contradicts $\angle BC'D = \angle BCD$. If $C$ is between $M$ and $C'$, the same argument with $C$ and $C'$ exchanged gives $\angle BCD > \angle BC'D$, again a contradiction. So $C = C'$, and $C$ is on the circle.
:::

::: example ex:cir-rectangle-cyclic (Which quadrilaterals are cyclic)
A rectangle has $\angle A + \angle C = 90^\circ + 90^\circ = 180^\circ$, so it is cyclic by @thm:cir-cyclic-converse. Its circle has the crossing point of the diagonals as centre. A rhombus that is not a square has $\angle A = \angle C \ne 90^\circ$, so $\angle A + \angle C \ne 180^\circ$, and by @thm:cir-cyclic it is not cyclic. A parallelogram is cyclic only if it is a rectangle (@exr:cir-parallelogram).
:::

## The angle between a tangent and a chord

Let a point $B$ of the circle move towards a fixed point $A$. The line $AB$ turns, and it comes closer and closer to the tangent at $A$. So we may guess that the angle between the tangent at $A$ and a chord $AB$ behaves like an inscribed angle on $AB$. The guess is right.

::: theorem thm:cir-tangent-chord (The angle between a tangent and a chord)
Let $AB$ be a chord of a circle, let $T$ be a point of the tangent at $A$ other than $A$, and let $C$ be a point of the circle on the other side of the line $AB$ from $T$. Then $\angle TAB = \angle ACB$.
:::

@fig:cir-tangent-chord shows the two equal angles.

::: figure fig:cir-tangent-chord {fig=s16-cir-tangent-chord width=0.5}
The tangent at $A$ and the chord $AB$ make the angle $\angle TAB$. It is equal to the inscribed angle $\angle ACB$ on the other side of $AB$. Both are $90^\circ - z$, where $z$ is a base angle of the isosceles triangle $OAB$.
:::

::: proof
By @thm:cir-tangent-radius, $\angle TAO = 90^\circ$. By @rem:cir-one-side, $B$ and $O$ are on the same side of the tangent.

If $AB$ is a diameter, then $\angle TAB = 90^\circ$, and $\angle ACB = 90^\circ$ by @cor:cir-semicircle.

Otherwise the triangle $OAB$ is isosceles; let $z$ be its base angle, so $\angle OAB = z$ and $\angle AOB = 180^\circ - 2z$.

Suppose that $O$ is on the side of $AB$ where $C$ is, as in @fig:cir-tangent-chord. The rays $AB$ and $AO$ are on the same side of the tangent, so one of them is inside the angle that the other makes with $AT$. If the ray $AO$ were inside $\angle TAB$, then $O$ would be on the side of $AB$ where $T$ is. So the ray $AB$ is inside $\angle TAO$, and $\angle TAB = 90^\circ - z$. By @thm:cir-inscribed (a), $\angle ACB = \tfrac{1}{2}(180^\circ - 2z) = 90^\circ - z$.

Suppose that $O$ is on the side of $AB$ where $T$ is. Then $O$ is inside the angle $\angle TAB$: it is on the side of $AB$ where $T$ is, and on the side of the tangent where $B$ is. So $\angle TAB = 90^\circ + z$. By @thm:cir-inscribed (b), $\angle ACB = 180^\circ - \tfrac{1}{2}(180^\circ - 2z) = 90^\circ + z$.

In each case $\angle TAB = \angle ACB$.
:::

Euclid proves this theorem as Book III, Proposition 32. In the language of arcs: the angle between a tangent and a chord is half the arc that the angle cuts off.

::: check chk:cir-cyclic
1. In the cyclic quadrilateral $ABCD$, $\angle A = 75^\circ$ and $\angle B = 110^\circ$. Find $\angle C$ and $\angle D$.
2. A kite $ABCD$ has $AB = AD$, $CB = CD$, and right angles at $B$ and $D$. Is it cyclic?
3. The tangent at $A$ makes the angle $40^\circ$ with the chord $AB$. Find the inscribed angle on $AB$ on the other side of the chord from this angle, and the one on the same side.
:::
