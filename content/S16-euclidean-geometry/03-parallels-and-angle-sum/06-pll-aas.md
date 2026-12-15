---
title: The test AAS, and a test that fails
---

Chapter 2 gave three tests for congruent triangles: SAS (@def:cgr-axiom-sas), ASA (@thm:cgr-asa) and SSS (@thm:cgr-sss). In ASA the given side lies between the two given angles. What if it does not?

::: theorem thm:pll-aas (The test AAS)
Let $ABC$ and $DEF$ be triangles with $\angle A = \angle D$, $\angle B = \angle E$ and $BC = EF$. Then $\triangle ABC \cong \triangle DEF$.
:::

::: proof
| Statement | Reason |
| --- | --- |
| 1. $\angle A = \angle D$ and $\angle B = \angle E$ | given |
| 2. $\angle C = \angle F$ | 1 and @cor:pll-angle-facts (c) |
| 3. $BC = EF$ | given |
| 4. $\triangle ABC \cong \triangle DEF$ | $\angle B = \angle E$, $BC = EF$, $\angle C = \angle F$, and ASA, @thm:cgr-asa |
:::

The side $BC$ lies between the angles at $B$ and $C$, so once we know the third angles, ASA applies. The order of the vertices matters as always: the equal side $BC$ is opposite the angle $A$, and $EF$ is opposite the matching angle $D$.

The proof uses the angle sum, and so Axiom 6. AAS is also true in neutral geometry, but the proof must then avoid the angle sum. @exr:pll-aas-neutral gives one with the exterior angle inequality.

::: example ex:pll-equal-altitudes
In an isosceles triangle $ABC$ with $AB = AC$, the perpendicular from $B$ to the line $AC$ meets it at $D$, and the perpendicular from $C$ to the line $AB$ meets it at $E$. We prove that $BD = CE$, when $D$ and $E$ lie on the sides. Compare the triangles $BDC$ and $CEB$. They have the right angles $\angle BDC = \angle CEB$. Their angles $\angle DCB$ and $\angle EBC$ are the base angles of the isosceles triangle, which are equal by @thm:cgr-base-angles. The side $BC$ is common, and it is opposite the right angle in both. By AAS with the matching $B \leftrightarrow C$, $D \leftrightarrow E$, $C \leftrightarrow B$, we get $\triangle BDC \cong \triangle CEB$, so $BD = CE$.
:::

::: example ex:pll-aas-bridge
Two parallel lines $\ell$ and $m$ are cut by two segments $AC$ and $BD$ with $A$, $B$ on $\ell$ and $C$, $D$ on $m$. The segments cross at $M$, and $AB = CD$. We prove that $M$ is the midpoint of both segments. By @thm:pll-parallel-alternate, $\angle BAM = \angle DCM$, alternate angles of the transversal $AC$. By @thm:prf-vertical-angles, $\angle AMB = \angle CMD$. The given sides $AB$ and $CD$ are opposite these vertically opposite angles. By AAS, $\triangle AMB \cong \triangle CMD$, so $AM = CM$ and $BM = DM$.
:::

Now the test that fails. Two sides and an angle that is not between them do not fix a triangle.

::: pitfall pit:pll-ssa (SSA is not a test)
Let two triangles have two sides equal and an angle equal, where the angle is not between the two sides. They need not be congruent. In @fig:pll-ssa, the triangles $ABC$ and $ABC'$ have the common side $AB$, the common angle at $A$, and $BC = BC'$. But $AC \ne AC'$, so they are not congruent. The circle about $B$ meets the ray from $A$ twice, and each point gives a triangle. A proof that writes "SSA" as a reason is wrong. Chapter 4 shows that the test does work when the given angle is a right angle.
:::

::: figure fig:pll-ssa {fig=s16-pll-ssa width=0.57}
The triangles $ABC$ and $ABC'$ have the same side $AB$, the same angle at $A$ and $BC = BC'$, but they are not congruent.
:::

There is no test AAA either. Two triangles with the same three angles can have different sizes, as an enlargement of S12 shows. Such triangles are similar, and Chapter 6 proves the tests for similar triangles.

Here are the tests for congruent triangles so far.

| Test | Given | Status |
| --- | --- | --- |
| SAS | two sides and the angle between them | Axiom 5 |
| ASA | two angles and the side between them | @thm:cgr-asa |
| SSS | three sides | @thm:cgr-sss |
| AAS | two angles and a side not between them | @thm:pll-aas |
| SSA | two sides and an angle not between them | not a test |
| AAA | three angles | not a test |

::: check chk:pll-aas
1. Two triangles have $\angle A = \angle D = 40^\circ$, $\angle C = \angle F = 75^\circ$ and $AB = DE$. Are they congruent? By which test?
2. A triangle has $AB = 7$, $BC = 5$ and $\angle A = 30^\circ$. Does this data fix the triangle? Use @fig:pll-ssa.
3. Why is AAA not a test for congruent triangles?
:::
