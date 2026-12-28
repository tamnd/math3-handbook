---
title: The midpoint of the arc
---

The incentre $I$ of a triangle $ABC$ is not on the circumcircle, but it has a partner there. Draw the bisector of the angle at $A$ until it meets the circumcircle again, at a point $L$. In a picture with a compass, the circle with the centre $L$ through $B$ seems to pass through $C$ and through $I$. A circle through two vertices and the incentre, with a known centre, turns problems about $I$ into problems about one circle. This section proves the fact and uses it on a problem of the International Mathematical Olympiad.

## The theorem

We start from the point $L$ on the circle, not from the bisector. The perpendicular bisector of $BC$ passes through $O$, so it meets $\Gamma$ at the two ends of a diameter. The midpoint $M$ of $BC$ is inside $\Gamma$ by @lem:cir-inside, and it lies on this diameter, so by @lem:cir-inside again it is between the two ends. The two ends are not on the line $BC$, since that line meets $\Gamma$ only at $B$ and $C$ (@cor:cir-line-twice). So the two ends are on opposite sides of $BC$, and exactly one of them is on the side away from $A$. This point is the midpoint of the arc $BC$ that does not contain $A$.

::: theorem thm:cyq-arc-midpoint (The midpoint of the arc) {lean="none: Mathlib has the south pole of the incentre but not this equality of lengths"}
Let $ABC$ be a triangle with the circumcircle $\Gamma$ and the incentre $I$. Let $L$ be the point of $\Gamma$ on the perpendicular bisector of $BC$, on the other side of $BC$ from $A$. Then $L$ lies on the bisector of the angle at $A$, and
$$ \lvert LB \rvert = \lvert LC \rvert = \lvert LI \rvert . $$
The line $AI$ meets $\Gamma$ at $A$ and $L$ only.
:::

::: figure fig:cyq-arc-midpoint {fig=g24-cyq-arc-midpoint width=0.55}
The bisector of the angle at $A$ meets the circumcircle again at $L$, the midpoint of the arc $BC$. The circle with the centre $L$ passes through $B$, $I$ and $C$. Every point $P$ of this circle inside the triangle sees $BC$ at the same angle as $I$.
:::

The bisector of an angle is a mirror line that exchanges the two arms, so by @prop:dan-reflection it makes opposite directed angles with them. For the angle at $A$ this reads $\measuredangle(AB, AI) \equiv \measuredangle(AI, AC)$. We use this form at each vertex.

::: proof
*The point $L$ is on the bisector.* The points $A$, $B$, $C$, $L$ are four different points of $\Gamma$, and no three of them are collinear (@cor:cir-line-twice). By @thm:dan-concyclic with the chord $BL$ and with the chord $LC$,
$$ \measuredangle BAL \equiv \measuredangle BCL , \qquad \measuredangle LAC \equiv \measuredangle LBC . $$
As $\lvert LB \rvert = \lvert LC \rvert$, @prop:dan-isosceles gives $\measuredangle LBC \equiv \measuredangle BCL$. So $\measuredangle(AB, AL) \equiv \measuredangle(AL, AC)$. Let $\ell'$ be the line through $A$ perpendicular to $AL$. The point $B$ is not on $\ell'$: otherwise $\measuredangle(AB, AL) \equiv 90^\circ$, then also $\measuredangle(AL, AC) \equiv 90^\circ$, and the lines $AB$ and $AC$ would both be perpendicular to $AL$ and so parallel. In the same way $C$ is not on $\ell'$, and neither $B$ nor $C$ is on $AL$. Now $A$ and $L$ are on opposite sides of $BC$, so the segment $AL$ meets the line $BC$ at a point $Y$. By @lem:cir-inside, $Y$ is inside $\Gamma$, because it is between $A$ and $L$, and then $Y$ is between $B$ and $C$. So $B$ and $C$ are on opposite sides of the line $AL$. By @lem:cyq-bisector, the line $AL$ contains the bisector of the angle $\angle BAC$, and $I$ is on the line $AL$.

*Equal lengths.* The incentre is inside the triangle (@thm:ctr-incentre), so it is not on the line $AB$, and $L$, $B$, $I$ are not collinear. Also $I \ne L$, because $I$ is on the side of $BC$ where $A$ is. By the addition law, then the circle and the bisectors at $A$ and $B$,
$$ \measuredangle LBI \equiv \measuredangle LBC + \measuredangle CBI \equiv \measuredangle LAC + \measuredangle CBI \equiv \measuredangle BAL + \measuredangle IBA . $$
The line $IL$ is the line $AL$, so
$$ \measuredangle BIL = \measuredangle(IB, AL) \equiv \measuredangle(IB, AB) + \measuredangle(AB, AL) = \measuredangle IBA + \measuredangle BAL . $$
The two results agree, so $\measuredangle LBI \equiv \measuredangle BIL$, and @prop:dan-isosceles in the triangle $LBI$ gives $\lvert LB \rvert = \lvert LI \rvert$. Finally, $\lvert LB \rvert = \lvert LC \rvert$ because $L$ is on the perpendicular bisector of $BC$. The line $AI$ meets $\Gamma$ at $A$ and $L$, and at no third point by @cor:cir-line-twice.
:::

The circle with the centre $L$ through $B$, $I$, $C$ is the main use of the theorem. Its points $X$ on the side of $BC$ where $A$ is see the segment $BC$ at the angle $\angle BIC = 90^\circ + \tfrac12\angle A$. @exr:cyq-outer-bisectors shows that the circle meets the line $AI$ a second time at the common point of the outer bisectors at $B$ and $C$.

## From directed to ordinary angles

An olympiad problem often gives ordinary angles, and a chase gives directed ones. Chapter 1 links the two through the sense of three points (@def:dan-orientation). By @prop:dan-signed, $\measuredangle XYZ \equiv \angle XYZ$ when $X$, $Y$, $Z$ run clockwise, and $\measuredangle XYZ \equiv -\angle XYZ$ when they run counterclockwise. By @lem:dan-orientation (b), two points off a line $XY$ are on the same side of it exactly when they make triples of the same sense with $X$ and $Y$. We use these facts in the following form.

::: lemma lem:cyq-sense (Equal angles and the sense) {lean="none: G24 writes no Lean; the lemma follows from the sign rule of Chapter 1"}
Let $X$, $Y$, $Z$ and $X'$, $Y'$, $Z'$ be two triples of points, each not collinear, with $\angle X'Y'Z' = \angle XYZ$. If the triples run in the same sense, then $\measuredangle X'Y'Z' \equiv \measuredangle XYZ$. If they run in opposite senses, then $\measuredangle X'Y'Z' \equiv -\measuredangle XYZ$. In particular, if $P$ and $Q$ are on the same side of a line $XZ$ and $\angle XPZ = \angle XQZ$, then $\measuredangle XPZ \equiv \measuredangle XQZ$.
:::

::: proof
By @prop:dan-signed, $\measuredangle XYZ \equiv s\angle XYZ$ and $\measuredangle X'Y'Z' \equiv s'\angle X'Y'Z'$, with $s$ and $s'$ equal to $1$ or $-1$. Here $s = s'$ exactly when the triples run in the same sense. For the last sentence, $X$, $P$, $Z$ runs in the sense opposite to $X$, $Z$, $P$ by @lem:dan-orientation (a), and the same holds for $Q$. By @lem:dan-orientation (b), the triples $X$, $Z$, $P$ and $X$, $Z$, $Q$ run in the same sense. So $X$, $P$, $Z$ and $X$, $Q$, $Z$ run in the same sense.
:::

## Problem 1 of 2006

::: example ex:cyq-imo2006 (IMO 2006, Problem 1)
Let $ABC$ be a triangle with the incentre $I$. A point $P$ inside the triangle satisfies
$$ \angle PBA + \angle PCA = \angle PBC + \angle PCB . $$
Prove that $\lvert AP \rvert \ge \lvert AI \rvert$, with equality exactly when $P = I$.
:::

The problem is from the olympiad in Ljubljana [@imo2006]. *How the figure leads to the idea.* The condition mixes four angles, but two of them add up to $\angle B$ and two to $\angle C$. So the condition fixes the sum $\angle PBC + \angle PCB$, and with it the angle $\angle BPC$. The incentre satisfies the condition, so $P$ sees $BC$ at the same angle as $I$, and $P$ lies on the circle $BIC$. By @thm:cyq-arc-midpoint this circle has the centre $L$. Now $\lvert AP \rvert$ is the distance from $A$ to a point of a known circle, and the triangle inequality finishes the problem (@fig:cyq-arc-midpoint).

::: proof
Write $\beta = \angle PBC$ and $\gamma = \angle PCB$. As $P$ is inside the triangle, it is in the interior of the angles at $B$ and $C$, so $\angle PBA + \beta = \angle B$ and $\angle PCA + \gamma = \angle C$. The condition becomes $(\angle B - \beta) + (\angle C - \gamma) = \beta + \gamma$, so $\beta + \gamma = \tfrac12(\angle B + \angle C)$. By the angle sum in $PBC$ and in $ABC$,
$$ \angle BPC = 180^\circ - \tfrac12(\angle B + \angle C) = 90^\circ + \tfrac12 \angle A . $$
The incentre satisfies the condition, since $BI$ and $CI$ halve the angles, so the same computation gives $\angle BIC = 90^\circ + \tfrac12\angle A$.

The points $P$ and $I$ are inside the triangle, so they are on the same side of $BC$, and $\angle BPC = \angle BIC$. By @lem:cyq-sense, $\measuredangle BPC \equiv \measuredangle BIC$. Neither point is on the line $BC$, so by @thm:dan-concyclic $P$ lies on the circle through $B$, $I$, $C$. By @thm:cyq-arc-midpoint this circle has the centre $L$ and the radius $\lvert LI \rvert$, so $\lvert LP \rvert = \lvert LI \rvert$.

The point $I$ is on the segment $AL$. Indeed, $I$ is on the ray from $A$ along the bisector. This is the ray $AL$, because the ray $AL$ crosses $BC$ between $B$ and $C$, as the proof of @thm:cyq-arc-midpoint showed. Also $I$ is on the side of $BC$ where $A$ is, while $L$ is on the other side. So $\lvert AL \rvert = \lvert AI \rvert + \lvert IL \rvert$. The triangle inequality gives
$$ \lvert AP \rvert \ge \lvert AL \rvert - \lvert LP \rvert = \lvert AL \rvert - \lvert LI \rvert = \lvert AI \rvert . $$
Equality holds exactly when $P$ is on the segment $AL$. The only point of this segment at the distance $\lvert LI \rvert$ from $L$ is $I$, so equality holds exactly when $P = I$.
:::

The solution has two parts of a different kind. The chase showed that $P$ is on a circle. The inequality then came from the centre of that circle, which the chase does not give by itself. This is a common pattern: angles find the circle, and lengths finish the problem.

::: check chk:cyq-arc-midpoint
1. A triangle has $\angle A = 80^\circ$. Find $\angle BIC$ and $\angle BLC$.
2. In the triangle with $\lvert AB \rvert = 13$, $\lvert BC \rvert = 14$, $\lvert CA \rvert = 15$, the radii are $R = 65/8$ and $r = 4$. Use $\cos A = 33/65$ to find $\sin(A/2)$, then $\lvert LB \rvert$ with the law of sines in the triangle $ABL$, and $\lvert AI \rvert$. What do you notice?
3. In the solution of @ex:cyq-imo2006, where did we use that $P$ is inside the triangle?
:::
