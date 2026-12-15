---
title: The inscribed angle theorem
---

Two points $A$ and $B$ of a circle cut it into two parts, one on each side of the line $AB$. To speak about angles on the circle, we name these parts and give them a measure.

::: definition def:cir-arc (Arc and its measure)
Let $A$ and $B$ be two points of a circle with centre $O$. The points $A$ and $B$, together with the points of the circle on one side of the line $AB$, form an **arc** $AB$. The points on the other side give the second arc $AB$.

If $AB$ is a diameter, both arcs are semicircles, and the measure of each is $180^\circ$. Otherwise the arc on the side of $AB$ away from $O$ is the minor arc, with measure $\angle AOB$, and the arc on the side of $O$ is the major arc, with measure $360^\circ - \angle AOB$.
:::

To say which of the two arcs we mean, we name a point on it: the arc $ACB$ is the arc $AB$ that contains $C$. The two arcs $AB$ have measures that add up to $360^\circ$, as the angles around a point do.

::: definition def:cir-inscribed-angle (Inscribed angle)
Let $A$, $B$ and $C$ be three points of a circle. The angle $\angle ACB$ is an **inscribed angle**. It stands on the arc $AB$ that does not contain $C$.
:::

The central angle $\angle AOB$ and the inscribed angle $\angle ACB$ look at the same chord $AB$, one from the centre and one from the circle. The theorem says how they are related.

::: theorem thm:cir-inscribed (The inscribed angle theorem)
Let $A$, $B$ and $C$ be three points of a circle with centre $O$, and suppose that $O$ is not on the line $AB$.

(a) If $C$ and $O$ are on the same side of the line $AB$, then $\angle ACB = \tfrac{1}{2} \angle AOB$.

(b) If $C$ and $O$ are on opposite sides of the line $AB$, then $\angle ACB = 180^\circ - \tfrac{1}{2} \angle AOB$.

In both cases, an inscribed angle is half the measure of the arc on which it stands.
:::

The last sentence follows from (a) and (b). In (a) the angle stands on the arc on the side away from $O$, the minor arc, with measure $\angle AOB$. In (b) it stands on the major arc, with measure $360^\circ - \angle AOB$, and half of this is $180^\circ - \tfrac{1}{2}\angle AOB$.

## The proof

Let $D$ be the second end of the diameter through $C$, so that $O$ is the midpoint of $CD$. We prove (a) in three cases: the centre is on an arm of the angle $\angle ACB$, inside the angle, or outside it (@fig:cir-inscribed).

::: figure fig:cir-inscribed {fig=s16-cir-inscribed width=1.0}
The three cases of the inscribed angle theorem. (a) The centre $O$ is on the arm $CB$, and $\angle AOB$ is an exterior angle of the isosceles triangle $OAC$. (b) The centre is inside the angle $\angle ACB$; the three isosceles triangles have base angles $x$, $y$ and $z$. (c) The centre is outside the angle; $D$ is the second end of the diameter through $C$.
:::

*Case 1: the centre is on an arm.* Say $O$ is on the ray $CB$. The line $CB$ meets the circle only at $C$ and $B$, by @cor:cir-line-twice, so $B = D$ and $O$ is between $C$ and $B$. The triangle $OAC$ has $OA = OC$, so $\angle OAC = \angle OCA$ by @thm:cgr-base-angles; call this angle $x$. The angle $\angle AOB$ is an exterior angle of the triangle $OAC$ at $O$, so by @cor:pll-exterior-angle, $\angle AOB = x + x = 2x$. As $\angle ACB = \angle ACO = x$, we get $\angle ACB = \tfrac{1}{2}\angle AOB$.

Case 1 gives a fact that we use twice more. For each point $X$ of the circle other than $C$ and $D$,
$$\angle XCD = \tfrac{1}{2} \angle XOD. \qquad (*)$$

*Case 2: the centre is inside the angle.* By the definition of the interior, $O$ is on the side of $CA$ where $B$ is, and on the side of $CB$ where $A$ is. By the hypothesis of (a), $O$ is also on the side of $AB$ where $C$ is. So $O$ is inside each of the three angles of the triangle $ABC$, and Axiom 4 (c) splits each of them in two. The triangles $OBC$, $OCA$ and $OAB$ are isosceles; let their base angles be $x$, $y$ and $z$, as in @fig:cir-inscribed (b). Then
$$\angle A = y + z, \qquad \angle B = z + x, \qquad \angle C = x + y.$$
The angle sum of $ABC$ is $180^\circ$ (@thm:pll-angle-sum), so $2x + 2y + 2z = 180^\circ$ and $x + y = 90^\circ - z$. The angle sum of $OAB$ gives $\angle AOB = 180^\circ - 2z$. So
$$\angle ACB = x + y = 90^\circ - z = \tfrac{1}{2}\angle AOB.$$

*Case 3: the centre is outside the angle.* First, $A$ and $B$ are on the same side of the line $CD$. Suppose not. Then the segment $AB$ meets the line $CD$ at a point $Y$. By @lem:cir-inside, $Y$ is inside the circle, because it is between $A$ and $B$, and then $Y$ is between $C$ and $D$, again by @lem:cir-inside. So $Y$ is on the ray $CO$. But $Y$ is between $A$ and $B$, so by @lem:prf-ray-one-side it is inside the angle $\angle ACB$, and so is every point of the ray $CY$ other than $C$, the point $O$ among them. This contradicts the case.

The angles $\angle ACD$ and $\angle BCD$ are not equal, since otherwise the rays $CA$ and $CB$ would be the same ray (Axiom 4 (b)). Name the points so that $\angle BCD < \angle ACD$, as in @fig:cir-inscribed (c). The rays $CA$ and $CB$ are on the same side of the line $CD$, so by the protractor axiom the ray $CB$ is inside the angle $\angle ACD$, and
$$\angle ACB = \angle ACD - \angle BCD = \tfrac{1}{2}\angle AOD - \tfrac{1}{2}\angle BOD,$$
by $(*)$. In the same way, $\angle BOD < \angle AOD$ and $A$ and $B$ are on the same side of the line $OD$, which is the line $CD$. So the ray $OB$ is inside $\angle AOD$, and $\angle AOD - \angle BOD = \angle AOB$. This gives $\angle ACB = \tfrac{1}{2}\angle AOB$, and (a) is proved.

*Part (b).* Now $C$ and $O$ are on opposite sides of the line $AB$, as in @fig:cir-far-side. The segment $CO$ meets the line $AB$ at a point $X$, by Axiom 3. As $X$ is between $C$ and $O$, we have $OX < OC = r$, so $X$ is inside the circle, and by @lem:cir-inside it is between $A$ and $B$. So $X$ is inside the angle $\angle ACB$ and inside the angle $\angle AOB$. The point $D$ is on the ray $CX$, which is the ray $CO$, so $D$ is inside $\angle ACB$ too, and by $(*)$
$$\angle ACB = \angle ACD + \angle DCB = \tfrac{1}{2}\angle AOD + \tfrac{1}{2}\angle DOB.$$
The ray $OD$ is opposite to the ray $OC$, and $X$ is on $OC$. So $\angle AOD$ and $\angle AOX$ form a linear pair, and so do $\angle DOB$ and $\angle XOB$. Hence
$$\angle AOD + \angle DOB = (180^\circ - \angle AOX) + (180^\circ - \angle XOB) = 360^\circ - \angle AOB,$$
and $\angle ACB = 180^\circ - \tfrac{1}{2}\angle AOB$.

::: figure fig:cir-far-side {fig=s16-cir-far-side width=0.42}
Part (b): $C$ and $O$ are on opposite sides of $AB$. The segment $CO$ crosses $AB$ at $X$, and $\angle ACB = \tfrac{1}{2}\angle AOD + \tfrac{1}{2}\angle DOB$.
:::

::: pitfall pit:cir-one-case (A proof for one picture)
Many books prove the inscribed angle theorem with the picture of Case 2 and stop there. The isosceles triangles of Case 2 do not work in Case 3: the centre is not inside the triangle $ABC$, and the angles of the triangle are not sums of the base angles. A proof drawn from one picture covers only the positions of that picture. Before you finish a proof, ask whether the points can lie in another order, as in @pit:cgr-all-isosceles.
:::

## Two corollaries

When $O$ is on the line $AB$, the chord $AB$ is a diameter, and the theorem does not apply. This case has its own result. Euclid has it as Book III, Proposition 31, and it is often called the theorem of Thales.

::: corollary cor:cir-semicircle (The angle in a semicircle)
(a) If $AB$ is a diameter of a circle and $C$ is another point of the circle, then $\angle ACB = 90^\circ$.

(b) Conversely, if $\angle ACB = 90^\circ$, then $C$ is on the circle with diameter $AB$.
:::

@fig:cir-same-arc (b) shows part (a), and @fig:cir-same-arc (a) shows the next corollary.

::: figure fig:cir-same-arc {fig=s16-cir-same-arc width=0.85}
(a) The angles at $C$ and $D$ stand on the same arc $AB$, so they are equal. (b) The angle in a semicircle: $AB$ is a diameter, and $\angle ACB = 90^\circ$.
:::

::: proof
(a) The centre $O$ is the midpoint of $AB$, so it is inside the angle $\angle ACB$, and $\angle ACB = \angle ACO + \angle OCB$ (@fig:cir-same-arc (b)). The triangles $OAC$ and $OBC$ are isosceles, so $\angle ACO = \angle A$ and $\angle OCB = \angle B$. So $\angle ACB = \angle A + \angle B$. With the angle sum $\angle A + \angle B + \angle ACB = 180^\circ$, this gives $2\angle ACB = 180^\circ$.

(b) Let $M$ be the midpoint of $AB$. By the ruler axiom there is a point $E$ on the ray opposite to $MC$ with $ME = MC$. The diagonals $AB$ and $CE$ of the quadrilateral $ACBE$ bisect each other at $M$, so it is a parallelogram by @thm:pgm-tests (c). A parallelogram with one right angle has four right angles, by @thm:pgm-properties, so $ACBE$ is a rectangle. By @thm:pgm-rectangle-rhombus (a) its diagonals are equal, $CE = AB$. So $MC = \tfrac{1}{2}CE = \tfrac{1}{2}AB = MA$, and $C$ is on the circle with centre $M$ and radius $MA$.
:::

Part (b) says that the midpoint of the hypotenuse of a right triangle is equally far from the three vertices. A carpenter tests a semicircular cut with a set square. The corner of the square goes into the cut, with its two arms through the two ends of the cut. By part (b), the corner is then on the circle that has the two ends as a diameter. If the corner touches the curve at each place, the cut is a true semicircle.

::: corollary cor:cir-same-arc (Angles on the same arc)
Let $A$, $B$, $C$ and $D$ be four points of a circle, with $C$ and $D$ on the same side of the line $AB$. Then $\angle ACB = \angle ADB$.
:::

::: proof
If $AB$ is a diameter, both angles are $90^\circ$, by @cor:cir-semicircle. Otherwise, if $C$ and $D$ are on the side of $O$, both angles are $\tfrac{1}{2}\angle AOB$, by @thm:cir-inscribed (a). If they are on the other side, both are $180^\circ - \tfrac{1}{2}\angle AOB$, by @thm:cir-inscribed (b).
:::

This answers the opening question. In @fig:cir-opening the points $C_1$, $C_2$ and $C_3$ are on one side of $AB$, so they see it at the same angle. The point $D$ is on the other side, and its angle is $180^\circ$ minus theirs.

::: example ex:cir-angles (Finding angles)
In a circle with centre $O$, the chord $AB$ has $\angle AOB = 100^\circ$. A point $C$ on the major arc gives $\angle ACB = 50^\circ$, and a point $D$ on the minor arc gives $\angle ADB = 180^\circ - 50^\circ = 130^\circ$. In the other direction: if an inscribed angle on the minor arc of a chord $PQ$ is $35^\circ$, then the central angle of $PQ$ is $70^\circ$.
:::

::: check chk:cir-inscribed
1. The chord $AB$ has the central angle $\angle AOB = 140^\circ$. Find $\angle ACB$ when $C$ is on the major arc, and when $C$ is on the minor arc.
2. $AB$ is a diameter, $C$ is on the circle, and $\angle CAB = 34^\circ$. Find $\angle ABC$.
3. In Case 3 of the proof, why can we not use the three isosceles triangles of Case 2?
:::
