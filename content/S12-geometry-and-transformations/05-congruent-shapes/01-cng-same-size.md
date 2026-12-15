---
title: Same shape, same size
---

Two stamps from one sheet, two tiles from one box, two keys cut from one pattern: each pair has the same shape and the same size. A tracing of one fits on the other. In this section we make this idea exact with the moves of Chapter 4.

## Congruent figures

Put a tracing of a triangle $ABC$ on the page, and move it. You can slide it, turn it, or turn it over. In @fig:cng-onto a half turn and then a flip take the triangle $ABC$ onto the triangle $DEF$.

::: figure fig:cng-onto {fig=s12-cng-onto width=0.85}
A half turn about $O$ takes the triangle $ABC$ to the dashed triangle. A flip in the line $m$ then puts the dashed triangle on the triangle $DEF$.
:::

::: definition def:cng-congruent (Congruent figures)
Two figures are **congruent figures** when a slide, a flip, a turn, or several of these moves one after the other, take the first figure onto the second. We write $F \cong G$ and say "$F$ is congruent to $G$".
:::

Each move keeps lengths and angles, by @prop:mov-basic. So does a chain of moves: each step keeps them, and so does the whole chain. A move that undoes a chain of moves is again a chain of moves, as the end of @sec:mov-what-stays shows. So if $F \cong G$, then also $G \cong F$. And if $F \cong G$ and $G \cong H$, then $F \cong H$: do the first chain, and then the second.

Two congruent figures are not equal. They are two different sets of points in two different places. So we do not write $F = G$. For numbers, such as lengths and sizes of angles, we write $=$, as in $AB = DE$. For figures we write $\cong$, as in $F \cong G$. A segment is congruent to a segment exactly when the two have the same length, so for segments we write the equal lengths.

## Corresponding parts

When the moves take $A$ to $D$, $B$ to $E$ and $C$ to $F$, we write
$$
ABC \cong DEF.
$$
The order of the letters tells which corner goes to which: the first to the first, the second to the second, and the third to the third. The corners $A$ and $D$ are **corresponding parts**. So are the sides $AB$ and $DE$, and the angles at $B$ and at $E$.

::: proposition prop:cng-parts (Congruent triangles have equal parts)
If $ABC \cong DEF$, then the corresponding sides are equal and the corresponding angles are equal:
$$
AB = DE, \quad BC = EF, \quad CA = FD, \quad \angle A = \angle D, \quad \angle B = \angle E, \quad \angle C = \angle F.
$$
:::

::: proof
The chain of moves takes $A$ to $D$ and $B$ to $E$, and it keeps lengths, so $DE = AB$. The other sides are the same. It keeps angles too, and it takes the angle $BAC$ to the angle $EDF$, so $\angle A = \angle D$. The other angles are the same.
:::

In a figure we mark equal sides with the same number of strokes, and equal angles with the same number of arcs. @fig:cng-letters shows two congruent triangles with these marks.

::: figure fig:cng-letters {fig=s12-cng-letters width=0.75}
The triangles $ABC$ and $PQR$ are congruent. One, two and three strokes show the pairs of equal sides. One, two and three arcs show the pairs of equal angles.
:::

::: example ex:cng-letters (Read the letters)
In @fig:cng-letters, write the congruence and the equal parts.

Step 1. The angle with one arc is at $A$ and at $P$. Two arcs are at $B$ and $Q$, and three arcs are at $C$ and $R$.

Step 2. So the congruence is $ABC \cong PQR$.

Step 3. The equal sides are $AB = PQ$ (one stroke), $BC = QR$ (two strokes) and $CA = RP$ (three strokes).
:::

The same congruence has other names. $BCA \cong QRP$ says the same thing, because $B$ still goes to $Q$, $C$ to $R$ and $A$ to $P$. But $ABC \cong QPR$ is a different statement, and here it is false.

::: pitfall pit:cng-order (Letters in the wrong order)
A learner sees two congruent triangles $ABC$ and $PQR$ and writes $ABC \cong PQR$ because the letters come in the order of the alphabet. The letters must follow the moves. Find the pairs of equal angles first, or the pairs of equal sides, and then write the letters in matching order.
:::

## A congruence is a proof of equal parts

Congruence is a tool for proofs. To prove that two segments or two angles are equal, find two congruent triangles that contain them as corresponding parts. But how can we know that two triangles are congruent, if we cannot move them? We need tests that use only a few parts of each triangle. The next sections give three such tests.

::: check chk:cng-same-size
1. $KLM \cong XYZ$. Which side is equal to $LM$? Which angle is equal to the angle at $X$?
2. A slide takes the square $F$ onto the square $G$, and a turn takes $G$ onto the square $H$. Is $F \cong H$? Why?
3. Two triangles have the same area. Must they be congruent?
:::
