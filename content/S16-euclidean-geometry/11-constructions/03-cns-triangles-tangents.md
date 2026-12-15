---
title: Triangles and tangents
---

## A triangle from its data

@prop:cns-sss-exists constructs a triangle from three sides. Two other sets of data also fix a triangle, and the congruence tests of Chapters 2 and 3 say that the constructed triangle is the only one, up to congruence.

::: proposition prop:cns-sas-asa (A triangle from SAS and from ASA)
(a) Let $b, c > 0$ and let $0^\circ < \alpha < 180^\circ$. There is a triangle $ABC$ with $AC = b$, $AB = c$ and $\angle A = \alpha$, and each two such triangles are congruent.

(b) Let $a > 0$, and let $\beta, \gamma > 0$ with $\beta + \gamma < 180^\circ$. There is a triangle $ABC$ with $BC = a$, $\angle B = \beta$ and $\angle C = \gamma$, and each two such triangles are congruent.
:::

::: proof
(a) Draw a ray $AX$ and construct an angle $\angle XAY = \alpha$, by @prop:cns-copy-angle applied to a given angle of size $\alpha$. Mark $B$ on the ray $AX$ with $AB = c$ and $C$ on the ray $AY$ with $AC = b$. Then $ABC$ has the required parts. Two such triangles are congruent by SAS (@def:cgr-axiom-sas).

(b) Draw a segment $BC$ of length $a$, and on one side of the line $BC$ construct the rays $BX$ and $CY$ with $\angle CBX = \beta$ and $\angle BCY = \gamma$. The line $BC$ is a transversal of the lines $BX$ and $CY$, and the co-interior angles on this side have the sum $\beta + \gamma < 180^\circ$. By Euclid's fifth postulate (@thm:pll-euclid-fifth) the two lines meet at a point $A$ on this side. Then $ABC$ has the required parts. Two such triangles are congruent by ASA (@thm:cgr-asa).
:::

If $\beta + \gamma \ge 180^\circ$, there is no triangle, by the angle sum. Now let the data be two sides and an angle that is not between them. Then the circle of the third side may meet a line at two points, at one or at none, and the number of triangles changes in the same way.

::: example ex:cns-ssa (Two sides and another angle)
Construct a triangle $ABC$ with $\angle A = 30^\circ$, $AB = 10$ and $BC = 7$. Draw the angle of $30^\circ$ at $A$, and mark $B$ on one arm with $AB = 10$. The point $C$ must lie on the other arm, at distance 7 from $B$. So draw the circle with centre $B$ and radius 7 (@fig:cns-ssa).

Let $F$ be the foot of the perpendicular from $B$ to the other arm. The triangle $ABF$ has the angles $30^\circ$, $60^\circ$ and $90^\circ$ and the hypotenuse 10, so $BF = 5$ by @prop:pyt-special. As $5 < 7$, the circle meets the line $AF$ at two points $C_1$ and $C_2$ (@prop:cir-line-distance), with $FC_1 = FC_2 = \sqrt{49 - 25} = \sqrt{24} \approx 4.9$. Also $AF = 5\sqrt3 \approx 8.7$, so both points are on the arm, at the distances $AC_1 \approx 3.8$ and $AC_2 \approx 13.6$ from $A$. There are two triangles, $ABC_1$ and $ABC_2$, and they are not congruent.

With $BC = 4$ there is no triangle, because $4 < 5$. With $BC = 5$ there is one, with a right angle at $C$. With $BC = 12$ there is again only one: the second point of the circle is on the ray opposite to the arm.
:::

::: figure fig:cns-ssa {fig=s16-cns-ssa width=0.65}
The angle of $30^\circ$ at $A$, with $AB = 10$. The circle with centre $B$ and radius 7 cuts the other arm at $C_1$ and $C_2$, because the distance $BF = 5$ is less than 7.
:::

This is the construction behind @pit:cgr-ssa of Chapter 2: two sides and an angle that is not between them do not always fix a triangle.

## The circle through three points

Let $A$, $B$ and $C$ be three points that are not collinear. By @prop:cir-three-points the perpendicular bisectors of $AB$ and $BC$ meet at the centre $O$ of the only circle through the three points. So the circle is constructed in three steps: two perpendicular bisectors by @prop:cns-perp-bisector, then the circle with centre $O$ through $A$. Chapter 9 uses this circle for every triangle.

## Tangents

At a point $T$ of a circle with centre $O$, the tangent is the line through $T$ perpendicular to $OT$ (@thm:cir-tangent-radius). We construct it with @prop:cns-perpendiculars (a). From a point outside the circle there are two tangents. Chapter 8 proved that they are equal, and left their existence to this chapter.

::: theorem thm:cns-tangents (The tangents from an outside point)
Let $P$ be a point outside a circle with centre $O$ and radius $r$, and let $M$ be the midpoint of $OP$. The circle with diameter $OP$ meets the given circle at exactly two points $T_1$ and $T_2$. The lines $PT_1$ and $PT_2$ are tangents to the circle, and they are the only tangents through $P$ (@fig:cns-tangents).
:::

::: figure fig:cns-tangents {fig=s16-cns-tangents width=0.6}
The circle with diameter $OP$ (dashed) meets the given circle at $T_1$ and $T_2$. The angles at $T_1$ and $T_2$ are right angles, so $PT_1$ and $PT_2$ are the tangents from $P$.
:::

::: proof
The circle with diameter $OP$ has the centre $M$ and the radius $\frac12 OP$, and the distance of the centres is $OM = \frac12 OP$. Let $p = OP$, so $p > r$. We check the condition of Axiom 8 for the radii $r$ and $\frac12 p$ and the distance $\frac12 p$: $\frac12 p < r + \frac12 p$ holds, $\frac12 p - r < \frac12 p$ holds, and $r - \frac12 p < \frac12 p$ holds because $r < p$. By @prop:cns-two-circles the circles have exactly two common points $T_1$ and $T_2$.

The point $T_1$ is on the circle with diameter $OP$ and is not $O$ or $P$, so $\angle O T_1 P = 90^\circ$ by @cor:cir-semicircle (a). So the line $P T_1$ is perpendicular to the radius $O T_1$ at its end, and by @thm:cir-tangent-radius (a) it is a tangent. The same holds for $T_2$.

Conversely, let a tangent through $P$ touch the circle at $T$. By @thm:cir-tangent-radius (b), $\angle OTP = 90^\circ$, and by @cor:cir-semicircle (b), $T$ is on the circle with diameter $OP$. So $T$ is a common point of the two circles, and $T = T_1$ or $T = T_2$.
:::

So the two tangents of @thm:cir-equal-tangents always exist, and there are no others. By that theorem, $PT_1 = PT_2$, and by the theorem of Pythagoras in the triangle $O T_1 P$, each tangent segment has the length $\sqrt{OP^2 - r^2}$.

::: check chk:cns-triangles-tangents
1. Construct a triangle with $BC = 6$, $\angle B = 100^\circ$ and $\angle C = 85^\circ$. What goes wrong?
2. In @ex:cns-ssa, how many triangles are there with $BC = 10$?
3. A point $P$ is 13 cm from the centre of a circle of radius 5 cm. How long are the tangent segments from $P$?
:::
