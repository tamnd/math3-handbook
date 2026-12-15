---
title: Congruence is a matching
---

In S12 two shapes were congruent when a move of the plane, a slide, a flip or a turn, takes one onto the other. Our axioms say nothing about moves. They speak only about points, lines, lengths and angles. So we need a definition of congruent triangles that uses only lengths and angles.

When a move takes a triangle $ABC$ onto a triangle $DEF$, it takes each corner to a corner. If it takes $A$ to $D$, $B$ to $E$ and $C$ to $F$, then it takes the side $AB$ onto the side $DE$, and the angle at $A$ onto the angle at $D$. So the move matches the six parts of one triangle with the six parts of the other, and each part has the same size as its partner. We take this as the definition.

In this chapter $AB = DE$ says that the segments $AB$ and $DE$ have the same length, and $\angle ABC = \angle DEF$ says that the two angles have the same measure. When no other angle has the same vertex, we write $\angle A$ for the angle of a triangle at $A$.

::: definition def:cgr-congruent (Congruent triangles)
Let $ABC$ and $DEF$ be triangles. We write $\triangle ABC \cong \triangle DEF$ when the matching $A \to D$, $B \to E$, $C \to F$ makes all six pairs of matched parts equal:
$$ AB = DE, \quad BC = EF, \quad CA = FD, \qquad \angle A = \angle D, \quad \angle B = \angle E, \quad \angle C = \angle F. $$
Then the triangles are congruent, and two matched parts are called corresponding parts.
:::

The symbol $\cong$ is read "is congruent to". The statement $\triangle ABC \cong \triangle DEF$ is more than "the two triangles are congruent". The order of the letters gives the matching: the first letter goes to the first letter, the second to the second, and the third to the third.

::: example ex:cgr-read-parts
Suppose that $\triangle PQR \cong \triangle KLM$. The matching is $P \to K$, $Q \to L$, $R \to M$. Read the sides from pairs of letters in the same places: $PQ = KL$, $QR = LM$ and $PR = KM$. Read the angles from single letters: $\angle P = \angle K$, $\angle Q = \angle L$ and $\angle R = \angle M$. You do not need a figure for this. The names carry all six facts.
:::

In a figure, equal sides carry the same number of small ticks, and equal angles the same number of arcs. @fig:cgr-matching shows two triangles marked in this way. The second triangle is turned over, so the matching is not easy to see.

::: figure fig:cgr-matching {fig=s16-cgr-matching width=0.83}
Two congruent triangles. Sides with the same number of ticks are equal, and angles with the same number of arcs are equal. The angles at $C$ and $P$ carry no mark; they are equal too.
:::

::: example ex:cgr-find-order
Find the matching in @fig:cgr-matching. The angle at $A$ has one arc, and so has the angle at $Q$, so $A \to Q$. The angle at $B$ has two arcs, like the angle at $R$, so $B \to R$. The last corners match: $C \to P$. So we write $\triangle ABC \cong \triangle QRP$. Check a side: $AB$ has one tick, and $QR$ has one tick. The statement $\triangle ABC \cong \triangle PQR$ would claim $AB = PQ$, and that is false in the figure.
:::

::: pitfall pit:cgr-letter-order (Letters out of order)
The statements $\triangle ABC \cong \triangle QRP$ and $\triangle ABC \cong \triangle PQR$ say different things. Only one of them is true for @fig:cgr-matching. A congruence written with the letters out of order gives wrong equal parts in every later step. Find the matching first, from the marks or from the reasons, and then write the letters in that order.
:::

You may list the corners of both triangles in another order, as long as you keep the pairs together. The matching $A \to Q$, $B \to R$, $C \to P$ can also be written as $\triangle BCA \cong \triangle RPQ$ or as $\triangle QRP \cong \triangle ABC$. The next remark collects these facts.

::: remark rem:cgr-rules
Three rules follow from the definition, because equal numbers obey them.

1. Every triangle is congruent to itself: $\triangle ABC \cong \triangle ABC$.
2. If $\triangle ABC \cong \triangle DEF$, then $\triangle DEF \cong \triangle ABC$.
3. If $\triangle ABC \cong \triangle DEF$ and $\triangle DEF \cong \triangle GHI$, then $\triangle ABC \cong \triangle GHI$.

For rule 3, $AB = DE$ and $DE = GH$ give $AB = GH$, and the same for the other five parts.
:::

To show that two triangles are congruent from the definition, we must check six equalities. That is much work. The rest of the chapter shows that three equalities are enough, if they are the right three. These are the tests SAS, ASA and SSS.

::: check chk:cgr-matching
1. Suppose that $\triangle XYZ \cong \triangle UVW$. Which side is equal to $YZ$? Which angle is equal to $\angle W$?
2. Does $\triangle ABC \cong \triangle QRP$ say the same as $\triangle BAC \cong \triangle RQP$?
3. Does $\triangle ABC \cong \triangle QRP$ say the same as $\triangle CAB \cong \triangle QRP$?
:::
