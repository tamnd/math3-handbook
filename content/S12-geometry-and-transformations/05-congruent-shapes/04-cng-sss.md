---
title: Three sides, and the tests that fail
---

A triangle of three rods keeps its shape, as the opening of this chapter showed. Three sides fix a triangle. Here we prove it, and we use it to explain the constructions of Chapter 3.

## Three sides

::: theorem thm:cng-sss (The SSS test)
Let $ABC$ and $DEF$ be triangles with
$$
AB = DE, \qquad BC = EF, \qquad CA = FD.
$$
Then $ABC \cong DEF$.
:::

The statement of @thm:cng-sss is the **SSS test**. Its proof uses @thm:cng-equidistant, so it comes after the isosceles triangle. @fig:cng-sss-proof shows the idea.

::: figure fig:cng-sss-proof {fig=s12-cng-sss-proof width=0.85}
(a) Two triangles with three pairs of equal sides. (b) After the moves, $A$ is on $D$ and $B$ is on $E$. If $C'$ were not $F$, the line $DE$ would be the perpendicular bisector of $C'F$, but the dashed bisector misses $D$ and $E$.
:::

::: proof
Do Steps 1 to 3 of the proof of @thm:cng-sas. They use only $AB = DE$. Now $A$ is on $D$, $B$ is on $E$, and $C$ is at a point $C'$ on the same side of the line $DE$ as $F$. Moves keep lengths, so
$$
DC' = AC = DF, \qquad EC' = BC = EF.
$$
Suppose that $C' \ne F$. Then $D$ is as far from $C'$ as from $F$, so $D$ is on the perpendicular bisector of $C'F$, by @thm:cng-equidistant. In the same way, $E$ is on it. Two different points fix one line, so the line $DE$ is the perpendicular bisector of $C'F$. But the segment $C'F$ crosses its perpendicular bisector at its midpoint, so $C'$ and $F$ are on opposite sides of the line $DE$. This is false, so $C' = F$. As in the proof of @thm:cng-sas, the moves take $ABC$ onto $DEF$.
:::

::: example ex:cng-rigid (Why a triangle frame keeps its shape)
In the opening of this chapter, a frame of three rods kept its shape, but a frame of four rods did not. Explain this with the SSS test.

Step 1. The rods fix the three sides of the triangle. Any shape that the frame can take has these three sides.

Step 2. By @thm:cng-sss, every such shape is congruent to the first one. So the angles cannot change, and the frame keeps its shape.

Step 3. Four sides do not fix a quadrilateral. The square and the pushed rhombus of the opening have the same four sides, but different angles. A fifth rod along a diagonal cuts the frame into two triangles, and each of them keeps its shape. So builders put diagonal braces in gates and in the frames of roofs.
:::

## Why the constructions work

Chapter 3 gave several constructions and promised proofs. The tests of this chapter give them.

The copy of an angle in @ex:ruc-copy-angle makes the triangles $OAB$ and $PA'B'$ with the same three sides. By @thm:cng-sss they are congruent, and by @prop:cng-parts the angle at $P$ equals the angle at $O$. This proves @prop:ruc-copy-angle.

The angle bisector in @ex:ruc-angle-bisector makes the triangles $OAC$ and $OBC$ with $OA = OB$, $AC = BC$ and the common side $OC$. By @thm:cng-sss, $OAC \cong OBC$, so the angles $AOC$ and $BOC$ are equal. The ray $OC$ halves the angle.

The perpendicular bisector in @ex:ruc-perp-bisector gives two points $P$ and $Q$, each as far from $A$ as from $B$. By @thm:cng-equidistant both are on the perpendicular bisector, so the line $PQ$ is the perpendicular bisector.

The method of @prop:mov-find-centre for the centre of a turn rests on @prop:ruc-equidistant. Now @thm:cng-equidistant proves that proposition, so the method is proved too.

## Tests that fail

Three parts of a triangle do not always fix it. @fig:cng-not-tests shows two cases.

::: figure fig:cng-not-tests {fig=s12-cng-not-tests width=0.9}
(a) Two triangles with the angles $40^\circ$, $60^\circ$ and $80^\circ$, but of different sizes. (b) The triangles $ABC$ and $ABC'$ have $AB = 6$, $\angle A = 30^\circ$ and $BC = BC' = 4$, but they are not congruent.
:::

Three equal angles do not give congruence. An enlarged copy of a triangle has the same angles, but longer sides. Chapter 6 studies such pairs, which have the same shape but not the same size.

Two sides and an angle that is not between them do not give congruence. In @fig:cng-not-tests (b), the circle about $B$ with the radius 4 cuts the arm of the angle at $A$ in two points. So two different triangles have the given parts. You saw this case in @fig:ruc-ssa.

Two angles and a side that is not between them do give congruence. By @thm:asum-triangle-sum of Chapter 2, the three angles of a triangle add to $180^\circ$. So if two angles of one triangle equal two angles of another, the third angles are equal too. Then the given side lies between two pairs of equal angles, and @thm:cng-asa applies. We call this the AAS test.

::: pitfall pit:cng-ssa (SSA is not a test)
A learner sees $AB = DE$, $BC = EF$ and $\angle A = \angle D$, and writes "the triangles are congruent by SAS". But the angle $A$ is not between the sides $AB$ and $BC$. The angle must be at the corner where the two given sides meet.
:::

The table sums up the tests.

| Given equal parts | Congruent? | Reason |
| --- | --- | --- |
| three sides (SSS) | yes | @thm:cng-sss |
| two sides and the angle between them (SAS) | yes | @thm:cng-sas |
| a side and the angles at its ends (ASA) | yes | @thm:cng-asa |
| two angles and another side (AAS) | yes | the angle sum and ASA |
| three angles (AAA) | not always | @fig:cng-not-tests (a) |
| two sides and another angle (SSA) | not always | @fig:cng-not-tests (b) |

::: check chk:cng-sss
1. Two triangles have the sides 5, 6 and 7. Are they congruent? Which test applies?
2. In the triangles $ABC$ and $DEF$, $\angle A = \angle D = 50^\circ$, $\angle B = \angle E = 70^\circ$ and $BC = EF$. Are they congruent? Why?
3. Draw two triangles with the angles $90^\circ$, $45^\circ$ and $45^\circ$ that are not congruent.
:::
