---
title: How to chase angles
---

The solutions in this chapter followed a few habits. We collect them here and use them on one more problem.

## Three habits

*From the given to the wanted and back.* Write each hypothesis as an equation of directed angles: a right angle gives $90^\circ$, a circle gives two equal angles, a bisector gives a mirror. Write the claim in the same form: a circle asks for two equal angles, and three points on a line ask for an angle $\equiv 0$. Then work from both ends until the two chains meet.

*Look for the fourth point.* A circle through three points of the figure is a tool only when a fourth point lies on it. The usual fourth points are a foot of an altitude, the midpoint of an arc, a mirror image of the orthocentre and the second point of a line on a circle.

*Name a phantom point.* Suppose the claim says that one point has two properties. Name a point by the property that is easier to see, and prove the other property for it. In the end check which points may coincide, because the chain of angles needs different points.

## Problem 1 of 2004

::: example ex:cyq-imo2004 (IMO 2004, Problem 1)
Let $ABC$ be an acute triangle with $\lvert AB \rvert \ne \lvert AC \rvert$. The circle with the diameter $BC$ meets the sides $AB$ and $AC$ again at $F$ and $E$. Let $M$ be the midpoint of $BC$, and let the bisectors of the angles $\angle BAC$ and $\angle FME$ meet at $R$. Prove that the circles $BFR$ and $CER$ have a common point on the side $BC$.
:::

This is the first problem of the olympiad in Athens [@djukic2006; @imo2004]. *How the figure leads to the idea.* By @cor:cir-semicircle, $F$ and $E$ are the feet of the altitudes from $C$ and $B$. In a figure the point $R$ seems to lie on the circle $AEF$, and the two circles seem to meet at the point $K$ where the bisector at $A$ crosses $BC$. So we name $K$ first, as a phantom point, and prove that it lies on both circles.

::: proof
*The point $R$.* The triangle is acute, so $F$ is between $A$ and $B$ and $E$ is between $A$ and $C$ (@lem:dan-foot). So the bisector of $\angle FAE$ is the bisector of $\angle BAC$. The points $E$ and $F$ are on the circle with the centre $M$, so $\lvert ME \rvert = \lvert MF \rvert$, and the bisector of $\angle FME$ is the perpendicular bisector of $EF$ (@prop:iso-apex-line). The right triangles $ABE$ and $ACF$ give $\lvert AE \rvert = \lvert AB \rvert \cos A$ and $\lvert AF \rvert = \lvert AC \rvert \cos A$, so $\lvert AE \rvert \ne \lvert AF \rvert$. Thus $A$ is not on the perpendicular bisector of $EF$ (@thm:iso-perp-bisector), the two bisectors are different lines, and $R$ is their only common point. By @thm:cyq-arc-midpoint for the triangle $AEF$, the point $L$ of the circle $AEF$ on the perpendicular bisector of $EF$, on the other side of $EF$ from $A$, lies on the bisector at $A$. So $R = L$, and $R$ is a point of the circle $AEF$ other than $A$, $E$, $F$.

*The phantom point.* By @lem:ctr-crossbar the bisector at $A$ meets $BC$ at a point $K$ between $B$ and $C$. If $R = K$, then $K$ is on both circles. Otherwise the line $RK$ is the bisector $AR$. By @thm:dan-concyclic in the circle $AEFR$, and by (1) of @sec:cyq-altitudes,
$$ \measuredangle FRK = \measuredangle FRA \equiv \measuredangle FEA = \measuredangle(EF, CA) \equiv \measuredangle(EF, AB) + \measuredangle(AB, CA) \equiv \measuredangle(CA, BC) + \measuredangle(AB, CA) \equiv \measuredangle(AB, BC) = \measuredangle FBK . $$
The point $B$ is not on the line $FK$, since otherwise this line is $AB$ and $K = B$. The point $R$ is not on it either, since otherwise $F$ is on the line $AK$ and $F = A$. By @thm:dan-concyclic, $K$ lies on the circle $BFR$. In the same way $\measuredangle ERK \equiv \measuredangle(AC, BC) = \measuredangle ECK$, and $K$ lies on the circle $CER$.
:::

The phantom point $K$ turned an existence claim into two equations. The hypothesis $\lvert AB \rvert \ne \lvert AC \rvert$ served only to make $R$ a single point.

::: check chk:cyq-method
1. In the solution above, find the two places where the chain of angles needs points that are different.
2. You must prove that a point $P$ lies on a circle $\omega$. Describe one start with a fourth point and one start with a phantom point.
:::
