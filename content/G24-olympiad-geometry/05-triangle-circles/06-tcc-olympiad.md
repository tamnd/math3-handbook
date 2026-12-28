---
title: Olympiad problems
---

The circles of this chapter come with many right angles and many equal lengths. A radius meets a tangent at a right angle, two tangents from a point are equal, and a bisector at a vertex is perpendicular to the outer bisector. In each problem below, one such fact turns the question into a computation with the lengths $s - a$, $s - b$, $s - c$ or with @prop:tcc-pedal-sides.

::: example ex:tcc-imo2012 (IMO 2012, Problem 1)
The problem is from the olympiad in Mar del Plata [@imo2012]. Let $J$ be the excentre of the triangle $ABC$ opposite $A$. The excircle touches the side $BC$ at $M$ and the lines $AB$ and $AC$ at $K$ and $L$. The lines $LM$ and $BJ$ meet at $F$, and the lines $KM$ and $CJ$ meet at $G$. Let $S$ and $T$ be the points where the lines $AF$ and $AG$ meet the line $BC$. Prove that $M$ is the midpoint of $ST$.
:::

*How the figure leads to the idea.* In @fig:tcc-imo2012 the line $AF$ looks perpendicular to $BJ$. If it is, then the reflection in the outer bisector $BJ$ maps $A$ to $S$, so $\lvert BS \rvert = \lvert BA \rvert = c$. With $\lvert BM \rvert = s - c$ we get $\lvert SM \rvert = s$, and on the other side $\lvert TM \rvert = s$ in the same way. To prove $AF \perp BJ$, we show that $F$ is on the circle with the diameter $AJ$, which passes through $K$ and $L$.

::: figure fig:tcc-imo2012 {fig=g24-tcc-imo2012 width=0.6}
IMO 2012, Problem 1. The lines $AF$ and $AG$ are perpendicular to $BJ$ and $CJ$. They meet the line $BC$ at $S$ and $T$, and $\lvert SM \rvert = \lvert TM \rvert = s$.
:::

::: proof
*The facts we use.* By @prop:tcc-excentres, $J$ is on the bisector $AI$ of the angle $A$, and $BJ \perp BI$, $CJ \perp CI$. The excircle touches the side $BC$ at $M$, the ray $AB$ beyond $B$ at $K$, and the ray $AC$ beyond $C$ at $L$. By @prop:tcc-tangent-lengths, $\lvert BM \rvert = \lvert BK \rvert = s - c$ and $\lvert CM \rvert = \lvert CL \rvert = s - b$. As $\lvert CL \rvert = \lvert CM \rvert$ and $\lvert JL \rvert = \lvert JM \rvert$, the line $CJ$ is the perpendicular bisector of $LM$ (@cor:iso-two-points), so $LM \perp CJ$. In the same way $BJ$ is the perpendicular bisector of $KM$.

*Different points.* The line $LM$ meets the line $AC$ only at $L$, so $A$ is not on $LM$, and $F \ne A$. The centre $J$ is not on the chord $LM$: otherwise $LM$ is a diameter, and the tangents $AC$ and $BC$ at its ends are parallel. So $F \ne J$. If $F = L$, then the line $BJ$ is the line $LJ$, which is perpendicular to $AC$ at $L$. So $AF = AC$ is perpendicular to $BJ$, and we can go to the last step. From now on $F \ne L$.

*The angle at $F$.* Let $\varepsilon = 1$ if $A$, $B$, $C$ run clockwise and $\varepsilon = -1$ otherwise. The point $I$ is inside the triangle (@thm:ctr-incentre). So $I$ is on the same side of $BC$ as $A$, and on the same side of $CA$ as $B$. By @lem:dan-orientation, the triples $C, I, B$ and $C, A, I$ run in the same sense as $A, B, C$. By @prop:dan-signed and @ex:ctr-angle-bic,
$$ \measuredangle CIB \equiv \varepsilon \left(90^\circ + \tfrac12 A\right) , \qquad \measuredangle CAI \equiv \varepsilon \cdot \tfrac12 A . $$
The lines $CJ$ and $BJ$ are the lines $CI$ and $BI$ turned through $90^\circ$, so $\measuredangle(CJ, BJ) \equiv \measuredangle CIB$ by @prop:dan-laws. Hence
$$ \measuredangle LFJ = \measuredangle(LM, BJ) \equiv \measuredangle(LM, CJ) + \measuredangle(CJ, BJ) \equiv 90^\circ + \varepsilon \left(90^\circ + \tfrac12 A\right) \equiv \varepsilon \cdot \tfrac12 A \equiv \measuredangle LAJ , $$
since $90^\circ + 90^\circ \varepsilon$ is $0^\circ$ or $180^\circ$, and the lines $AL$, $AJ$ are the lines $AC$, $AI$.

*The circle.* The line $LJ$ is perpendicular to $AC$ at $L$, so $A$ is not on it. It meets $LM$ only at $L$, so $F$ is not on it either. By @thm:dan-concyclic, $A$, $F$, $J$, $L$ lie on one circle. As $\angle ALJ = 90^\circ$, this is the circle with the diameter $AJ$ (@cor:cir-semicircle (b)). Since $F \ne A$ and $F \ne J$, @cor:cir-semicircle (a) gives $\angle AFJ = 90^\circ$. So $AF \perp BJ$.

*The last step.* The reflection in $BJ$ swaps $K$ and $M$, so it maps the ray $BK$ onto the ray $BM$. The point $A$ is on the ray opposite to $BK$. So its image $A'$ is on the ray opposite to $BM$, the ray from $B$ away from $C$, and $\lvert BA' \rvert = c$. The segment $AA'$ is perpendicular to $BJ$, so $A'$ is on the line $AF$. The lines $AF$ and $BC$ are different and meet only at $S$, so $S = A'$. Then $B$ is between $S$ and $M$, and
$$ \lvert SM \rvert = \lvert SB \rvert + \lvert BM \rvert = c + (s - c) = s . $$
The same steps with $B$ and $C$ exchanged give $AG \perp CJ$, a point $T$ on the ray from $C$ away from $B$, and $\lvert TM \rvert = b + (s - b) = s$. The points $S$ and $T$ lie on opposite sides of $M$, so $M$ is the midpoint of $ST$.
:::

The proof gives more than the problem asks: $\lvert ST \rvert = 2s$ is the perimeter of the triangle.

::: example ex:tcc-imo2003 (IMO 2003, Problem 4)
The problem is from the olympiad in Tokyo [@imo2003]. Let $ABCD$ be a cyclic quadrilateral. Let $P$, $Q$, $R$ be the feet of the perpendiculars from $D$ to the lines $AB$, $BC$, $CA$. Prove that the bisectors of the angles $\angle ABC$ and $\angle CDA$ meet on the line $AC$ exactly when $\lvert RP \rvert = \lvert RQ \rvert$.
:::

*How the figure leads to the idea.* The points $P$, $Q$, $R$ are the pedal triangle of $D$ for the triangle $ABC$. So @prop:tcc-pedal-sides gives their distances. The bisectors meet the line $AC$ at points that the angle bisector theorem fixes by ratios. So both conditions become equations between lengths.

::: proof
Let $\Gamma$ be the circle through $A$, $B$, $C$, $D$, with the radius $R_\Gamma$. In the notation of @def:tcc-pedal for the triangle $ABC$ and the point $D$, we have $P = D_c$, $Q = D_a$ and $R = D_b$. By @prop:tcc-pedal-sides and @thm:law-sines-circle,
$$ \lvert RP \rvert = \lvert DA \rvert \sin \angle BAC = \frac{\lvert DA \rvert \, \lvert BC \rvert}{2R_\Gamma} , \qquad \lvert RQ \rvert = \lvert DC \rvert \sin \angle BCA = \frac{\lvert DC \rvert \, \lvert AB \rvert}{2R_\Gamma} . $$
So $\lvert RP \rvert = \lvert RQ \rvert$ exactly when $\lvert DA \rvert / \lvert DC \rvert = \lvert BA \rvert / \lvert BC \rvert$.

The bisector of $\angle ABC$ meets the segment $AC$ at a point $X$ with $\lvert AX \rvert / \lvert XC \rvert = \lvert BA \rvert / \lvert BC \rvert$, by @thm:smr-angle-bisector. The bisector of $\angle CDA$ meets it at a point $Y$ with $\lvert AY \rvert / \lvert YC \rvert = \lvert DA \rvert / \lvert DC \rvert$. Neither bisector is the line $AC$, so each meets this line only at $X$ or at $Y$. Thus the bisectors meet on the line $AC$ exactly when $X = Y$. On the segment $AC$, the ratio $\lvert AZ \rvert / \lvert ZC \rvert$ grows strictly as $Z$ moves from $A$ to $C$, so one ratio belongs to one point. Hence $X = Y$ exactly when the two ratios agree, and this is the condition for $\lvert RP \rvert = \lvert RQ \rvert$.
:::

Since $D$ is on $\Gamma$, the points $P$, $Q$, $R$ are on the Simson line of $D$ (@thm:tcc-simson). So the condition says that $R$ is the midpoint of $PQ$. The proof does not need this, but a figure shows it at once.

::: check chk:tcc-olympiad
1. In @ex:tcc-imo2012, take $a = 4$, $b = 4.8$, $c = 3.6$ as in @fig:tcc-imo2012. Find $\lvert BS \rvert$, $\lvert BM \rvert$ and $\lvert ST \rvert$.
2. In @ex:tcc-imo2012, why is the line $AA'$ the line $AF$?
3. In @ex:tcc-imo2003, let $ABCD$ be a square. Find $P$, $Q$, $R$, and check both conditions.
:::
