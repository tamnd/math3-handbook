---
title: Isosceles triangles and the perpendicular bisector
---

An [[isosceles-triangle|isosceles triangle]] has two equal sides. Fold one along the line of symmetry, and the two angles at the base fall on each other. The SAS test turns this fold into a proof.

## The base angles

::: theorem thm:cng-base-angles (Base angles of an isosceles triangle)
In a triangle $ABC$ with $AB = AC$, the angles at $B$ and at $C$ are equal.
:::

The proof compares the triangle with itself, read in another order. @fig:cng-isosceles shows the same triangle twice: once as $ABC$ and once as $ACB$.

::: figure fig:cng-isosceles {fig=s12-cng-isosceles width=0.55}
(a) The triangle $ABC$ with $AB = AC$. (b) The same triangle, read as $ACB$. The two readings agree in two sides and the angle between them.
:::

::: proof
Compare the triangle $ABC$ with the triangle $ACB$. These are the same three points, but $B$ and $C$ change places. We have
$$
AB = AC, \qquad AC = AB, \qquad \angle BAC = \angle CAB.
$$
So the two readings agree in two sides and the angle between them. By @thm:cng-sas, $ABC \cong ACB$. The corresponding angles are equal by @prop:cng-parts. The angle at $B$ in the first reading corresponds to the angle at $C$ in the second. So $\angle B = \angle C$.
:::

This proof is short, but it can surprise a reader the first time. No second triangle is drawn. The move in the proof is the flip in the line of symmetry, which takes $B$ to $C$ and $C$ to $B$.

The converse is also true. Here the ASA test does the work.

::: theorem thm:cng-base-angles-converse (Equal base angles give equal sides)
In a triangle $ABC$ with $\angle B = \angle C$, the sides $AB$ and $AC$ are equal.
:::

::: proof
Compare $ABC$ with $ACB$ again. We have
$$
\angle B = \angle C, \qquad BC = CB, \qquad \angle C = \angle B.
$$
So the two readings agree in a side and the two angles at its ends. By @thm:cng-asa, $ABC \cong ACB$. The side $AB$ of the first reading corresponds to the side $AC$ of the second, so $AB = AC$.
:::

A triangle with three equal sides is isosceles in three ways. So by @thm:cng-base-angles its three angles are equal. By @thm:cng-base-angles-converse, a triangle with three equal angles has three equal sides.

::: pitfall pit:cng-base-angles (Which angles are the base angles?)
The base angles are at the ends of the third side, the base. They are not at the corner where the equal sides meet. In a triangle $PQR$ with $PQ = QR$, the equal sides meet at $Q$, so the base is $PR$ and the equal angles are at $P$ and $R$. Look for the corner where the two equal sides meet, and take the other two corners.
:::

## The perpendicular bisector

In Chapter 3 we used @prop:ruc-equidistant without a proof. It says that a point $P$ is on the perpendicular bisector of $AB$ exactly when $PA = PB$. Now we prove both directions. @fig:cng-equidistant shows the triangles of the proof.

::: figure fig:cng-equidistant {fig=s12-cng-equidistant width=0.5}
The point $P$ is on the perpendicular bisector of $AB$, and $M$ is the midpoint of $AB$. The triangles $PMA$ and $PMB$ are congruent, so $PA = PB$.
:::

::: theorem thm:cng-equidistant (The equidistant points)
Let $AB$ be a segment with midpoint $M$.

1. If $P$ is on the perpendicular bisector of $AB$, then $PA = PB$.
2. If $PA = PB$, then $P$ is on the perpendicular bisector of $AB$.
:::

::: proof
Part 1. If $P = M$, then $PA = MA = MB = PB$. If $P \ne M$, compare the triangles $PMA$ and $PMB$. They have the side $PM$ in common, and $MA = MB$. The angles at $M$ are both right angles, because the line $PM$ is perpendicular to $AB$. By @thm:cng-sas, $PMA \cong PMB$, so $PA = PB$.

Part 2. Let $PA = PB$. If $P = M$, then $P$ is on the bisector. The point $P$ cannot be on the line $AB$ in another place. A point of the line outside the segment is nearer to one end than to the other, and a point of the segment other than $M$ is too.

So let $P$ be off the line $AB$. The triangle $PAB$ is isosceles with $PA = PB$, so $\angle A = \angle B$ by @thm:cng-base-angles. Then the triangles $PMA$ and $PMB$ have $PA = PB$, $\angle A = \angle B$ and $MA = MB$. By @thm:cng-sas, $PMA \cong PMB$. So the angles $PMA$ and $PMB$ are equal. They are also adjacent angles on the line $AB$, so together they make $180^\circ$. So each one is $90^\circ$, and the line $PM$ is perpendicular to $AB$ at $M$. By @prop:apl-one-perpendicular there is only one such line, the perpendicular bisector. So $P$ is on it.
:::

With @thm:cng-equidistant, the construction of the perpendicular bisector in Chapter 3 is now proved. So is @prop:mov-find-centre, which finds the centre of a turn from two points and their images.

::: example ex:cng-isosceles-angle (An angle in an isosceles triangle)
In the triangle $ABC$, $AB = AC$ and $\angle A = 40^\circ$. Find $\angle B$.

Step 1. By @thm:cng-base-angles, $\angle B = \angle C$.

Step 2. The angles of a triangle add to $180^\circ$, by @thm:asum-triangle-sum. So $2\,\angle B = 180^\circ - 40^\circ = 140^\circ$.

Step 3. So $\angle B = 70^\circ$.
:::

::: check chk:cng-isosceles
1. In the triangle $KLM$, $\angle L = \angle M = 55^\circ$ and $KL = 6$. How long is $KM$?
2. The point $P$ has $PA = PB = 5$, and $M$ is the midpoint of $AB$. What is the angle $PMA$?
3. In the proof of @thm:cng-base-angles, which move takes the first reading onto the second?
:::
