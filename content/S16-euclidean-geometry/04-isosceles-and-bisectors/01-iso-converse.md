---
title: Equal angles give equal sides
---

In Chapter 2 we proved that the base angles of an isosceles triangle are equal (@thm:cgr-base-angles). Its converse says that a triangle with two equal angles has two equal sides. In Chapter 1 we saw that a converse can be false, so it needs its own proof. Here the converse is true, and the proof uses the same idea as Pappus's proof of the base angles theorem: we match the triangle with itself.

::: theorem thm:iso-converse (Equal angles give equal sides)
If two angles of a triangle are equal, then the sides opposite them are equal. In symbols: in $\triangle ABC$, if $\angle B = \angle C$, then $AC = AB$.
:::

The proof compares the triangle with itself, read in another order, as in @fig:iso-converse.

::: figure fig:iso-converse {fig=s16-iso-converse width=0.7}
(a) A triangle with $\angle B = \angle C$. (b) The same triangle with the names in the order $A$, $C$, $B$. The matching $A \leftrightarrow A$, $B \leftrightarrow C$, $C \leftrightarrow B$ fits the angle-side-angle data, so the side $AB$ of the first matches the side $AC$ of the second.
:::

::: proof
Given: $\triangle ABC$ with $\angle B = \angle C$, as in @fig:iso-converse. To prove: $AB = AC$.

We compare $\triangle ABC$ with $\triangle ACB$, the same triangle read in another order.

| Statement | Reason |
| --- | --- |
| 1. $\angle ABC = \angle ACB$ | Given |
| 2. $BC = CB$ | the same segment |
| 3. $\angle ACB = \angle ABC$ | 1, read from right to left |
| 4. $\triangle ABC \cong \triangle ACB$ | 1, 2, 3 and ASA (@thm:cgr-asa), with $A \leftrightarrow A$, $B \leftrightarrow C$, $C \leftrightarrow B$ |
| 5. $AB = AC$ | 4: matching sides of congruent triangles are equal |

In row 4 the angle at $B$ of the first triangle matches the angle at $C$ of the second, and both are next to the side $BC$. That is the data of ASA.
:::

If the matching in row 4 seems strange, draw a second copy of the triangle on tracing paper, turn it over, and lay it on the first. The vertex $B$ of the copy lands on $C$, and $C$ lands on $B$. The proof says the same thing with no paper.

The base angles theorem and its converse together give one statement with "exactly when".

::: corollary cor:iso-iff (Isosceles exactly when two angles are equal)
A triangle has two equal sides exactly when it has two equal angles. The equal angles are opposite the equal sides.
:::

::: corollary cor:iso-equilateral (Equilateral and equiangular)
A triangle is equilateral exactly when its three angles are equal. Then each angle is $60^\circ$.
:::

::: proof
If $AB = BC = CA$, then $\angle C = \angle A$ because $AB = BC$, and $\angle A = \angle B$ because $BC = CA$, by @thm:cgr-base-angles. If $\angle A = \angle B = \angle C$, then $BC = CA$ and $CA = AB$ by @thm:iso-converse. In both cases the three angles are equal and add up to $180^\circ$ by @thm:pll-angle-sum, so each is $60^\circ$.
:::

## The line from the apex

In an isosceles triangle $ABC$ with $AB = AC$, the vertex $A$ between the equal sides is the apex, and $BC$ is the base. Four lines through $A$ have names. The bisector of $\angle A$ halves the angle. The median from $A$ goes to the midpoint $M$ of $BC$. The altitude from $A$ is the line through $A$ perpendicular to $BC$. The perpendicular bisector of $BC$ goes through $M$ and is perpendicular to $BC$. In a general triangle these four lines are different. In an isosceles triangle they are one line.

::: proposition prop:iso-apex-line (One line from the apex)
Let $AB = AC$, and let $M$ be the midpoint of $BC$. Then the line $AM$ bisects $\angle BAC$ and is perpendicular to $BC$. So the bisector of the apex angle, the median from the apex, the altitude from the apex and the perpendicular bisector of the base are the same line.
:::

::: proof
The triangles $ABM$ and $ACM$ have $AB = AC$ (given), $BM = CM$ (the midpoint) and the common side $AM$. So $\triangle ABM \cong \triangle ACM$ by SSS (@thm:cgr-sss), with $A \leftrightarrow A$, $B \leftrightarrow C$, $M \leftrightarrow M$. The matching angles give $\angle BAM = \angle CAM$, so $AM$ bisects $\angle BAC$, and $\angle AMB = \angle AMC$. The last two angles form a linear pair, so they add up to $180^\circ$ and each is $90^\circ$. So $AM$ is perpendicular to $BC$ at its midpoint. Each of the four lines is unique: the bisector by @exr:prf-bisector-unique, the median by Axiom 1, the altitude by @thm:pll-perpendicular-exists and the perpendicular bisector by @thm:prf-perpendicular-unique. The line $AM$ has all four properties, so it is all four lines.
:::

::: example ex:iso-angles (Angles of isosceles triangles)
(a) An isosceles triangle has the apex angle $40^\circ$. The base angles are equal, and the three angles add up to $180^\circ$, so each base angle is $\frac{180^\circ - 40^\circ}{2} = 70^\circ$.

(b) In $\triangle PQR$, $\angle P = 50^\circ$ and $\angle Q = 80^\circ$. Then $\angle R = 180^\circ - 50^\circ - 80^\circ = 50^\circ = \angle P$. By @thm:iso-converse, the sides opposite $P$ and $R$ are equal: $QR = PQ$. The triangle is isosceles, although no length was given.
:::

::: example ex:iso-two-column (A proof with the converse)
Given: $AB = AC$ in $\triangle ABC$, and points $D$ on $AB$ and $E$ on $AC$ such that $\angle ADE = \angle ABC$ and $\angle AED = \angle ACB$. To prove: $AD = AE$.

| Statement | Reason |
| --- | --- |
| 1. $\angle ABC = \angle ACB$ | Given $AB = AC$, and @thm:cgr-base-angles |
| 2. $\angle ADE = \angle AED$ | Given, and 1 |
| 3. $AD = AE$ | 2, and @thm:iso-converse in $\triangle ADE$ |

The proof uses the base angles theorem in one triangle and its converse in another. This pattern is frequent.
:::

::: pitfall pit:iso-wrong-sides (The equal sides are opposite the equal angles)
From $\angle B = \angle C$ in $\triangle ABC$, a student writes "so $AB = BC$". The sides that are equal are the sides opposite the equal angles: $AC$ is opposite $B$, and $AB$ is opposite $C$. So $AC = AB$. To find the side opposite an angle, take the two letters that are not the vertex of the angle.
:::

::: check chk:iso-converse
1. In $\triangle XYZ$, $\angle X = \angle Z = 72^\circ$. Which two sides are equal? Find $\angle Y$.
2. An isosceles triangle has a base angle of $35^\circ$. Find its apex angle.
3. A triangle has the angles $(2x)^\circ$, $(x + 35)^\circ$ and $(x + 5)^\circ$. Find $x$, and say whether the triangle is isosceles.
4. In $\triangle ABC$ with $AB = AC$, the bisector of $\angle A$ meets $BC$ at $D$, and $BC = 10$ cm. Find $BD$ and $\angle ADB$.
:::
