---
title: The axiom SAS
---

Two sides of a triangle meet at a corner, and they make an angle there. In the triangle $ABC$ the sides $AB$ and $AC$ meet at $A$, and the angle $\angle BAC$ lies between them. We call it the **included angle** of the sides $AB$ and $AC$. The angle $\angle B$ is not included between $AB$ and $AC$: it lies at one end of $AB$ only.

Suppose that you know two sides of a triangle and the angle between them. Draw the angle, and mark the two lengths on its arms. The two marks are the other two corners, and the segment between them is the third side. So it seems that two sides and the included angle decide the triangle. Our first test says exactly this, and we take it as an axiom.

::: definition def:cgr-axiom-sas (Axiom 5: SAS)
Let $ABC$ and $DEF$ be triangles with
$$ AB = DE, \qquad \angle A = \angle D, \qquad AC = DF. $$
Then $\triangle ABC \cong \triangle DEF$.
:::

The name SAS lists the parts in their order around the triangle: a side, the angle at its end, and the next side. @fig:cgr-sas shows the marks.

::: figure fig:cgr-sas {fig=s16-cgr-sas width=0.83}
The data of SAS: $AB = DE$ (one tick), $AC = DF$ (two ticks), and the included angles at $A$ and $D$ are equal. The axiom says that the triangles are congruent, so also $BC = EF$, $\angle B = \angle E$ and $\angle C = \angle F$.
:::

## Why an axiom?

Euclid proved SAS. His proof, the fourth proposition of his first book, places the triangle $ABC$ on the triangle $DEF$, with $A$ on $D$ and $AB$ along $DE$, and then says that the rest must fit [@heath1908]. This method is called superposition. It moves a triangle and assumes that the triangle keeps its lengths and angles during the move. None of Euclid's postulates says that such moves exist, and none of our four axioms of Chapter 1 says so either.

In fact, Axioms 1 to 4 cannot prove SAS. The next remark gives a world where Axioms 1 to 4 hold and SAS fails. So we must add SAS, or an axiom about moves, to the list. Most modern systems, from Hilbert's [@hilbert1902] on, choose SAS or a part of it.

::: remark rem:cgr-taxicab
In the coordinate plane, measure the distance from $(x_1, y_1)$ to $(x_2, y_2)$ as $|x_1 - x_2| + |y_1 - y_2|$, the way a taxi drives on a grid of streets. Keep the lines and the usual angle measure. One can check that Axioms 1 to 4 still hold. Now take $A = (0, 0)$, $B = (2, 0)$, $C = (0, 2)$ and $D = (0, 0)$, $E = (1, 1)$, $F = (-1, 1)$. In taxi distance $AB = 2 = DE$ and $AC = 2 = DF$, and the angles at $A$ and $D$ are both right angles. But $BC = 2 + 2 = 4$, while $EF = 2 + 0 = 2$. So SAS fails in this world.
:::

## A first use of SAS

The axiom is a tool for proofs. Here is the first proof with it, in two columns as in @def:prf-two-column. Look at @fig:cgr-bisect.

::: figure fig:cgr-bisect {fig=s16-cgr-bisect width=0.45}
The segments $AB$ and $CD$ have the same midpoint $M$. The triangles $AMC$ and $BMD$ are congruent by SAS.
:::

::: example ex:cgr-bisect
Two segments $AB$ and $CD$ cross at a point $M$ that is the midpoint of both, as in @fig:cgr-bisect. We prove that $AC = BD$.

First we choose the matching. The equal sides at $M$ are $AM$ with $BM$, and $CM$ with $DM$. So $A \to B$, $M \to M$ and $C \to D$, and we compare $\triangle AMC$ with $\triangle BMD$.

| Statement | Reason |
| --- | --- |
| 1. $AM = BM$ | $M$ is the midpoint of $AB$ |
| 2. $\angle AMC = \angle BMD$ | vertically opposite angles, @thm:prf-vertical-angles |
| 3. $CM = DM$ | $M$ is the midpoint of $CD$ |
| 4. $\triangle AMC \cong \triangle BMD$ | SAS, @def:cgr-axiom-sas, with 1, 2 and 3 |
| 5. $AC = BD$ | corresponding parts of 4 |

The same congruence also gives $\angle MAC = \angle MBD$ and $\angle MCA = \angle MDB$, for free.
:::

Look at row 2. The angle $\angle AMC$ lies between the sides $AM$ and $CM$ of row 1 and row 3, so it is the included angle, as SAS needs. Before you use SAS, check that the angle sits between the two sides, at the corner where they meet. @sec:cgr-using shows what can go wrong when it does not.

::: check chk:cgr-sas
1. In the triangle $PQR$, which angle is included between the sides $PQ$ and $QR$?
2. In the triangles $ABC$ and $XYZ$ we know $AB = XY$, $BC = YZ$ and $\angle B = \angle Y$. Does SAS give a congruence? If so, write it with the letters in order.
3. In the same triangles we know $AB = XY$, $BC = YZ$ and $\angle A = \angle X$. Does SAS give a congruence?
:::
