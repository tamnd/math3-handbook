---
title: Right angles make circles
---

The opening asked how many circles pass through four of the seven points $A$, $B$, $C$, $D$, $E$, $F$, $H$. We first find these circles. Then they put the mirror images of $H$ on the circumcircle, and they show that $H$ is the incentre of the triangle of the feet when the triangle is acute.

Throughout the chapter, $ABC$ is a triangle with the circumcircle $\Gamma$, the circumcentre $O$ and the circumradius $R$. The feet of the altitudes from $A$, $B$, $C$ are $D$, $E$, $F$, on the lines $BC$, $CA$, $AB$, and the altitudes meet at the [[orthocentre|orthocentre]] $H$ (@thm:ctr-orthocentre). The angle $\angle A$ of the triangle means $\angle BAC$, and so on.

## Six circles

If the triangle has a right angle at $A$, then $D$ is the only foot that is not $A$: the altitudes from $B$ and $C$ are the lines $BA$ and $CA$, so $E = F = H = A$. Some of the seven points then coincide, and three of the circles below have no meaning. For this reason we exclude right angles.

::: proposition prop:cyq-six-circles (The six circles of the altitudes) {lean="none: Mathlib has the altitudes but not the cyclic quadrilaterals of their feet"}
Let $ABC$ be a triangle with no right angle. Then the seven points $A$, $B$, $C$, $D$, $E$, $F$, $H$ are different, and each of the following groups of four points lies on one circle:

- $B$, $C$, $E$, $F$ on the circle with the diameter $BC$; $C$, $A$, $F$, $D$ on the circle with the diameter $CA$; $A$, $B$, $D$, $E$ on the circle with the diameter $AB$;
- $A$, $H$, $E$, $F$ on the circle with the diameter $AH$; $B$, $H$, $F$, $D$ on the circle with the diameter $BH$; $C$, $H$, $D$, $E$ on the circle with the diameter $CH$.
:::

::: proof
First we show that the points are different. A foot is never the opposite vertex: $D$ is on the line $BC$, and $A$ is not. If $D = B$, then $AB \perp BC$ and the angle at $B$ is a right angle. So $D \ne B$, and in the same way $D \ne C$, and each foot differs from the two vertices of its side. If $E = F$, this point is on the lines $CA$ and $AB$, so it is $A$, and then $BA \perp AC$, a right angle at $A$. So the three feet are different.

Next, $H$ is not a vertex. If $H = A$, then $A$ is on the altitude from $B$, which is then the line $BA$, and $BA \perp CA$. Finally $H$ is not a foot. If $H = D$, then $H$ is on the line $BC$ and on the altitude from $B$. This altitude is not the line $BC$, since it is perpendicular to $CA$, so the two lines meet only at $B$, and $H = B$, which we have excluded. The same argument works for $E$ and $F$.

Now take the right angle at $D$. The line $AD$ is perpendicular to $BC$, $D \ne B$ and $D \ne A$, so $\angle ADB = 90^\circ$, and by @cor:cir-semicircle (b) the point $D$ is on the circle with the diameter $AB$. In the same way $\angle AEB = 90^\circ$ puts $E$ on this circle. This gives the circle through $A$, $B$, $D$, $E$, and the circles on $BC$ and $CA$ follow in the same way.

For the circle on $AH$, the point $E$ is on the line $CA$ and on the altitude $BH$, which is perpendicular to $CA$. As $E \ne A$ and $E \ne H$, we get $\angle AEH = 90^\circ$, and $E$ is on the circle with the diameter $AH$. The same holds for $F$. The circles on $BH$ and $CH$ follow in the same way.
:::

The circles give equal directed angles. Here is the one that we use most. The points $B$, $C$, $E$, $F$ are on one circle. The point $F$ is not on the line $BE$: this line meets the line $AB$ only at $B$, and $F \ne B$. In the same way $C$ is not on the line $BE$, because $E \ne C$. So @thm:dan-concyclic gives $\measuredangle EFB \equiv \measuredangle ECB$. The line $FB$ is the line $AB$ and the line $CE$ is the line $CA$, so
$$ \measuredangle(EF, AB) \equiv \measuredangle(CA, BC) . \qquad (1) $$
This holds for every triangle with no right angle, whatever the positions of the feet. @sec:cyq-antiparallel returns to it.

::: figure fig:cyq-six-circles {fig=g24-cyq-six-circles width=0.55}
The six circles when the angle at $A$ is obtuse. The feet $E$ and $F$ lie on the side lines beyond $A$, and $H$ is outside the triangle. The proof of @prop:cyq-six-circles does not change.
:::

@fig:cyq-six-circles shows the six circles for a triangle with an obtuse angle. The proof used only right angles, so it does not depend on the shape of the triangle.

## The reflections of the orthocentre

The circles of the altitudes put the mirror images of $H$ on the circumcircle.

::: theorem thm:cyq-reflect-orthocentre (Reflections of the orthocentre) {lean="none: the reflections of the orthocentre are not in Mathlib"}
Let $ABC$ be a triangle with the circumcircle $\Gamma$ and the orthocentre $H$.

(a) The mirror images $H_a$, $H_b$, $H_c$ of $H$ in the lines $BC$, $CA$, $AB$ lie on $\Gamma$.

(b) Let $M$ be the midpoint of $BC$. The mirror image $H'$ of $H$ in the point $M$ lies on $\Gamma$, and $AH'$ is a diameter of $\Gamma$. The same holds for the midpoints of $CA$ and $AB$.
:::

::: figure fig:cyq-reflect {fig=g24-cyq-reflect width=0.55}
The mirror images $H_a$, $H_b$, $H_c$ of $H$ in the side lines, and the image $H'$ in the midpoint $M$ of $BC$, lie on the circumcircle. The point $H'$ is opposite to $A$. The dashed circle $BHC$ has the radius $R$ (@exr:cyq-equal-radii).
:::

::: proof
*A right angle.* Suppose that the angle at $A$ is a right angle, so that $H = A$. The images of $A$ in the lines $AB$ and $CA$ are $A$ itself. The image $A_1$ of $A$ in the line $BC$ has $\lvert BA_1 \rvert = \lvert BA \rvert$ and $\lvert CA_1 \rvert = \lvert CA \rvert$, so the triangles $BA_1C$ and $BAC$ are congruent by SSS (@thm:cgr-sss), and $\angle BA_1C = 90^\circ$. By @cor:cir-semicircle (b), $A_1$ is on the circle with the diameter $BC$, which is $\Gamma$. The image of $A$ in the midpoint of $AB$ is $B$, and in the midpoint of $CA$ it is $C$. The midpoint $M$ of the hypotenuse is the centre of $\Gamma$, so the image of $A$ in $M$ is the point of $\Gamma$ opposite to $A$. A right angle at $B$ or at $C$ is the same with other names. From now on the triangle has no right angle, and @prop:cyq-six-circles applies.

*Part (a).* For $H_a$ this is @ex:dan-reflected-orthocentre. Its proof uses @ex:dan-orthocentre, $\measuredangle BHC \equiv \measuredangle CAB$, and the change of sign under a reflection (@prop:dan-reflection). The images in $CA$ and $AB$ follow in the same way. We note that $H$ is not on the line $BC$: otherwise $H$ is on the line $BC$ and on the altitude from $A$, so $H = D$, which @prop:cyq-six-circles excludes.

*Part (b).* The points $B$, $H$, $C$ are not collinear, as we saw. The point $H'$ is not on the line $BH$. Otherwise $M$, the midpoint of $HH'$, would be on the line $BH$, and this line would be $BC$. So $B$, $H$, $C$, $H'$ form a quadrilateral whose diagonals $BC$ and $HH'$ bisect each other at $M$. By @thm:pgm-tests (c) it is a parallelogram, so $BH' \parallel HC$. As $HC \perp AB$, also $BH' \perp AB$ (@prop:dan-laws). Here $H' \ne B$, since otherwise $H = C$. Also $H' \ne A$, since the line $BH'$ is perpendicular to $AB$ and so it is not the line $BA$. So $\angle ABH' = 90^\circ$, and in the same way $\angle ACH' = 90^\circ$. By @cor:cir-semicircle (b), $B$ and $C$ lie on the circle with the diameter $AH'$. This circle passes through $A$, $B$ and $C$, so it is $\Gamma$ by @prop:cir-three-points. Thus $H'$ is on $\Gamma$ and $AH'$ is a diameter.
:::

Part (b) gives a relation of vectors. The point $M$ is the midpoint of $HH'$, and $O$ is the midpoint of $AH'$, so $H + H' = 2M$ and $A + H' = 2O$. Subtract: $A - H = 2(O - M)$. The vector from $H$ to $A$ is twice the vector from $M$ to $O$, and $\lvert AH \rvert = 2\lvert OM \rvert$ for every triangle.

## The orthic triangle

The feet $D$, $E$, $F$ are the corners of a triangle, but this needs a proof: three points on the three side lines can lie on one line. We compute the directed angle at $D$. Let the triangle have no right angle. The points $C$, $D$, $H$, $E$ are on one circle. The line $EH$ is the line $BE$, which meets the line $BC$ only at $B$, so neither $D$ nor $C$ is on it. So @thm:dan-concyclic gives
$$ \measuredangle EDH \equiv \measuredangle ECH = \measuredangle(CA, CF) \equiv \measuredangle(CA, AB) + \measuredangle(AB, CF) \equiv \measuredangle CAB + 90^\circ . $$
In the same way the circle $B$, $D$, $H$, $F$, with the chord $HF$ on the line $CF$, gives $\measuredangle HDF \equiv \measuredangle HBF = \measuredangle(BE, AB) \equiv 90^\circ + \measuredangle CAB$. Hence
$$ \measuredangle EDH \equiv \measuredangle HDF \qquad (2) $$
and $\measuredangle EDF \equiv \measuredangle EDH + \measuredangle HDF \equiv 2 \measuredangle CAB$. If $D$, $E$, $F$ were on one line, then $2\measuredangle CAB \equiv 0$ (@cor:dan-collinear). By @prop:dan-signed, the directed angle $\measuredangle CAB$ is $\angle A$ or $-\angle A$ up to a multiple of $180^\circ$, so $2\angle A$ would be a multiple of $180^\circ$, and $\angle A = 90^\circ$. This is excluded.

::: definition def:cyq-orthic (Orthic triangle) {lean="none: Mathlib has the feet of the altitudes but no name for their triangle"}
Let $ABC$ be a triangle with no right angle, and let $D$, $E$, $F$ be the feet of the altitudes from $A$, $B$, $C$. The triangle $DEF$ is the **orthic triangle** of $ABC$.
:::

Equation (2) says that the line $AD$ makes equal directed angles with $DE$ and with $DF$. To pass to ordinary angles, we need a fact about two perpendicular lines.

::: lemma lem:cyq-bisector (Which of two bisectors) {lean="none: a fact of position with two lines, proved with coordinates"}
Let $\ell$ and $\ell'$ be perpendicular lines that meet at $D$. Let $E$ and $F$ be points on none of the two lines, with $\measuredangle(DE, \ell) \equiv \measuredangle(\ell, DF)$. Then exactly one of the two lines has $E$ and $F$ on opposite sides. That line contains the bisector of the angle $\angle EDF$, and the other line is perpendicular to this bisector.
:::

::: proof
Take coordinates with $D$ at the origin, $\ell$ as the $y$-axis and $\ell'$ as the $x$-axis. Let $E = (x, y)$, with $x \ne 0$ and $y \ne 0$. By @def:dan-directed-angle, a directed angle of two lines is the difference of their angles of inclination. The line $\ell$ has the inclination $90^\circ$, so the hypothesis says that the inclinations $\alpha$ of $DE$ and $\beta$ of $DF$ have $\beta \equiv 180^\circ - \alpha$. The line through the origin with the inclination $180^\circ - \alpha$ is the mirror image of $DE$ in the $y$-axis, and it passes through $(-x, y)$. So $F = t(-x, y)$ for a number $t \ne 0$.

If $t > 0$, then $E$ and $F$ are on the same side of the $x$-axis and on opposite sides of the $y$-axis. The unit vectors along $DE$ and $DF$ are $(x, y)/s$ and $(-x, y)/s$ with $s = \sqrt{x^2 + y^2}$, and their sum $(0, 2y)/s$ points along $\ell$. The sum of two unit vectors that are not opposite halves the angle between them. So $\ell$ contains the bisector of $\angle EDF$, and $\ell'$ is perpendicular to it. If $t < 0$, the roles of the two axes change. Then $E$ and $F$ are on opposite sides of the $x$-axis and on the same side of the $y$-axis, the sum of the unit vectors is $(2x, 0)/s$, and $\ell'$ contains the bisector.
:::

The line perpendicular to the bisector of an angle at its vertex is the outer bisector of the angle. Now we can say what the altitudes do in the orthic triangle.

::: theorem thm:cyq-orthic-incentre (The incentre of the orthic triangle) {lean="none: Mathlib has the incentre but not the orthic triangle"}
Let $ABC$ be a triangle with the orthocentre $H$ and the orthic triangle $DEF$.

(a) If the three angles of $ABC$ are acute, then $H$ is the incentre of $DEF$.

(b) If the angle at $A$ is obtuse, then $A$ is the incentre of $DEF$. The point $H$ is the common point of the bisector of $\angle EDF$ and of the outer bisectors of the angles of $DEF$ at $E$ and $F$.
:::

::: figure fig:cyq-orthic {fig=g24-cyq-orthic width=0.95}
The orthic triangle $DEF$. (a) In an acute triangle the altitudes halve the angles of $DEF$. (b) With an obtuse angle at $A$, the lines $AD$, $AE$, $AF$ halve them, and $H$ lies outside $DEF$.
:::

::: proof
The triangle has no right angle, so the orthic triangle exists. Equation (2) reads $\measuredangle(DE, AD) \equiv \measuredangle(AD, DF)$, because the line $DH$ is the line $AD$. The lines $AD$ and $BC$ are perpendicular at $D$, and $E$ and $F$ are on neither of them: for instance, $E$ on $BC$ would give $E = C$, and $E$ on $AD$ would give $E = A$. So @lem:cyq-bisector applies at $D$. In the same way it applies at $E$ with the lines $BE$ and $CA$, and at $F$ with the lines $CF$ and $AB$. We find the positions of the feet, and then we read off which line is the bisector.

*Positions.* By @lem:dan-foot (a), if the angles at $B$ and $C$ are acute, then $D$ is between $B$ and $C$. By @lem:dan-foot (b) for the foot $E$ on the line $CA$, if the angle at $A$ is obtuse, then $A$ is between $C$ and $E$.

*(a)* All three feet lie inside the sides. So $E$ and $F$ are on the side of $BC$ where $A$ is, since the segments $AE$ and $AF$ do not meet the line $BC$. By @lem:cyq-bisector the line $AD$ contains the bisector of $\angle EDF$. In the same way $BE$ contains the bisector of $\angle FED$ and $CF$ the bisector of $\angle DFE$. The bisectors of $DEF$ meet at its incentre (@thm:ctr-incentre), so the incentre is on the lines $AD$ and $BE$. These two lines meet only at $H$, so $H$ is the incentre.

*(b)* Now $D$ is between $B$ and $C$, $A$ is between $C$ and $E$, and in the same way $A$ is between $B$ and $F$. At $D$: the points $E$ and $F$ are on the rays $CA$ and $BA$ beyond $A$, so on the side of $BC$ where $A$ is. So $AD$ contains the bisector of $\angle EDF$, and $H$ is on it. At $E$: the point $F$ is on the other side of the line $CA$ from $B$, because the segment $BF$ contains the point $A$ of that line. The point $D$ is on the side of $B$, because the segment $BD$ is part of $BC$ and does not contain $C$. So $D$ and $F$ are on opposite sides of $CA$, and $CA$ contains the bisector of $\angle FED$, while $BE$ is the outer bisector. In the same way, at $F$ the line $AB$ contains the bisector and $CF$ is the outer bisector. The bisectors $AD$, $CA$, $AB$ of $DEF$ meet at $A$, so $A$ is the incentre. The point $H$ is on $AD$, $BE$ and $CF$, which proves the last claim.
:::

An obtuse angle at $B$ or at $C$ is the same with other names: the obtuse vertex is the incentre of $DEF$. Note how the proof is built. The angle chase (2) covers every triangle at once. The positions are needed only at the end, to turn the directed equation into a statement about ordinary angles, and there the acute and the obtuse triangle differ.

::: check chk:cyq-altitudes
1. Which of the six circles of @prop:cyq-six-circles pass through the foot $E$?
2. The triangle $ABC$ is acute and $\angle A = 50^\circ$. Find $\angle BHC$ and $\angle BH_aC$.
3. Where does the proof of @ex:dan-reflected-orthocentre use that $H$ is not on the line $BC$?
4. In the acute triangle with $\angle A = 50^\circ$, $\angle B = 60^\circ$, $\angle C = 70^\circ$, use (1) to find the angle $\angle AFE$. Which fact of position do you need?
:::
