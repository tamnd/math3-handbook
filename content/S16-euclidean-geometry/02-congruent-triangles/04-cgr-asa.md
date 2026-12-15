---
title: The test ASA
---

Two angles of a triangle have one side in common. In the triangle $ABC$ the angles at $A$ and at $B$ both have the side $AB$ as an arm. We call $AB$ the **included side** of the angles $\angle A$ and $\angle B$.

Suppose that you know one side of a triangle and the angles at its two ends. Draw the side, and draw the two angles at its ends on the same side of it. The two free arms cross at one point, the third corner. So again it seems that the data decide the triangle. This time we can prove it from SAS.

::: theorem thm:cgr-asa (ASA)
Let $ABC$ and $DEF$ be triangles with
$$ \angle A = \angle D, \qquad AB = DE, \qquad \angle B = \angle E. $$
Then $\triangle ABC \cong \triangle DEF$.
:::

The idea of the proof is in @fig:cgr-asa. We do not know that $AC = DF$, so we make a point $C'$ that has this property, and then we show that $C'$ is the point $F$.

::: figure fig:cgr-asa {fig=s16-cgr-asa width=0.87}
The proof of ASA. (a) The data: the side $AB$ and the angles at its ends. (b) The point $C'$ on the ray $DF$ with $DC' = AC$. The proof shows that $C'$ cannot lie away from $F$, as it does in the drawing: $C' = F$.
:::

::: proof
Look at @fig:cgr-asa.

| Statement | Reason |
| --- | --- |
| 1. There is a point $C'$ on the ray $DF$ with $DC' = AC$ | the ruler axiom, @def:prf-axiom-ruler |
| 2. $\angle EDC' = \angle EDF = \angle BAC$ | $C'$ is on the ray $DF$; given |
| 3. $DE = AB$ | given |
| 4. $\triangle ABC \cong \triangle DEC'$ | SAS, @def:cgr-axiom-sas, with 1, 2 and 3 |
| 5. $\angle DEC' = \angle ABC = \angle DEF$ | corresponding parts of 4; given |
| 6. $C'$ and $F$ lie on the same side of the line $DE$ | they lie on one ray from $D$; @def:prf-axiom-plane |
| 7. The rays $EC'$ and $EF$ are the same ray | 5 and 6: on one side of the line $DE$ only one ray from $E$ makes this angle with $ED$, @def:prf-axiom-protractor |
| 8. $C' = F$ | $C'$ and $F$ lie on the line $DF$ and on the line $EF$, which meet in one point only, @thm:prf-lines-meet-once |
| 9. $\triangle ABC \cong \triangle DEF$ | 4 and 8 |
:::

Row 6 needs a word. The segment $C'F$ lies on the line $DF$, and it does not contain $D$, because $C'$ and $F$ are on the same ray from $D$. The line $DF$ meets the line $DE$ only at $D$. So the segment $C'F$ does not cross the line $DE$, and by plane separation $C'$ and $F$ are on the same side of it. In row 8 the lines $DF$ and $EF$ are different lines, since $D$, $E$ and $F$ are the corners of a triangle.

So SAS, together with the axioms of Chapter 1, proves ASA. From now on we use ASA as freely as SAS.

::: example ex:cgr-river
A soldier stands at the point $S$ on the bank of a river, and wants to know the width $ST$ to a point $T$ on the far bank. He has no tools. He stands straight, with his eyes at the point $E$ above $S$, and he tilts his cap until the edge of its peak is on the line of sight to $T$. Then he turns round, keeps his head at the same tilt, and notes the point $U$ on his own bank on the line of sight past the edge of the peak. He paces the distance $SU$. This is the width of the river.

Why does it work? The ground is flat, and the soldier stands upright, so $\angle EST = \angle ESU = 90^\circ$. His tilt is the same, so $\angle SET = \angle SEU$. The side $ES$ is common, and it is the included side of the two angles at $E$ and at $S$. By ASA, $\triangle EST \cong \triangle ESU$, with $E \to E$, $S \to S$ and $T \to U$. So $ST = SU$.
:::

There is a fourth test, AAS, with two angles and a side that is not between them. It is true too, but its proof needs the angle sum of a triangle, and Chapter 3 proves it. For now, a side that is not included is not enough for us.

::: check chk:cgr-asa
1. In the triangle $KLM$, name the included side of the angles $\angle K$ and $\angle M$.
2. In the triangles $ABC$ and $PQR$ we know $\angle B = \angle Q$, $BC = QR$ and $\angle C = \angle R$. Write the congruence that ASA gives.
3. In the proof of ASA, why do we need $C'$ on the ray $DF$, and not anywhere on the line $DF$?
:::
