---
title: Tangents
---

By @cor:cir-line-twice, a line meets a circle at two points, at one point, or at none. The three cases have names.

::: definition def:cir-tangent (Secant and tangent)
A line that meets a circle at two points is a **secant** of the circle. A line that meets a circle at exactly one point is a **tangent to a circle**. The common point is the point of contact, and we say that the line touches the circle there.
:::

A wheel on a flat road shows a tangent: the road touches the wheel at one point, directly below the axle. The road is perpendicular to the spoke that points down. The first theorem says that this always happens.

::: theorem thm:cir-tangent-radius (A tangent is perpendicular to the radius)
Let $P$ be a point of a circle with centre $O$, and let $\ell$ be a line through $P$.

(a) If $\ell \perp OP$, then $\ell$ is a tangent to the circle at $P$.

(b) If $\ell$ is a tangent to the circle at $P$, then $\ell \perp OP$.
:::

@fig:cir-tangent shows the two parts of the theorem.

::: figure fig:cir-tangent {fig=s16-cir-tangent width=0.85}
(a) The line $\ell$ is perpendicular to $OP$. Each other point $Q$ of $\ell$ has $OQ > OP$, so it is outside the circle. (b) The line $\ell$ is not perpendicular to $OP$. The point $Q$ with $FQ = FP$ is a second point of $\ell$ on the circle.
:::

::: proof
(a) Here $P$ is the foot of the perpendicular from $O$ to $\ell$ (@fig:cir-tangent (a)). For each point $Q \ne P$ of $\ell$, @thm:iso-shortest gives $OQ > OP = r$. So $Q$ is outside the circle, and $\ell$ meets the circle only at $P$.

(b) We prove the contrapositive: if $\ell$ is not perpendicular to $OP$, then $\ell$ meets the circle at a second point. If $\ell$ passes through $O$, then by the ruler axiom the ray opposite to $OP$ has a point $Q$ with $OQ = r$, and $Q$ is a second point of $\ell$ on the circle. If $\ell$ does not pass through $O$, let $F$ be the foot of the perpendicular from $O$ to $\ell$ (@fig:cir-tangent (b)). Then $F \ne P$, because $\ell$ is not perpendicular to $OP$. By the ruler axiom there is a point $Q$ of $\ell$ with $F$ between $P$ and $Q$ and $FQ = FP$. The triangles $OFP$ and $OFQ$ have the common side $OF$, right angles at $F$, and $FP = FQ$. By SAS they are congruent, so $OQ = OP = r$. So $Q \ne P$ is on the circle.
:::

By @thm:prf-perpendicular-unique there is exactly one line through $P$ perpendicular to $OP$, so a circle has exactly one tangent at each of its points. The proof of (a) also shows that every point of the tangent other than $P$ is outside the circle. The next remark says on which side of its tangent the circle lies.

::: remark rem:cir-one-side (A circle lies on one side of each tangent)
Let $\ell$ be the tangent at $P$. Each point $Q \ne P$ of the circle is on the same side of $\ell$ as the centre $O$. Indeed, each point $X \ne Q$ of the segment $OQ$ has $OX < OQ = r$, so it is inside the circle and not on $\ell$. The point $Q$ is not on $\ell$ either, since $Q \ne P$. So the segment $OQ$ does not meet $\ell$, and by Axiom 3 (b), $Q$ is on the side of $O$.
:::

## The distance from the centre

Whether a line is a secant or a tangent depends only on its distance from the centre (@def:iso-distance-to-line).

::: proposition prop:cir-line-distance (A line and a circle)
Let $d$ be the distance from the centre $O$ to a line $\ell$.

(a) If $d > r$, the line does not meet the circle.

(b) If $d = r$, the line is a tangent to the circle.

(c) If $d < r$, the line is a secant of the circle.
:::

::: proof
Let $F$ be the foot of the perpendicular from $O$ to $\ell$, so that $OF = d$. By @thm:iso-shortest, each point $Q$ of $\ell$ has $OQ \ge d$.

(a) Each point of $\ell$ is at least $d > r$ from $O$, so it is outside the circle.

(b) The point $F$ is on the circle, and $\ell \perp OF$. By @thm:cir-tangent-radius (a), $\ell$ is the tangent at $F$.

(c) Let $t = \sqrt{r^2 - d^2}$, a positive number. By the ruler axiom there are two points $Q_1$ and $Q_2$ of $\ell$ with $F$ between them and $FQ_1 = FQ_2 = t$. If $d = 0$, then $F = O$ and $OQ_1 = OQ_2 = t = r$. If $d > 0$, the triangle $OFQ_1$ has a right angle at $F$, and by the theorem of Pythagoras (Chapter 7), $OQ_1^2 = d^2 + t^2 = r^2$. In the same way $OQ_2 = r$. So $\ell$ meets the circle at the two points $Q_1$ and $Q_2$.
:::

A point $X$ inside the circle has distance less than $r$ from $O$, so each line through $X$ is at distance at most $OX < r$ from $O$. By (c), each line through a point inside a circle is a secant, and by @lem:cir-inside the point lies between the two points where the line meets the circle.

## Two tangents from a point

From a point $P$ outside a circle we can draw two tangents to the circle. That they exist follows from the circle axiom of Chapter 11. Here we prove what two such tangents have in common.

::: theorem thm:cir-equal-tangents (The two tangents from a point)
Let $P$ be a point outside a circle with centre $O$, and let two different tangents from $P$ touch the circle at $A$ and $B$. Then

(a) $PA = PB$;

(b) $\angle APO = \angle BPO$ and $\angle AOP = \angle BOP$;

(c) the line $PO$ is the perpendicular bisector of the chord $AB$.
:::

@fig:cir-equal-tangents shows the two tangents and the kite that they make with the radii.

::: figure fig:cir-equal-tangents {fig=s16-cir-equal-tangents width=0.6}
The tangents from $P$ touch the circle at $A$ and $B$. The right triangles $OAP$ and $OBP$ are congruent, so $PA = PB$, and $OAPB$ is a kite.
:::

::: proof
By @thm:cir-tangent-radius (b), $\angle OAP = \angle OBP = 90^\circ$ (@fig:cir-equal-tangents). The right triangles $OAP$ and $OBP$ have the common hypotenuse $OP$ and the equal legs $OA = OB = r$. By RHS (@thm:iso-rhs), $\triangle OAP \cong \triangle OBP$, with $O \to O$, $A \to B$, $P \to P$. The corresponding parts give (a) and (b). For (c), $P$ and $O$ are both equally far from $A$ and $B$, and $P \ne O$. By @thm:iso-perp-bisector both lie on the perpendicular bisector of $AB$, so the line $PO$ is this perpendicular bisector.
:::

The segments $PA$ and $PB$ are the tangent segments from $P$. So the theorem says: the two tangent segments from a point to a circle are equal.

::: example ex:cir-tangent-lengths (A circle touching three sides)
A triangle $ABC$ has $AB = 7$, $BC = 8$ and $CA = 9$, and a circle touches the three sides at points $D$ on $BC$, $E$ on $CA$ and $F$ on $AB$. Chapter 9 shows that such a circle exists. Let $x = AE = AF$, $y = BF = BD$ and $z = CD = CE$; the pairs are equal by @thm:cir-equal-tangents (a). Then $x + y = 7$, $y + z = 8$ and $z + x = 9$. Adding gives $2(x + y + z) = 24$, so $x + y + z = 12$. So $z = 12 - 7 = 5$, $x = 12 - 8 = 4$ and $y = 12 - 9 = 3$.
:::

::: pitfall pit:cir-touch-cross (Tangents to other curves)
For a circle, a line with one common point is the same as a line that touches the circle and does not cross it, by @rem:cir-one-side. For other curves the two ideas differ. The line $x = 1$ meets the parabola $y = x^2$ only at the point $(1, 1)$, but it crosses the parabola there, and it is not a tangent in the sense of S15. Do not use the definition by one common point for curves other than circles.
:::

::: check chk:cir-tangents
1. A tangent from $P$ touches a circle of radius 5 at $A$, and $PA = 12$. Find $PO$.
2. A circle has radius 4. How many points does it have in common with a line at distance 3 from its centre? At distance 4? At distance 5?
3. The tangents from $P$ touch a circle with centre $O$ at $A$ and $B$, and $\angle AOB = 130^\circ$. Find $\angle APB$.
:::
