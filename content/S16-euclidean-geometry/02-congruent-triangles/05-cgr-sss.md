---
title: The test SSS
---

Now we come to the question of the rods. Three rods fix the three sides of a triangle. Do the three sides also fix the angles?

::: theorem thm:cgr-sss (SSS)
Let $ABC$ and $DEF$ be triangles with
$$ AB = DE, \qquad BC = EF, \qquad CA = FD. $$
Then $\triangle ABC \cong \triangle DEF$.
:::

This time no angle is given, so we cannot use SAS or ASA at once. The idea is to build a copy of $DEF$ on the side $AB$, as in @fig:cgr-sss, on the other side of the line $AB$ from $C$. Then the copy and $ABC$ make two isosceles triangles, and the base angles theorem gives the angle that SAS needs.

::: figure fig:cgr-sss {fig=s16-cgr-sss width=1.0}
The proof of SSS. The triangle $ABG$ is a copy of $DEF$ on the other side of the line $AB$, so $AG = AC$ and $BG = BC$. The segment $CG$ crosses the line $AB$ at $H$. (a) $H$ lies between $A$ and $B$. (b) $H$ is $A$. (c) $H$ lies beyond $A$.
:::

::: proof
**Step 1: the copy.** Take the side of the line $AB$ that does not contain $C$. By the protractor axiom, @def:prf-axiom-protractor, there is a ray from $A$ on this side that makes the angle $\angle EDF$ with the ray $AB$. By the ruler axiom, @def:prf-axiom-ruler, it has a point $G$ with $AG = DF$. Now $AB = DE$, $\angle BAG = \angle EDF$ and $AG = DF$, so SAS gives $\triangle ABG \cong \triangle DEF$. In particular $BG = EF$. With the data, this gives
$$ AG = DF = AC \qquad \text{and} \qquad BG = EF = BC. $$

**Step 2: the point $H$.** The points $C$ and $G$ lie on opposite sides of the line $AB$, so by plane separation, @def:prf-axiom-plane, the segment $CG$ crosses this line at a point $H$. We prove that $\angle ACB = \angle AGB$. There are five cases: $H$ is between $A$ and $B$; $H$ is $A$; $H$ lies beyond $A$; $H$ is $B$; $H$ lies beyond $B$. The last two are the second and the third with the letters $A$ and $B$ swapped. @fig:cgr-sss shows the first three.

**Case (a): $H$ between $A$ and $B$.** The triangle $ACG$ has $AC = AG$, so its base angles are equal: $\angle ACG = \angle AGC$, by @thm:cgr-base-angles. In the same way the triangle $BCG$ gives $\angle BCG = \angle BGC$. The point $H$ lies inside the angle $\angle ACB$, and also inside $\angle AGB$. So by the angle addition of the protractor axiom,
$$ \angle ACB = \angle ACG + \angle GCB = \angle AGC + \angle CGB = \angle AGB. $$

**Case (b): $H$ is $A$.** Then $C$, $A$ and $G$ lie on one line, and $A$ lies on the segment $CG$. The triangle $BCG$ has $BC = BG$, so its base angles are equal. The angle $\angle BCG$ is the angle $\angle BCA$, and $\angle BGC$ is $\angle BGA$, so $\angle ACB = \angle AGB$.

**Case (c): $H$ beyond $A$.** Now $A$ lies between $H$ and $B$, and $A$ lies inside the angle $\angle BCG$ and inside $\angle BGC$. The two isosceles triangles give $\angle BCG = \angle BGC$ and $\angle ACG = \angle AGC$, as in case (a). This time we subtract:
$$ \angle ACB = \angle BCG - \angle ACG = \angle BGC - \angle AGC = \angle AGB. $$

**Step 3: the end.** In each case $CA = GA$, $\angle ACB = \angle AGB$ and $CB = GB$. So SAS gives $\triangle CAB \cong \triangle GAB$, that is $\triangle ABC \cong \triangle ABG$. With $\triangle ABG \cong \triangle DEF$ from Step 1 and rule 3 of @rem:cgr-rules, we get $\triangle ABC \cong \triangle DEF$.
:::

This answers the opening question of the chapter. The lengths of three rods decide all six parts of the triangle, its angles too. So a triangle of rods cannot change its shape without a change in the length of a rod. Four rods do not decide a quadrilateral: a square and a rhombus can have the same four sides, as @fig:cgr-opening shows.

SSS gives a second look at an isosceles triangle. The segment from the apex to the midpoint of the base cuts it into two congruent halves.

::: corollary cor:cgr-isosceles-half (The line from the apex to the midpoint of the base)
Let $ABC$ be a triangle with $AB = AC$, and let $M$ be the midpoint of $BC$. Then $AM$ bisects the angle $\angle BAC$, and $AM$ is perpendicular to $BC$.
:::

::: proof
| Statement | Reason |
| --- | --- |
| 1. $AB = AC$ | given |
| 2. $BM = CM$ | $M$ is the midpoint of $BC$ |
| 3. $AM = AM$ | the same segment |
| 4. $\triangle ABM \cong \triangle ACM$ | SSS, @thm:cgr-sss, with 1, 2 and 3 |
| 5. $\angle BAM = \angle CAM$ | corresponding parts of 4 |
| 6. $\angle AMB = \angle AMC$ | corresponding parts of 4 |
| 7. $\angle AMB + \angle AMC = 180^\circ$ | $B$, $M$, $C$ on a line: a linear pair, @def:prf-axiom-protractor |
| 8. $\angle AMB = \angle AMC = 90^\circ$ | 6 and 7 |

Row 5 says that $AM$ bisects $\angle BAC$, and row 8 says that $AM$ is perpendicular to $BC$.
:::

::: check chk:cgr-sss
1. The triangles $ABC$ and $XYZ$ have $AB = YZ$, $BC = ZX$ and $CA = XY$. Write the congruence that SSS gives.
2. In the proof of SSS, why do we build the copy on the other side of the line $AB$ from $C$?
3. A quadrilateral frame of four rods has a fifth rod along one diagonal. Is the frame rigid? Use SSS.
:::
