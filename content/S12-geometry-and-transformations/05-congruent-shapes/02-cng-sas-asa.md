---
title: Two tests, SAS and ASA
---

In Chapter 3 two sides and the angle between them gave one triangle. So did a side and the angles at its ends. Now we prove that these parts fix a triangle up to moves.

## Two sides and the angle between them

::: theorem thm:cng-sas (The SAS test)
Let $ABC$ and $DEF$ be triangles with
$$
AB = DE, \qquad AC = DF, \qquad \angle A = \angle D.
$$
Then $ABC \cong DEF$.
:::

The name SAS means "side, angle, side": the angle lies between the two sides. The statement of @thm:cng-sas is the **SAS test**. @fig:cng-sas-proof shows the moves of the proof.

::: figure fig:cng-sas-proof {fig=s12-cng-sas-proof width=0.85}
The marks show the given parts on $DEF$. (a) A slide and a turn put $A$ on $D$ and $B$ on $E$, and $C$ goes to $C'$. (b) If $C'$ is on the other side of $DE$, the flip in the line $DE$ takes it to $F$.
:::

::: proof
We move the triangle $ABC$ in three steps.

Step 1. The slide that takes $A$ to $D$ exists: slide by the difference of their coordinates.

Step 2. Turn about $D$ until the image of the ray $AB$ lies along the ray $DE$. The image of $B$ is on this ray, and its distance from $D$ is $AB$, because moves keep lengths. Since $AB = DE$, the image of $B$ is $E$.

Step 3. Let $C'$ be the image of $C$ now. It is not on the line $DE$, because $ABC$ is a triangle. If $C'$ is on the other side of the line $DE$ from $F$, flip in the line $DE$. This flip leaves $D$ and $E$ where they are, and it takes $C'$ to the side of $F$.

Now $C'$ and $F$ are on the same side of the line $DE$. The angle $EDC'$ is equal to the angle $A$, because moves keep angles, and $\angle A = \angle D$. By the protractor fact of @sec:apl-crossing, there is only one ray from $D$ on this side of the line $DE$ with this angle. So $C'$ lies on the ray $DF$. Also $DC' = AC = DF$. So $C' = F$.

The moves take $A$, $B$, $C$ to $D$, $E$, $F$. By @thm:mov-line they take each side onto the corresponding side. So $ABC \cong DEF$.
:::

Step 3 is the reason that flips are moves in this book. Without the flip, a triangle and its mirror image would have the same sides and the same angles, but they would not count as congruent. With the flip, the proof works for both cases. A tracing of a triangle can be turned over before you put it on the other triangle.

The proof also shows where the angle between the two sides is used. The angle fixes the ray $DF$, and the second side fixes the point $F$ on that ray. If the equal angle were at another corner, it would not fix the ray $DF$, and the proof would fail. @sec:cng-sss shows that SSA is in fact not a test.

A right triangle has a right angle between its two shorter sides, its legs. So the SAS test gives a short rule.

::: proposition prop:cng-legs (Right triangles with the same legs)
If two right triangles have the two legs of one equal to the two legs of the other, then they are congruent.
:::

::: proof
The right angles lie between the legs, and they are equal. So the two triangles agree in two sides and the angle between them, and @thm:cng-sas applies.
:::

@fig:cng-legs shows two such triangles on a grid. The legs of each are 3 and 2, so the long sides are equal too, although the triangles point in different directions.

::: figure fig:cng-legs {fig=s12-cng-legs width=0.5}
Two right triangles with the legs 3 and 2. A quarter turn and a slide take the first onto the second.
:::

## A side and the two angles at its ends

::: theorem thm:cng-asa (The ASA test)
Let $ABC$ and $DEF$ be triangles with
$$
AB = DE, \qquad \angle A = \angle D, \qquad \angle B = \angle E.
$$
Then $ABC \cong DEF$.
:::

The name ASA means "angle, side, angle": the side lies between the two angles. The statement of @thm:cng-asa is the **ASA test**.

::: proof
Do Steps 1 to 3 of the proof of @thm:cng-sas. They use only $AB = DE$. Now $A$ is on $D$, $B$ is on $E$, and $C'$ is on the same side of the line $DE$ as $F$.

The angle $EDC'$ is equal to $\angle A$, and so to $\angle D$. By the protractor fact, $C'$ is on the ray $DF$. In the same way, the angle $DEC'$ is equal to $\angle B$, and so to $\angle E$, and $C'$ is on the ray $EF$. The two rays lie on different lines, and two different lines meet in at most one point. Both $C'$ and $F$ are on both rays, so $C' = F$, as in @fig:cng-asa-proof.
:::

::: figure fig:cng-asa-proof {fig=s12-cng-asa-proof width=0.45}
The arm from $D$ at the angle of $A$ and the arm from $E$ at the angle of $B$ meet only at $F$. So the third corner of the moved triangle must be $F$.
:::

## Measuring with congruent triangles

A congruence lets you measure a length that you cannot reach. You build a congruent copy of a triangle on your side, and you measure the copy. @fig:cng-river shows an old method for the width of a river.

::: figure fig:cng-river {fig=s12-cng-river width=0.5}
The surveyor marks the post $M$ halfway between $A$ and $C$, and stops at $D$ where $M$ and the tree $T$ are in one line. The triangles $MAT$ and $MCD$ are congruent, so $CD$ is the width of the river.
:::

::: example ex:cng-river (The width of a river)
A surveyor stands at $A$ on one bank of a river, opposite a tree $T$ on the other bank. The surveyor walks 40 m along the bank to $B$, at a right angle to $AT$, and puts a post $M$ there. Then the surveyor goes on 40 m to $C$, turns at a right angle away from the river, and walks until $M$ and $T$ are in one line. The surveyor stops at $D$ and finds $CD = 35$ m. How wide is the river?

Step 1. Compare the triangles $MAT$ and $MCD$. The sides $MA$ and $MC$ are both 40 m.

Step 2. The angles at $A$ and $C$ are right angles. The angles at $M$ are vertically opposite, so they are equal by @thm:apl-vertically-opposite.

Step 3. By @thm:cng-asa, $MAT \cong MCD$. So $AT = CD = 35$ m. The river is 35 m wide.
:::

::: check chk:cng-sas-asa
1. In the triangles $PQR$ and $XYZ$, $PQ = XY$, $QR = YZ$ and $\angle Q = \angle Y$. Which test shows that they are congruent?
2. Two right triangles have the legs 5 and 12. Are they congruent? Why?
3. In the proof of @thm:cng-asa, why do the two rays meet at only one point?
:::
