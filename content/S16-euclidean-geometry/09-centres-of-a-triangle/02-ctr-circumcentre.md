---
title: The circumcentre
---

Three villages want to dig one well that is equally far from all three. Where should they dig? A point equally far from two villages $A$ and $B$ lies on the perpendicular bisector of $AB$, by @thm:iso-perp-bisector. So the well must lie on the perpendicular bisectors of all three sides of the triangle $ABC$. Chapter 8 found the point where two of them meet, as the centre of the circle through $A$, $B$ and $C$ (@prop:cir-three-points). The theorem adds the third line: the three perpendicular bisectors always have a common point.

::: theorem thm:ctr-circumcentre (The perpendicular bisectors are concurrent)
The perpendicular bisectors of the three sides of a triangle $ABC$ meet at one point $O$, and $OA = OB = OC$. It is the only point that is equally far from $A$, $B$ and $C$.
:::

::: proof
Let $m$ be the perpendicular bisector of $AB$, and let $n$ be the perpendicular bisector of $BC$. The points $A$, $B$, $C$ are not collinear, so by @prop:cir-three-points the lines $m$ and $n$ meet at a point $O$.

Since $O$ is on $m$, we have $OA = OB$, and since $O$ is on $n$, we have $OB = OC$ (@thm:iso-perp-bisector). So $OA = OC$, and by the same theorem $O$ lies on the perpendicular bisector of $CA$. So the three perpendicular bisectors meet at $O$.

If a point $P$ has $PA = PB = PC$, then $P$ lies on $m$ and on $n$. Two different lines meet at most once (@thm:prf-lines-meet-once), so $P = O$.
:::

The circle with the centre $O$ and the radius $OA$ passes through $A$, $B$ and $C$.

::: definition def:ctr-circumcentre (Circumcentre and circumcircle)
The point $O$ of @thm:ctr-circumcentre is the **circumcentre** of the triangle $ABC$. The circle with the centre $O$ through the three vertices is the **circumcircle** of the triangle, and its radius $R = OA$ is the circumradius.
:::

The word comes from the Latin *circum*, around: the circumcircle goes around the triangle. By @prop:cir-three-points, it is the only circle through the three vertices.

Three collinear points lie on no circle at all, because a line meets a circle at most twice (@cor:cir-line-twice; @exr:ctr-collinear gives a second proof). A drawing of a circle through three points that are almost on a line has a huge radius.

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
The circle with the diameter $AB$ has the centre $M$, and by @cor:cir-semicircle (b) it passes through $C$. So $MA = MB = MC$.

Here is a second proof, with the midpoint theorem. Let $N$ be the midpoint of $BC$. By the midpoint theorem (@thm:pgm-midpoint) in the triangle $BAC$, the line $MN$ is parallel to $AC$. The line $BC$ is perpendicular to $AC$, so it is perpendicular to $MN$ too (@cor:pll-perp-to-parallel). So $MN$ is the line through the midpoint $N$ of $BC$ perpendicular to $BC$, the perpendicular bisector of $BC$, and $MB = MC$ (@thm:iso-perp-bisector). Also $MA = MB$, because $M$ is the midpoint of $AB$.
:::

So in a right triangle the median to the hypotenuse is half the hypotenuse. The converse is also true. If the circumcentre of a triangle lies on the side $AB$, then $AB$ is a diameter of the circumcircle, and the angle at $C$ is a right angle by @cor:cir-semicircle (a). @exr:ctr-right-converse proves it again without circles. With the inscribed angle theorem (@thm:cir-inscribed) one can also prove the cases (a) and (c) of @fig:ctr-circumcentre (@exr:ctr-circumcentre-position).

::: check chk:ctr-circumcentre
1. A right triangle has the legs 5 cm and 12 cm. Find its circumradius.
2. Which result of Chapter 8 does the proof of @thm:ctr-circumcentre use, and for which step?
3. Why do we not need to show that the third perpendicular bisector meets $m$ and $n$?
4. The points $A$, $B$, $C$ lie on a circle with the centre $P$. Explain why $P$ lies on the perpendicular bisector of $AC$.
:::
