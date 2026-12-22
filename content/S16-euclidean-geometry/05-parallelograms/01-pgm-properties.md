---
title: The properties of a parallelogram
---

A quadrilateral $ABCD$ has four vertices $A$, $B$, $C$ and $D$, no three of them on one line, and four sides $AB$, $BC$, $CD$ and $DA$. The order of the letters matters: $A$ and $C$ are opposite vertices, and the sides $AB$ and $CD$ are opposite sides. The segments $AC$ and $BD$ are its diagonals. As in S7, Chapter 3, a parallelogram is a quadrilateral with two pairs of parallel sides. So $ABCD$ is a parallelogram when $AB \parallel DC$ and $AD \parallel BC$. Here we say that two segments are parallel when the lines through them are parallel.

S7 measured the sides and angles of parallelograms and found that opposite sides are equal and opposite angles are equal. It gave a reason too: cut the parallelogram along a diagonal, and turn one half round onto the other. In this section we prove these facts from the axioms, and one more fact about the diagonals.

## The diagonals cross

In every drawing of a parallelogram the two diagonals cross. A proof needs this fact, because it needs the vertices $B$ and $D$ on opposite sides of the line $AC$. Only then are the angles at $A$ and $C$ in @fig:pgm-properties a pair of alternate angles. We prove the fact for every convex quadrilateral. Recall from @def:pll-convex that a polygon is convex when, for each side, all the other vertices lie on one side of the line through that side. None of them lies on that line.

::: lemma lem:pgm-convex (A parallelogram is convex)
Every parallelogram is a convex polygon.
:::

::: proof
Let $ABCD$ be a parallelogram. Take the side $AB$. The line $DC$ is parallel to the line $AB$, so the segment $CD$ does not meet the line $AB$. By Axiom 3 (b), @def:prf-axiom-plane, $C$ and $D$ are on the same side of the line $AB$. The same argument works for each of the other three sides, because each side is parallel to the opposite side.
:::

::: lemma lem:pgm-diagonals (The diagonals of a convex quadrilateral cross)
Let $ABCD$ be a convex quadrilateral. Then $B$ and $D$ are on opposite sides of the line $AC$, and $A$ and $C$ are on opposite sides of the line $BD$. So the diagonals $AC$ and $BD$ meet at a point $O$ that is between $A$ and $C$ and between $B$ and $D$.
:::

::: proof
First, $D$ is not on the line $AC$. If it were, then $A$ would be on the line $CD$, but convexity puts $A$ on one side of the line $CD$. In the same way $B$ is not on the line $AC$.

Suppose that $B$ and $D$ are on the same side of the line $AC$. By convexity, $B$ is on the side of the line $AD$ where $C$ is. So $B$ is in the interior of the angle $\angle CAD$ (@def:prf-angle). Also by convexity, $C$ is on the side of the line $AB$ where $D$ is, and on the side of the line $AD$ where $B$ is. So $C$ is in the interior of the angle $\angle BAD$. Angle addition, @def:prf-axiom-protractor (c), now gives two equations:
$$ \angle CAD = \angle CAB + \angle BAD, \qquad \angle BAD = \angle BAC + \angle CAD. $$
Add them and cancel $\angle CAD + \angle BAD$. The result is $0 = 2 \angle BAC$. But the measure of an angle is more than $0$. This is a contradiction, so $B$ and $D$ are on opposite sides of the line $AC$. The same argument with the letters moved round, for the quadrilateral $BCDA$, shows that $A$ and $C$ are on opposite sides of the line $BD$.

By Axiom 3 (b) the segment $BD$ meets the line $AC$ at a point $O$, and the segment $AC$ meets the line $BD$ at a point $O'$. The lines $AC$ and $BD$ are different, so by @thm:prf-lines-meet-once they meet at one point only. Both $O$ and $O'$ are on both lines, so $O = O'$. This point is on both diagonals. It is not a vertex, since no vertex lies on the other diagonal's line.
:::

The lemma is false for a quadrilateral with a dent, as in @fig:pgm-diagonals (b). There the diagonal $AC$ lies outside the quadrilateral, and $B$ and $D$ are on the same side of the line $AC$. In the proof, the steps that fail are "$B$ is in the interior of $\angle CAD$" and "$C$ is in the interior of $\angle BAD$": both used convexity. Here $D$ is in the interior of $\angle BAC$ instead.

::: figure fig:pgm-diagonals {fig=s16-pgm-diagonals width=0.68}
(a) In a convex quadrilateral the diagonals cross at a point $O$ inside both. (b) In a quadrilateral with a dent at $D$, the diagonal $BD$ lies inside and the diagonal $AC$ (dashed) lies outside. The segments $AC$ and $BD$ do not meet.
:::

## Three properties

::: theorem thm:pgm-properties (Properties of a parallelogram)
Let $ABCD$ be a parallelogram whose diagonals meet at $O$. Then:

(a) the opposite sides are equal: $AB = CD$ and $BC = DA$;

(b) the opposite angles are equal: $\angle A = \angle C$ and $\angle B = \angle D$;

(c) the diagonals bisect each other: $AO = OC$ and $BO = OD$.
:::

::: figure fig:pgm-properties {fig=s16-pgm-properties width=0.83}
(a) The diagonal $AC$ cuts the parallelogram into two triangles, and the alternate angles at $A$ and $C$ are equal in pairs. (b) The triangles $AOB$ and $COD$ give the halves of the diagonals.
:::

::: proof
By @lem:pgm-convex and @lem:pgm-diagonals, $B$ and $D$ are on opposite sides of the line $AC$, and $A$ and $C$ are on opposite sides of the line $BD$. Look at @fig:pgm-properties (a).

| Statement | Reason |
| --- | --- |
| 1. $\angle BAC = \angle DCA$ | alternate angles of the transversal $AC$ of the parallel lines $AB$ and $DC$, @thm:pll-parallel-alternate |
| 2. $\angle BCA = \angle DAC$ | alternate angles of the transversal $AC$ of the parallel lines $BC$ and $AD$, @thm:pll-parallel-alternate |
| 3. $AC = CA$ | the same segment |
| 4. $\triangle ABC \cong \triangle CDA$ | ASA, @thm:cgr-asa, with 1, 3 and 2 |
| 5. $AB = CD$, $BC = DA$ and $\angle B = \angle D$ | corresponding parts of 4 |
| 6. $\angle A = \angle BAC + \angle CAD$ and $\angle C = \angle DCA + \angle ACB$ | $C$ is inside $\angle BAD$ and $A$ is inside $\angle BCD$, by convexity; angle addition, @def:prf-axiom-protractor |
| 7. $\angle A = \angle C$ | 6, with 1 and 2 |

This proves (a) and (b). For (c), look at @fig:pgm-properties (b).

| Statement | Reason |
| --- | --- |
| 8. $\angle OAB = \angle OCD$ | the same angles as in 1, since $O$ is on the ray $AC$ and on the ray $CA$ |
| 9. $\angle OBA = \angle ODC$ | alternate angles of the transversal $BD$ of the parallel lines $AB$ and $DC$, @thm:pll-parallel-alternate |
| 10. $\triangle OAB \cong \triangle OCD$ | ASA, with 8, $AB = CD$ from 5, and 9 |
| 11. $AO = CO$ and $BO = DO$ | corresponding parts of 10 |
:::

In row 9 the angles are alternate because $A$ and $C$ are on opposite sides of the line $BD$. This is where the second half of @lem:pgm-diagonals is used.

The co-interior angles of two parallel lines add up to $180^\circ$ (@thm:pll-parallel-alternate). The side $AB$ is a transversal of the parallel lines $AD$ and $BC$, and $C$ and $D$ are on the same side of it. So $\angle A + \angle B = 180^\circ$. In the same way each pair of neighbouring angles of a parallelogram adds up to $180^\circ$. So one angle decides all four.

::: example ex:pgm-numbers
In the parallelogram $PQRS$, $\angle P = 58^\circ$, $PQ = 9$, $QR = 5$, and the diagonals meet at $O$ with $PO = 6$ and $QO = 4$. Then $\angle R = 58^\circ$ and $\angle Q = \angle S = 180^\circ - 58^\circ = 122^\circ$. The sides are $RS = 9$ and $SP = 5$. The diagonals are $PR = 2 \cdot 6 = 12$ and $QS = 2 \cdot 4 = 8$. The diagonals are not equal, and they are not halves of each other. Nothing in the theorem says they are.
:::

## Parallel lines stay the same distance apart

Part (a) has a useful form for two parallel lines.

::: corollary cor:pgm-parallel-segments (Parallel segments between parallel lines)
Let $\ell$ and $m$ be parallel lines. If two parallel lines cut $\ell$ at $A$ and $B$, and $m$ at $D$ and $C$, then $AD = BC$. In particular, all segments perpendicular to $\ell$ with one end on $\ell$ and the other on $m$ have the same length.
:::

::: proof
The quadrilateral $ABCD$ has $AB \parallel DC$, on $\ell$ and $m$, and $AD \parallel BC$. So it is a parallelogram, and @thm:pgm-properties (a) gives $AD = BC$. Two lines perpendicular to $\ell$ are parallel by @cor:pll-corresponding-parallel, so the second sentence is a case of the first.
:::

So the length of a perpendicular segment between $\ell$ and $m$ does not depend on where we draw it. We call it the distance between the parallel lines. Rails, the lines of a writing book and the two edges of a ruler are parallel lines, and the corollary says that a gap measured at one place is the same gap at every place.

::: check chk:pgm-properties
1. In the parallelogram $ABCD$, $\angle B = 107^\circ$. Find the other three angles.
2. The diagonals of a parallelogram are 10 and 14. How long are the four halves of the diagonals?
3. In the proof of @thm:pgm-properties, which row uses Axiom 6?
:::
