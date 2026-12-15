---
title: The circumcentre
---

Three villages want to dig one well that is equally far from all three. Where should they dig? A point equally far from two villages $A$ and $B$ lies on the perpendicular bisector of $AB$, by @thm:iso-perp-bisector. So the well must lie on the perpendicular bisectors of all three sides of the triangle $ABC$. The theorem says that these three lines always have a common point.

::: theorem thm:ctr-circumcentre (The perpendicular bisectors are concurrent)
The perpendicular bisectors of the three sides of a triangle $ABC$ meet at one point $O$, and $OA = OB = OC$. It is the only point that is equally far from $A$, $B$ and $C$.
:::

::: proof
Let $m$ be the perpendicular bisector of $AB$, and let $n$ be the perpendicular bisector of $BC$. First we show that $m$ and $n$ meet. Suppose that they are parallel. The line $AB$ is perpendicular to $m$, so it is also perpendicular to $n$ (@cor:pll-perp-to-parallel). The line $BC$ is perpendicular to $n$ as well. The point $B$ is not on $n$, because $BB = 0$ and $BC \ne 0$. By @thm:pll-perpendicular-exists there is only one line through $B$ perpendicular to $n$, so the lines $AB$ and $BC$ are the same line. This is false, because $A$, $B$ and $C$ are not collinear. So $m$ and $n$ meet at a point $O$.

Since $O$ is on $m$, we have $OA = OB$, and since $O$ is on $n$, we have $OB = OC$ (@thm:iso-perp-bisector). So $OA = OC$, and by the same theorem $O$ lies on the perpendicular bisector of $CA$. So the three perpendicular bisectors meet at $O$.

If a point $P$ has $PA = PB = PC$, then $P$ lies on $m$ and on $n$. Two different lines meet at most once (@thm:prf-lines-meet-once), so $P = O$.
:::

The circle with the centre $O$ and the radius $OA$ passes through $A$, $B$ and $C$.

::: definition def:ctr-circumcentre (Circumcentre and circumcircle)
The point $O$ of @thm:ctr-circumcentre is the **circumcentre** of the triangle $ABC$. The circle with the centre $O$ through the three vertices is the **circumcircle** of the triangle, and its radius $R = OA$ is the circumradius.
:::

The word comes from the Latin *circum*, around: the circumcircle goes around the triangle. A circle is the set of points at one distance from its centre, so the last sentence of the theorem has a second form.

::: corollary cor:ctr-one-circle (One circle through three points)
Through three points that are not collinear there is exactly one circle.
:::

::: proof
The circumcircle passes through the three points. The centre of any circle through them is equally far from all three, so it is the circumcentre $O$ by @thm:ctr-circumcentre, and the radius is $OA$.
:::

Three collinear points lie on no circle at all (@exr:ctr-collinear). A drawing of a circle through three points that are almost on a line has a huge radius.

::: example ex:ctr-well (Three villages)
Three villages $A$, $B$ and $C$ are at the corners of a triangle with $AB = 10$ km, $BC = 8$ km and $CA = 6$ km. Since $6^2 + 8^2 = 10^2$, the angle at $C$ is a right angle (the converse of the theorem of Pythagoras, from S12). The well that is equally far from the three villages is the circumcentre. By @prop:ctr-right-triangle below, it is the midpoint of $AB$, and each village is 5 km from the well.
:::

## Where is the circumcentre?

@fig:ctr-circumcentre shows the circumcentre of three triangles. For an acute triangle it lies inside, for a right triangle it lies on the longest side, and for an obtuse triangle it lies outside.

::: figure fig:ctr-circumcentre {fig=s16-ctr-circumcentre width=0.98}
The perpendicular bisectors of the sides, dashed, meet at the circumcentre $O$. (a) An acute triangle: $O$ is inside. (b) A right triangle with the right angle at $C$: $O$ is the midpoint of $AB$. (c) An obtuse triangle with the obtuse angle at $C$: $O$ is outside, on the other side of $AB$ from $C$.
:::

We prove the case of the right triangle with the midpoint theorem.

::: proposition prop:ctr-right-triangle (The circumcentre of a right triangle)
Let $ABC$ be a triangle with a right angle at $C$, and let $M$ be the midpoint of the hypotenuse $AB$. Then $M$ is the circumcentre: $MA = MB = MC$.
:::

::: proof
Let $N$ be the midpoint of $BC$. By the midpoint theorem (@thm:pgm-midpoint) in the triangle $BAC$, the line $MN$ is parallel to $AC$. The line $BC$ is perpendicular to $AC$, so it is perpendicular to $MN$ too (@cor:pll-perp-to-parallel). So $MN$ is the line through the midpoint $N$ of $BC$ perpendicular to $BC$, the perpendicular bisector of $BC$, and $MB = MC$ (@thm:iso-perp-bisector). Also $MA = MB$, because $M$ is the midpoint of $AB$.
:::

So in a right triangle the median to the hypotenuse is half the hypotenuse. The converse is also true: if the circumcentre of a triangle lies on the side $AB$, then the angle at $C$ is a right angle (@exr:ctr-right-converse). Chapter 8 proves the converse again in the language of circles: an angle in a semicircle is a right angle. With the inscribed angle theorem of that chapter one can also prove the cases (a) and (c) of @fig:ctr-circumcentre.

::: example ex:ctr-find-centre (The centre of a broken plate)
A piece of a round plate shows part of its edge. To find the centre, mark three points $A$, $B$ and $C$ on the edge. The centre is equally far from them, so it is the circumcentre of $ABC$. Draw the perpendicular bisectors of $AB$ and $BC$ with a ruler and compasses, as in S12. They meet at the centre, and the radius is the distance to $A$. The third bisector is a free check of the drawing.
:::

::: check chk:ctr-circumcentre
1. A right triangle has the legs 5 cm and 12 cm. Find its circumradius.
2. In the proof of @thm:ctr-circumcentre, which step uses Axiom 6, the parallel axiom?
3. Why do we not need to show that the third perpendicular bisector meets $m$ and $n$?
4. The points $A$, $B$, $C$ lie on a circle with the centre $P$. Explain why $P$ lies on the perpendicular bisector of $AC$.
:::
