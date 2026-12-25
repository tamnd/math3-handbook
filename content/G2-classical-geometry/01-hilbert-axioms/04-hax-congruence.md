---
title: Congruence
---

The third group of axioms has two more undefined relations: congruence of segments and congruence of angles. Both are written $\cong$. We write $AB \cong CD$ for segments and $\angle ABC \cong \angle DEF$ for angles.

::: definition def:hax-congruence (Axioms of congruence)
The axioms of congruence are these six statements.

- C1: for each segment $AB$ and each ray $r$ with vertex $C$, there is exactly one point $D \ne C$ on $r$ with $AB \cong CD$.
- C2: congruence of segments is an equivalence relation.
- C3: if $B$ is between $A$ and $C$, $E$ is between $D$ and $F$, $AB \cong DE$ and $BC \cong EF$, then $AC \cong DF$.
- C4: let $\angle BAC$ be an angle, $r$ a ray with vertex $D$, and $H$ a side of the line of $r$. Then there is exactly one ray $s$ with vertex $D$ on the side $H$ such that the angle of $r$ and $s$ is congruent to $\angle BAC$.
- C5: congruence of angles is an equivalence relation.
- C6 ([SAS]{.idx}): if $AB \cong DE$, $AC \cong DF$ and $\angle BAC \cong \angle EDF$, then also $BC \cong EF$, $\angle ABC \cong \angle DEF$ and $\angle ACB \cong \angle DFE$.
:::

::: lean def:hax-congruence
:::

C1 and C4 say that we can lay off a segment on a ray and an angle at a ray, and that the result is unique. C3 adds segments. Two triangles $ABC$ and $DEF$ are congruent, $ABC \cong DEF$, when their three pairs of sides and their three pairs of angles are congruent in this order. So C6 says that two sides and the angle between them decide a triangle up to congruence, as in @fig:hax-sas.

::: figure fig:hax-sas {fig=g2-hax-sas width=1}
The axiom SAS. The marks show $AB \cong DE$, $AC \cong DF$ and $\angle BAC \cong \angle EDF$. The axiom then gives $BC \cong EF$ and the congruence of the other two pairs of angles.
:::

Euclid proves SAS by moving one triangle onto the other. Hilbert takes it as an axiom, and @sec:hax-cartesian shows that this is necessary: the other axioms hold in a plane where SAS fails.

::: definition def:hax-hilbert-plane (Hilbert plane)
A **Hilbert plane** is an incidence geometry with a relation of betweenness and two relations of congruence that satisfy the axioms I1 to I3, B1 to B4 and C1 to C6.
:::

::: lean def:hax-hilbert-plane
:::

In a Hilbert plane many facts of school geometry need a proof, and some of these proofs are long. We use the following ones and refer to [@hartshorne2000, Chapter 2] for their proofs. Angles can be added and compared, much as segments can. The angle $\angle \alpha$ is smaller than $\angle BAC$ when $\angle \alpha \cong \angle BAD$ for a point $D$ in the interior of $\angle BAC$. Of two angles, exactly one is smaller or they are congruent. Two angles that form a straight line, as $\angle ABD$ and $\angle DBC$ with $B$ between $A$ and $C$, are supplements; supplements of congruent angles are congruent, and vertical angles are congruent. A right angle is an angle that is congruent to its supplement. Each segment has a midpoint, and from each point there is a line perpendicular to a given line [@hartshorne2000, Section 10].

## Congruence tests

::: theorem thm:hax-isosceles (Isosceles triangles)
In a triangle $ABC$ with $AB \cong AC$, the angles at $B$ and $C$ are congruent.
:::

::: proof
Apply SAS to the triangle $ABC$ and the same triangle read as $ACB$. We have $AB \cong AC$, $AC \cong AB$, and $\angle BAC$ is the same angle as $\angle CAB$. So SAS gives $\angle ABC \cong \angle ACB$.
:::

::: lean thm:hax-isosceles
:::

Euclid's proof of this theorem, Proposition I.5, needs extra lines and more triangles. The proof above compares the triangle with itself.

::: theorem thm:hax-asa (ASA) {lean="none: the proof is long and is left to a later pass"}
If $\angle BAC \cong \angle EDF$, $AB \cong DE$ and $\angle ABC \cong \angle DEF$, then the triangles $ABC$ and $DEF$ are congruent.
:::

::: proof
By C1 there is a point $F'$ on the ray from $D$ through $F$ with $DF' \cong AC$. The triangles $ABC$ and $DEF'$ satisfy SAS, since $\angle EDF'$ is the angle $\angle EDF$. So $\angle DEF' \cong \angle ABC \cong \angle DEF$. The points $F$ and $F'$ are on the same side of the line $DE$, because they lie on one ray from $D$. By the uniqueness in C4, the rays from $E$ through $F$ and through $F'$ are equal. So $F'$ is on the line $EF$ and on the line $DF$. These lines meet only at $F$, so $F' = F$, and $DF \cong AC$. Now SAS gives the rest.
:::

::: theorem thm:hax-sss (SSS) {lean="none: the proof is long and is left to a later pass"}
If $AB \cong DE$, $BC \cong EF$ and $CA \cong FD$, then the triangles $ABC$ and $DEF$ are congruent.
:::

::: proof
On the side of the line $AB$ that does not hold $C$, C4 and C1 give a point $G$ with $\angle BAG \cong \angle EDF$ and $AG \cong DF$. By SAS, $ABG \cong DEF$, so $BG \cong EF \cong BC$ and $AG \cong DF \cong AC$. The segment $CG$ meets the line $AB$ at a point $H$. We treat the case in which $H$ is between $A$ and $B$; the other cases need the same steps with a difference of angles in place of a sum [@hartshorne2000, Section 10].

The triangles $ACG$ and $BCG$ are isosceles, so @thm:hax-isosceles gives $\angle ACG \cong \angle AGC$ and $\angle BCG \cong \angle BGC$. The point $H$ is in the interior of $\angle ACB$ and of $\angle AGB$, so these angles are sums of the congruent pairs, and $\angle ACB \cong \angle AGB$. By SAS for the triangles $ACB$ and $AGB$, we get $\angle CAB \cong \angle GAB \cong \angle EDF$. Now SAS for $ABC$ and $DEF$ ends the proof.
:::

## The exterior angle theorem

Let $ABC$ be a triangle and let $D$ be a point with $C$ between $B$ and $D$. The angle $\angle ACD$ is an exterior angle of the triangle, and the angles at $A$ and $B$ are its remote interior angles.

::: theorem thm:hax-exterior-angle (Exterior angle theorem) {lean="none: the proof is long and is left to a later pass"}
An exterior angle of a triangle is greater than each of its remote interior angles.
:::

::: proof
Let $E$ be the midpoint of $AC$. By B2 and C1 there is a point $F$ with $E$ between $B$ and $F$ and $EF \cong BE$. The angles $\angle AEB$ and $\angle CEF$ are vertical angles, so SAS gives $AEB \cong CEF$, and $\angle BAC \cong \angle ECF$.

The point $F$ is in the interior of $\angle ACD$. It is on the side of the line $AC$ that holds $D$, since $B$ is on the other side from both. Indeed, the segment $BF$ meets the line $AC$ at $E$, and the segment $BD$ meets it at $C$. It is on the side of the line $CD$ that holds $A$, since the segments $FE$ and $EA$ do not meet that line. So $\angle ACF$, which is congruent to $\angle BAC$, is smaller than $\angle ACD$. For the angle at $B$, take the midpoint of $BC$ and the vertical angle of $\angle ACD$; the same steps apply.
:::

The [exterior angle theorem]{.idx} is Euclid's Proposition I.16, and his proof is the one above. It does not use the fifth postulate. It has two consequences that we use often.

::: proposition prop:hax-alternate-angles (Alternate angles) {lean="none: the proof needs the exterior angle theorem, which this library has not stated yet"}
Let a line $t$ meet the lines $\ell$ and $m$ at the distinct points $P$ and $Q$. If the alternate angles that $t$ makes with $\ell$ and $m$ are congruent, then $\ell \parallel m$. So through each point not on a line there is a line parallel to it.
:::

::: proof
If $\ell$ and $m$ met at a point $R$, then $PQR$ would be a triangle in which one of the two alternate angles is an exterior angle and the other is a remote interior angle. They are congruent, and this contradicts @thm:hax-exterior-angle. For the second claim, let $P$ be off $\ell$ and $Q$ a point of $\ell$. By C4 we can copy at $P$, on the other side of the line $PQ$, the angle that $\ell$ makes with $PQ$, and the new line is parallel to $\ell$.
:::

::: proposition prop:hax-two-angles (Two angles of a triangle) {lean="none: the proof needs the exterior angle theorem, which this library has not stated yet"}
Each angle of a triangle is smaller than the supplement of each other angle. In particular, a triangle has at most one right angle.
:::

::: proof
The supplement of the angle at $C$ is the exterior angle at $C$. Apply @thm:hax-exterior-angle. A right angle is its own supplement, so a second right angle would be smaller than a right angle.
:::

::: check chk:hax-congruence
1. Which axiom gives the point $D$ on a ray with $CD \cong AB$? What does it say about the number of such points?
2. In a triangle $ABC$ with $AB \cong AC$, let $M$ be the midpoint of $BC$. Prove that $ABM \cong ACM$.
3. Use @thm:hax-exterior-angle to show that in a triangle $ABC$ with a right angle at $C$, the angle at $A$ is smaller than a right angle.
:::
