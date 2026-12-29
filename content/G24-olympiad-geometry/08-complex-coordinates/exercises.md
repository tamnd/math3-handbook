---
title: Exercises
---

In each proof, give the choice of coordinates, say why each denominator is not 0, and look at the cases where points coincide.

::: exercise exr:cxg-translate {level=1}
Write each statement as an equation in complex numbers. (a) $M$ is the midpoint of $AB$. (b) $AB \perp CD$. (c) $A$, $B$, $C$ are collinear. (d) $ABCD$ is a parallelogram. (e) $C$ is the point $A$ turned about $B$ through $90^\circ$ counterclockwise.
:::

::: exercise exr:cxg-translate-more {level=1}
Now $A$, $B$, $C$, $D$ are different points of the unit circle. Write each statement as an equation. (f) $AB \parallel CD$. (g) The tangent at $A$ is parallel to $BC$. (h) $Z$ is on the line $AB$. (i) $AB$ is a diameter. (j) $F$ is the foot of the perpendicular from $C$ to $AB$.
:::

::: exercise exr:cxg-perpendicular-chords {level=1}
Let $A$, $B$, $C$, $D$ be points of the unit circle with $A \ne B$ and $C \ne D$. Prove that $AB \perp CD$ exactly when $ab + cd = 0$.
:::

::: exercise exr:cxg-euler-line {level=1}
Let $ABC$ be a triangle on the unit circle, with the centroid $G$ and the orthocentre $H$. Prove that $O$, $G$, $H$ are collinear and that $\lvert OH \rvert = 3\lvert OG \rvert$. When are the three points equal?
:::

::: exercise exr:cxg-nine-point {level=2}
Let $ABC$ be a triangle on the unit circle. Prove with complex numbers that the midpoints of the sides, the feet of the altitudes and the midpoints of $AH$, $BH$, $CH$ are at the distance $\tfrac12$ from $n = h/2$.
:::

::: exercise exr:cxg-reflect-orthocentre {level=2}
Let $ABC$ be a triangle on the unit circle. Prove that the reflection of $H$ in the line $BC$ is the point $-bc/a$, and that it is on the circle. This is @thm:cyq-reflect-orthocentre (a) again.
:::

::: exercise exr:cxg-polygon-product {level=2}
Let $\zeta = e^{i360^\circ/n}$ with $n \ge 3$. The points $1, \zeta, \dots, \zeta^{n-1}$ are the vertices of a regular polygon. Prove that for every $z$ the product of the distances from $z$ to the vertices is $\lvert z^n - 1 \rvert$. For $z$ on the unit circle, find the largest and the smallest value of the product, and the points where they occur.
:::

::: exercise exr:cxg-excentre {level=2}
Let $u$, $v$, $w$ be as in @lem:cxg-square-roots. Prove that the excentre $I_a$ opposite to $A$ is the point $uv + wu - vw$. What do you get when you change the sign of $v$, or of $w$?
:::

::: exercise exr:cxg-simson {level=3}
Let $ABC$ be a triangle on the unit circle, and let $P$ be a point of the circle. Prove with @prop:cxg-foot that the feet of the perpendiculars from $P$ to $BC$, $CA$, $AB$ are collinear. This is @thm:tcc-simson again.
:::

::: exercise exr:cxg-van-aubel {level=3}
Let $A$, $B$, $C$, $D$ be four points with $A \ne B$, $B \ne C$, $C \ne D$, $D \ne A$. On each arrow $A \to B$, $B \to C$, $C \to D$, $D \to A$, build a square on its right side, and let $P$, $Q$, $R$, $S$ be the centres. Prove that $\lvert PR \rvert = \lvert QS \rvert$, and that $PR \perp QS$ when $P \ne R$. The four points need not form a convex quadrilateral.
:::

::: exercise exr:cxg-ptolemy {level=3}
(a) Prove the identity $(a - b)(c - d) + (a - d)(b - c) = (a - c)(b - d)$. (b) Deduce Ptolemy's inequality $\lvert AB \rvert\,\lvert CD \rvert + \lvert AD \rvert\,\lvert BC \rvert \ge \lvert AC \rvert\,\lvert BD \rvert$ for four different points. (c) Prove that equality makes the four points concyclic or collinear. Compare with the proof of @thm:lgt-ptolemy.
:::

::: exercise exr:cxg-false-guess {level=3 compute=true}
Squares are built outside on the sides $BC$, $CA$, $AB$ of a triangle $ABC$, with the centres $P$, $Q$, $R$. A guess says that $PQR$ is equilateral. Test the guess with `Worst` of the package `cxgeo`. Then prove that $\lvert AP \rvert = \lvert QR \rvert$ and $AP \perp QR$.
:::

::: exercise exr:cxg-newton-incentre {level=4}
The quadrilateral $ABCD$ has an incircle with the centre $I$. Prove that $I$ is on the line through the midpoints of the diagonals $AC$ and $BD$, when these midpoints are different. When no two sides are parallel, this line is the Newton line of @thm:cev-newton-line. Take the incircle as the unit circle.
:::

::: exercise exr:cxg-touch-triangle {level=4}
The incircle of the triangle $ABC$ touches $BC$, $CA$, $AB$ at $X$, $Y$, $Z$. Prove that the incentre $I$, the circumcentre $O$ and the orthocentre of the triangle $XYZ$ are collinear.
:::

::: exercise exr:cxg-imo1975 {level=4 source=imo1975}
On the sides of a triangle $ABC$, the triangles $ABR$, $BCP$, $CAQ$ are built outside, with $\angle CBP = \angle CAQ = 45^\circ$, $\angle BCP = \angle ACQ = 30^\circ$ and $\angle ABR = \angle BAR = 15^\circ$. Prove that $\angle QRP = 90^\circ$ and $\lvert QR \rvert = \lvert RP \rvert$. (IMO 1975, Problem 3.)
:::

::: exercise exr:cxg-imo1986 {level=4 source=imo1986}
A triangle $A_1A_2A_3$ and a point $P_0$ are given, and $A_s = A_{s-3}$ for $s \ge 4$. The points $P_1, P_2, \dots$ are built so that $P_{k+1}$ is the image of $P_k$ under the rotation about $A_{k+1}$ through $120^\circ$ clockwise. Prove that if $P_{1986} = P_0$, then the triangle $A_1A_2A_3$ is equilateral. (IMO 1986, Problem 2.)
:::

## Talk about it

1. A friend says that complex numbers prove every theorem of plane geometry, so the other chapters are not needed. Use IMO 2020/1 and the incentre to answer.
2. In @lem:cxg-square-roots the wrong signs give an excentre. Is this a fault of the method, or does it say something true about the incentre and the excentres?
