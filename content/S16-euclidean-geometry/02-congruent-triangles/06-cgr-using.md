---
title: Using congruent triangles
---

We now have three tests: SAS, ASA and SSS. Most proofs in the next chapters use them in the same way. To prove that two segments or two angles are equal, find two triangles that contain them, show that the triangles are congruent, and read off the parts.

::: remark rem:cgr-method (A method for proofs with congruent triangles)
1. Find two triangles that contain the two parts you want to prove equal. Mark them on the figure.
2. Write the matching of the vertices. The two parts you want must be corresponding parts.
3. Find three pairs of equal parts that make SAS, ASA or SSS. Give a reason for each pair: given, a common side, vertically opposite angles, a fact proved before.
4. State the congruence, with the vertices in the matching order, and the test.
5. Read off the parts you want.
:::

A side that two triangles have in common is equal to itself. This simple fact gives one of the three pairs in many proofs, as in @cor:cgr-isosceles-half. The next two examples use the figures of @fig:cgr-examples.

::: figure fig:cgr-examples {fig=s16-cgr-examples width=0.83}
(a) A kite $ABCD$ with $AB = AD$ and $CB = CD$, and its diagonal $AC$. (b) A triangle $ABC$ with $AB = AC$, the points $D$ on $AB$ and $E$ on $AC$ with $AD = AE$, and the segments $BE$ and $CD$.
:::

::: example ex:cgr-kite
In @fig:cgr-examples (a), $AB = AD$ and $CB = CD$. Prove that $\angle ABC = \angle ADC$, and that the diagonal $AC$ bisects the angle $\angle BAD$.

The angles $\angle ABC$ and $\angle ADC$ lie in the triangles $ABC$ and $ADC$. The matching is $A \to A$, $B \to D$, $C \to C$, so that $B$ and $D$ correspond.

| Statement | Reason |
| --- | --- |
| 1. $AB = AD$ | given |
| 2. $BC = DC$ | given |
| 3. $CA = CA$ | the same segment |
| 4. $\triangle ABC \cong \triangle ADC$ | SSS, @thm:cgr-sss, with 1, 2 and 3 |
| 5. $\angle ABC = \angle ADC$ | corresponding parts of 4 |
| 6. $\angle BAC = \angle DAC$ | corresponding parts of 4 |

Row 6 says that $AC$ bisects $\angle BAD$. In the same way $\angle BCA = \angle DCA$, so $AC$ also bisects $\angle BCD$.
:::

A proof can also be written in sentences. It must give the same reasons, but it can join steps and leave out the numbers. The next example uses this form. The triangles in it overlap, which makes them harder to see.

::: example ex:cgr-overlap
In @fig:cgr-examples (b), $AB = AC$ and $AD = AE$. Prove that $BE = CD$.

The segment $BE$ is a side of the triangle $ABE$, and $CD$ is a side of the triangle $ACD$. These two triangles overlap, and they have the angle at $A$ in common. The matching is $A \to A$, $B \to C$, $E \to D$, so that $BE$ corresponds to $CD$.

Proof. In the triangles $ABE$ and $ACD$ we have $AB = AC$ and $AE = AD$, from the data. The angle $\angle BAE$ is the angle $\angle CAD$, because $E$ is on the ray $AC$ and $D$ is on the ray $AB$. This angle is included between the two pairs of sides. So by SAS, $\triangle ABE \cong \triangle ACD$, and the corresponding sides $BE$ and $CD$ are equal.
:::

## Two tests that fail

Two other sets of three parts come to mind: two sides and an angle that is not included (SSA), and three angles (AAA). Neither is a test.

::: pitfall pit:cgr-ssa (SSA is not a test)
Two sides and an angle that is not between them do not decide a triangle. In @fig:cgr-ssa the triangles $ABC$ and $ABC'$ have the side $AB$ in common, the angle at $A$ in common, and $BC = BC'$. But they are not congruent: the side $AC$ is longer than $AC'$. The circle about $B$ of radius $BC$ meets the ray from $A$ in two points, and each point gives a triangle. So you may not use "SSA" in a proof. Check that the angle is between the two sides before you use SAS.
:::

::: figure fig:cgr-ssa {fig=s16-cgr-ssa width=0.57}
The triangles $ABC$ and $ABC'$ agree in two sides and an angle that is not included, but they are not congruent.
:::

Three angles fail as well. Enlarge a triangle by the scale factor 2, as in S12, Chapter 6. The angles stay the same and the sides double, so the two triangles have equal angles and are not congruent. Equal angles give the same shape, and Chapter 6 proves that the shapes are similar. Chapter 3 proves the test AAS: two angles and a side that is not included. Chapter 4 proves the test RHS for right triangles: the hypotenuse and one other side. RHS is a case of SSA that does work, because the given angle is a right angle.

## A proof that rests on a picture

The tests are correct, and the steps of the next proof each use a correct test. Yet it proves a false statement. Find the error before you read the end of the pitfall.

::: pitfall pit:cgr-all-isosceles (Every triangle is isosceles)
Here is a "proof" that every triangle $ABC$ has $AB = AC$. Look at @fig:cgr-all-isosceles (a). Let the bisector of the angle $\angle A$ meet the perpendicular bisector of $BC$ at $P$. Here $D$ is the midpoint of $BC$, and $E$ and $F$ are the feet of the perpendiculars from $P$ to the lines $AB$ and $AC$.

1. The triangles $AEP$ and $AFP$ have $\angle EAP = \angle FAP$, right angles at $E$ and $F$, and the side $AP$ in common. By AAS (Chapter 3) they are congruent, so $AE = AF$ and $PE = PF$.
2. The triangles $PDB$ and $PDC$ have $DB = DC$, right angles at $D$, and the side $PD$ in common. By SAS they are congruent, so $PB = PC$.
3. The triangles $PEB$ and $PFC$ have right angles at $E$ and $F$, $PB = PC$ and $PE = PF$. By RHS (Chapter 4) they are congruent, so $EB = FC$.
4. So $AB = AE + EB = AF + FC = AC$.

The error is in the picture. When the figure is drawn exactly, as in @fig:cgr-all-isosceles (b), the point $P$ lies outside the triangle. One foot lies on its side, and the other lies on the extension of its side. Here $F$ is between $A$ and $C$, but $E$ is beyond $B$. So $AC = AF + FC$, while $AB = AE - EB$. Steps 1 to 3 are correct, and step 4 is false. If $AB \ne AC$, this always happens. The reason uses circles: $P$ lies on the circle through $A$, $B$ and $C$, and Chapter 8 gives the tools. A proof must not take from a figure which point lies between which. Each claim of betweenness needs a reason from the axioms.
:::

::: figure fig:cgr-all-isosceles {fig=s16-cgr-all-isosceles width=0.9}
The false proof that every triangle is isosceles. (a) The figure as it is usually drawn, with $P$ inside the triangle. (b) The same construction drawn exactly: $P$ is outside the triangle below $BC$, $F$ is on the side $AC$, and $E$ is on the line $AB$ beyond $B$.
:::

::: check chk:cgr-using
1. In @fig:cgr-examples (a), which test shows that $\triangle ABC \cong \triangle ADC$, and which pair of sides is common?
2. Two triangles have $PQ = XY$, $QR = YZ$ and $\angle P = \angle X$. Can you conclude that they are congruent?
3. In the false proof of @pit:cgr-all-isosceles, which step fails, and why?
:::
