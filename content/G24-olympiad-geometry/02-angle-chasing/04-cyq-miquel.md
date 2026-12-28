---
title: Miquel's theorem
---

Draw four lines, no two parallel and no three through one point. Any three of them make a triangle, so there are four triangles. Draw their four circumcircles. In every picture the four circles seem to pass through one point. Four circles in general position have no common point, so a reason must exist. This section finds it in a theorem about one triangle.

## Three circles of a triangle

::: theorem thm:cyq-miquel-triangle (Miquel's theorem for a triangle) {lean="none: Miquel's theorem is not in Mathlib"}
Let $ABC$ be a triangle, and let $D$, $E$, $F$ be points of the lines $BC$, $CA$, $AB$, none of them a vertex. Then the circles $AEF$, $BFD$ and $CDE$ have a common point.
:::

::: figure fig:cyq-miquel-triangle {fig=g24-cyq-miquel-triangle width=0.95}
The circles $AEF$, $BFD$ and $CDE$ pass through one point $M$. In (a) the points $D$, $E$, $F$ are inside the sides, and the lines $MD$, $ME$, $MF$ make equal angles with the sides. In (b) the point $D$ lies outside the segment $BC$, and $M$ lies outside the triangle.
:::

The points may lie outside the segments, and two of the circles may touch. The proof treats these cases with one more fact about circles.

::: proof
*The circles exist.* The points $A$, $E$, $F$ are not collinear. Otherwise the line through $A$ and $E$, which is $CA$, would contain $F$, and $F$ would be in $CA \cap AB = \{A\}$. In the same way $B$, $F$, $D$ and $C$, $D$, $E$ are not collinear, so the three circles $\omega_A = AEF$, $\omega_B = BFD$, $\omega_C = CDE$ exist (@prop:cir-three-points). Also $D$, $E$, $F$ are three different points, because two of them can coincide only at a vertex. The point $C$ is not on the line $DE$: otherwise this line is $CD = BC$, and $E$ is in $BC \cap CA = \{C\}$.

*Two common points.* If $\omega_A = \omega_B$, this circle contains the three different points $A$, $F$, $B$ of the line $AB$, which @cor:cir-line-twice forbids. Two different circles have at most two common points (@prop:cir-three-points). So either $\omega_A$ and $\omega_B$ meet only at $F$, or they meet at $F$ and at one more point $M$.

*The case of one common point.* Let $P$ and $Q$ be the centres of $\omega_A$ and $\omega_B$. They are different, because two circles with one centre and the common point $F$ are equal. If $F$ were not on the line $PQ$, its mirror image $F'$ in this line would be a second point with $\lvert PF' \rvert = \lvert PF \rvert$ and $\lvert QF' \rvert = \lvert QF \rvert$, so a second common point. So $F$ is on the line $PQ$. Let $t$ be the line through $F$ perpendicular to $PQ$. The radii $PF$ and $QF$ lie on the line $PQ$, so by @thm:cir-tangent-radius (a), $t$ is the tangent to both circles at $F$. By @prop:dan-tangent in $\omega_A$ and in $\omega_B$,
$$ \measuredangle(t, FE) \equiv \measuredangle FAE = \measuredangle(AB, CA), \qquad \measuredangle(t, FD) \equiv \measuredangle FBD = \measuredangle(AB, BC) . $$
By the laws of @prop:dan-laws, $\measuredangle DFE \equiv \measuredangle(FD, t) + \measuredangle(t, FE) \equiv \measuredangle(BC, AB) + \measuredangle(AB, CA) \equiv \measuredangle(BC, CA) = \measuredangle DCE$. The point $F$ is not on the line $DE$, since otherwise $\measuredangle DFE \equiv 0$ and $BC \parallel CA$. So $F$ lies on $\omega_C$ by @thm:dan-concyclic.

*The case of two common points.* The point $M$ is not $A$: otherwise $\omega_B$ contains $A$, $F$, $B$. In the same way $M \ne B$, and $M \ne C$ because $\omega_A$ does not contain the three points $A$, $E$, $C$ of one line. If $M = D$ or $M = E$, then $M$ lies on $\omega_C$, and we are done. Otherwise $M$, $A$, $E$, $F$ are four different points of $\omega_A$, and no three of them are collinear (@cor:cir-line-twice). By @thm:dan-concyclic in $\omega_A$ and in $\omega_B$,
$$ \measuredangle FME \equiv \measuredangle FAE = \measuredangle(AB, CA), \qquad \measuredangle DMF \equiv \measuredangle DBF = \measuredangle(BC, AB) . $$
By the addition law, $\measuredangle DME \equiv \measuredangle DMF + \measuredangle FME \equiv \measuredangle(BC, CA) = \measuredangle DCE$. As before, $M$ is not on the line $DE$, and @thm:dan-concyclic puts $M$ on $\omega_C$.
:::

The proof used no picture. Where $D$, $E$, $F$ lie on their lines does not matter, and @fig:cyq-miquel-triangle (b) is covered as well as (a).

## The common point sees the sides at equal angles

::: example ex:cyq-pivot (Equal angles at the common point)
Let $D$, $E$, $F$ and a common point $M$ be as in @thm:cyq-miquel-triangle, and let $M$ be none of the points $D$, $E$, $F$. Prove that
$$ \measuredangle(MD, BC) \equiv \measuredangle(ME, CA) \equiv \measuredangle(MF, AB) . $$
:::

*How the figure leads to the idea.* In @fig:cyq-miquel-triangle (a) the three lines from $M$ seem to cross the sides at equal angles. The lines $ME$ and $MF$ end on the circle $AEF$, and the chord $MA$ of this circle is seen from $E$ and from $F$. So the angles at $E$ and at $F$ are two views of one chord.

::: proof
A common point of the three circles is not a vertex. For example, $A$ is not on the circle $BFD$, because this circle would then contain the three points $A$, $F$, $B$ of one line. So $M$, $A$, $E$, $F$ are four different points of the circle $AEF$, and no three of them are collinear. With the chord $MA$, @thm:dan-concyclic gives $\measuredangle MFA \equiv \measuredangle MEA$. As $F$ is on $AB$ and $E$ is on $CA$, this says $\measuredangle(MF, AB) \equiv \measuredangle(ME, CA)$. The circle $CDE$ with the chord $MC$ gives $\measuredangle MDC \equiv \measuredangle MEC$ in the same way, that is, $\measuredangle(MD, BC) \equiv \measuredangle(ME, CA)$.
:::

In particular, if $MF \perp AB$, then also $MD \perp BC$ and $ME \perp CA$. Chapter 5 uses this for the feet of the perpendiculars from a point.

## Four lines

::: definition def:cyq-complete-quadrilateral (Complete quadrilateral) {lean="none: Mathlib has no complete quadrilaterals"}
A **complete quadrilateral** is a set of four lines, no two of them parallel and no three through one point. The six points where two of the lines meet are its *vertices*. Any three of the four lines form a *triangle* of the complete quadrilateral.
:::

The six vertices are different. If two pairs of lines met at one point, this point would be on at least three of the lines. So each line carries exactly three vertices. Three of the lines meet at three different points, and these points are not collinear: otherwise the line through them is one of the three lines, and the other two meet on it. So each triangle of the complete quadrilateral is a true triangle.

::: theorem thm:cyq-miquel (Miquel's theorem) {lean="none: Miquel's theorem is not in Mathlib"}
The circumcircles of the four triangles of a complete quadrilateral pass through one point, and this point is not a vertex. It is the only common point of the four circles, and it is called the **Miquel point** of the complete quadrilateral.
:::

::: figure fig:cyq-complete-quadrilateral {fig=g24-cyq-complete-quadrilateral width=0.6}
A complete quadrilateral with the lines $a$, $b$, $c$, $d$ and the six vertices $A$, $B$, $C$, $D$, $E$, $F$. The circumcircles of the four triangles $ABC$, $AEF$, $BFD$, $CDE$ pass through the Miquel point $M$.
:::

::: proof
Call the lines $a$, $b$, $c$, $d$. Let $ABC$ be the triangle of $a$, $b$, $c$, with $a = BC$, $b = CA$, $c = AB$, and let $d$ meet $a$, $b$, $c$ at $D$, $E$, $F$ (@fig:cyq-complete-quadrilateral). The other triangles are $AEF$, $BFD$ and $CDE$. As the six vertices are different, $D$, $E$, $F$ are not vertices of $ABC$, and @thm:cyq-miquel-triangle gives a common point $M$ of the circles $\omega_A = AEF$, $\omega_B = BFD$, $\omega_C = CDE$.

*The point $M$ is not a vertex.* The circle $\omega_A$ contains $A$, $E$, $F$. The vertex $B$ is on the line $c$ with $A$ and $F$, the vertex $C$ is on $b$ with $A$ and $E$, and $D$ is on $d$ with $E$ and $F$. A line meets a circle at most twice (@cor:cir-line-twice), so $B$, $C$, $D$ are not on $\omega_A$. In the same way $A$, $C$, $E$ are not on $\omega_B$, and $F$ is not on $\omega_C$, because it is on $d$ with $D$ and $E$. So $M$ is none of the six vertices.

*The point $M$ is on the circle $ABC$.* The points $M$, $A$, $E$, $F$ are four different points of $\omega_A$, and $M$, $B$, $D$, $F$ are four different points of $\omega_B$. By the addition law and @thm:dan-concyclic,
$$ \measuredangle AMB \equiv \measuredangle AMF + \measuredangle FMB \equiv \measuredangle AEF + \measuredangle FDB = \measuredangle(b, d) + \measuredangle(d, a) \equiv \measuredangle(b, a) = \measuredangle ACB . $$
The point $M$ is not on the line $AB$, since otherwise $\measuredangle AMB \equiv 0$ and $a \parallel b$. So $M$ lies on the circle $ABC$ by @thm:dan-concyclic.

*Only one point.* The circles $\omega_A$ and $\omega_B$ are different and have the common points $F$ and $M$, so they have no other common point. As $F$ is not on $\omega_C$, the point $M$ is the only common point of the four circles.
:::

If $D$, $E$, $F$ in @thm:cyq-miquel-triangle are collinear, the line through them meets each side line at a point that is not a vertex. So it is not parallel to a side and passes through no vertex, and the four lines form a complete quadrilateral. Then the common point of the three circles also lies on the circumcircle of $ABC$.

## When the four vertices are concyclic

A quadrilateral $ABCD$ whose opposite sides are not parallel gives a complete quadrilateral. Its two extra vertices are the meeting points of the opposite sides, and the Miquel point tells whether the four corners lie on a circle.

::: proposition prop:cyq-miquel-cyclic (The Miquel point and a cyclic quadrilateral) {lean="none: Miquel's theorem is not in Mathlib"}
Let $A$, $B$, $C$, $D$ be four points, no three of them on a line. Let the lines $AB$ and $CD$ meet at $E$, and let the lines $BC$ and $DA$ meet at $F$. Then the lines $AB$, $BC$, $CD$, $DA$ form a complete quadrilateral with a Miquel point $M$, and
$$ \measuredangle EMF \equiv \measuredangle(AB, BC) + \measuredangle(CD, DA) . $$
So $A$, $B$, $C$, $D$ lie on one circle exactly when $M$ lies on the line $EF$.
:::

::: proof
No two of the four lines are parallel: two adjacent lines share a corner, and the opposite pairs meet at $E$ and $F$. Any three of the lines contain two adjacent ones. These meet at a corner, and if the third line passed through it, then three corners would be on one line. So the lines form a complete quadrilateral, with the vertices $A$, $B$, $C$, $D$, $E$, $F$. The lines $AB$, $BC$, $CD$ form the triangle $BCE$, and $BC$, $CD$, $DA$ form the triangle $CDF$. By @thm:cyq-miquel, $M$ lies on the circles $BCE$ and $CDF$ and is not a vertex. So $M$, $B$, $C$, $E$ are four different points of one circle, and so are $M$, $C$, $D$, $F$. By the addition law and @thm:dan-concyclic,
$$ \measuredangle EMF \equiv \measuredangle EMC + \measuredangle CMF \equiv \measuredangle EBC + \measuredangle CDF = \measuredangle(AB, BC) + \measuredangle(CD, DA) . $$
The lines $ME$ and $MF$ pass through $M$, so they are equal exactly when $\measuredangle EMF \equiv 0$ (@prop:dan-laws (iii)). By the formula, this happens exactly when $\measuredangle(AB, BC) \equiv \measuredangle(DA, CD)$, that is, $\measuredangle ABC \equiv \measuredangle ADC$. The points $B$ and $D$ are not on the line $AC$, so by @thm:dan-concyclic this holds exactly when $A$, $B$, $C$, $D$ lie on one circle.
:::

::: check chk:cyq-miquel
1. A triangle has no right angle, and $D$, $E$, $F$ are the feet of its altitudes. Which point is common to the circles $AEF$, $BFD$, $CDE$?
2. Now let $D$, $E$, $F$ be the midpoints of the sides. Which point is common to the three circles?
3. In @prop:cyq-miquel-cyclic, why must no three of $A$, $B$, $C$, $D$ lie on one line?
:::
