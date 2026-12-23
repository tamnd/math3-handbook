---
title: Neutral geometry
---

**Neutral geometry** is the study of the theorems that hold in each Hilbert plane. It uses no axiom about parallels, so its theorems hold in Euclid's plane and also in the hyperbolic plane of Chapters 10 and 11. Everything in @sec:hax-incidence to @sec:hax-congruence is neutral geometry. In this section we ask how far neutral geometry gets toward the angle sum $180^\circ$ of Euclid.

## Measures

To add the angles of a triangle we need numbers. Here is the property of a Hilbert plane that lets us measure segments by numbers.

::: definition def:hax-archimedes (Archimedes' axiom)
The **axiom of Archimedes** states: for each two segments $AB$ and $CD$, there is a natural number $n$ with this property. Lay off $n$ segments congruent to $CD$ one after another on the ray from $A$ through $B$; then the last end point lies beyond $B$.
:::

::: lean def:hax-archimedes
:::

For angles we fix a measure in degrees. A degree measure on a Hilbert plane gives each angle a real number in $(0, 180)$ in such a way that:

- congruent angles have the same measure;
- if $D$ is in the interior of $\angle BAC$, the measure of $\angle BAC$ is the sum of the measures of $\angle BAD$ and $\angle DAC$;
- supplements have measures with the sum $180$, so a right angle has the measure $90$;
- for each number $x$ in $(0, 180)$, each ray and each side of its line, some angle at that ray on that side has the measure $x$.

We write the measure of an angle with the same name as the angle. The plane $\mathbb{R}^2$ has a degree measure (@sec:hax-cartesian). @exr:hax-non-archimedean shows a Hilbert plane in which the axiom of Archimedes fails and that has no degree measure. In the rest of this section we work in a Hilbert plane with a degree measure. The angle sum of a triangle is the sum of the measures of its three angles. By @prop:hax-two-angles, any two angles of a triangle have a sum less than $180$.

## The Saccheri-Legendre theorem

::: lemma lem:hax-legendre-halving (Halving an angle of a triangle) {lean="none: the proof is long and is left to a later pass"}
For each triangle $ABC$ there is a triangle with the same angle sum, and with an angle of at most half the angle at $A$.
:::

::: proof
Let $M$ be the midpoint of $BC$, and let $E$ be the point with $M$ between $A$ and $E$ and $ME \cong AM$. The angles $\angle AMB$ and $\angle EMC$ are vertical angles, so SAS gives $AMB \cong EMC$. Thus $\angle BAM \cong \angle CEM$ and $\angle ABM \cong \angle ECM$.

Now compare the angles of the triangle $AEC$ with those of $ABC$. Its angle at $A$ is $\angle CAM$, and its angle at $E$ is congruent to $\angle BAM$; these two add up to the angle $A$ of $ABC$. Its angle at $C$ is $\angle ACM + \angle MCE$, since $M$ is in the interior of $\angle ACE$, and this is $C + B$. So $AEC$ has the same angle sum as $ABC$. Of the two parts $\angle CAM$ and $\angle BAM$ of the angle $A$, one is at most half of it.
:::

::: theorem thm:hax-saccheri-legendre (Saccheri-Legendre theorem) {lean="none: the statement uses a degree measure, which this library has not defined yet"}
In a Hilbert plane with a degree measure, the angle sum of each triangle is at most $180$.
:::

::: proof
Suppose that a triangle has the angle sum $180 + \varepsilon$ with $\varepsilon > 0$, and an angle $\alpha$ at $A$. Apply @lem:hax-legendre-halving $n$ times. The result is a triangle with the angle sum $180 + \varepsilon$ and an angle of at most $\alpha / 2^n$. Choose $n$ so large that $\alpha / 2^n < \varepsilon$. Then the other two angles of this triangle have a sum greater than $180$, which contradicts @prop:hax-two-angles.
:::

The theorem says nothing about triangles with an angle sum less than $180$. In the disc of Chapter 11 each triangle has such an angle sum, and on the sphere of Chapter 7, which is not a Hilbert plane, each triangle has an angle sum greater than $180$.

## Saccheri quadrilaterals

::: definition def:hax-saccheri (Saccheri quadrilateral)
A **Saccheri quadrilateral** $ABCD$ is formed by four points such that $\angle DAB$ and $\angle ABC$ are right angles, $AD \cong BC$, and $C$ and $D$ are on the same side of the line $AB$. The segment $AB$ is its base, $CD$ is its summit, and the angles at $C$ and $D$ are its summit angles.
:::

::: lean def:hax-saccheri
:::

Girolamo Saccheri studied these figures in 1733 [@saccheri1733]. The summit angles are congruent (@exr:hax-summit-angles). Saccheri named three hypotheses: the summit angles are right, obtuse or acute. @fig:hax-saccheri shows the three cases. In neutral geometry the obtuse case is impossible (@exr:hax-summit-obtuse), and the other two lead to Euclid's plane and to the hyperbolic plane.

::: figure fig:hax-saccheri {fig=g2-hax-saccheri width=1}
Saccheri quadrilaterals. (a) In the plane, a rectangle: the summit angles are right. (b) In the disc of Chapter 11, the sides are arcs of circles, and the summit angles are acute. (c) On a sphere, with the base on the equator and the sides on meridians, the summit angles are obtuse.
:::

## Equivalents of the parallel axiom

Two triangles are similar when their three pairs of angles are congruent. A rectangle is a quadrilateral with four right angles. The next theorem uses one fact from neutral geometry that we do not prove: if one triangle has the angle sum $180$, then every triangle has the angle sum $180$ [@hartshorne2000, Chapter 7].

::: theorem thm:hax-parallel-equivalents (Equivalents of Playfair's axiom) {lean="none: the statement uses a degree measure, which this library has not defined yet"}
In a Hilbert plane with a degree measure, these statements are equivalent.

1. Playfair's axiom holds.
2. Each triangle has the angle sum $180$.
3. There is a rectangle.
4. There are two triangles that are similar and not congruent.
:::

::: proof
(1) implies (2). Let $ABC$ be a triangle. By @prop:hax-alternate-angles, the line $m$ through $C$ that makes with $AC$ an angle congruent to $\angle CAB$, on the side of $AC$ away from $B$, is parallel to the line $AB$. So is the line through $C$ that makes with $BC$ an angle congruent to $\angle CBA$, on the side of $BC$ away from $A$. By Playfair's axiom these lines are the same line $m$. The three angles at $C$ between $m$, the segment $CA$, the segment $CB$ and $m$ again fill a straight angle. They are congruent to the angles $A$, $C$ and $B$ of the triangle, so the angle sum is $180$.

(2) implies (1). Let $\ell$ be a line, $P$ a point not on it, and $Q$ the foot of the perpendicular from $P$ to $\ell$. The line $m$ through $P$ perpendicular to $PQ$ is parallel to $\ell$, by @prop:hax-alternate-angles. Let $n$ be another line through $P$. If $n$ is the line $PQ$, it meets $\ell$. Otherwise $n$ makes an angle $\theta < 90$ with the ray from $P$ through $Q$, on one side of the line $PQ$. Let $R_1$ be the point of $\ell$ on that side with $Q R_1 \cong Q P$. For $k \ge 1$, let $R_{k+1}$ be the point of $\ell$ with $R_k$ between $Q$ and $R_{k+1}$ and $R_k R_{k+1} \cong R_k P$. We show that $\angle Q P R_k = 90 - 90/2^k$. For $k = 1$, the triangle $P Q R_1$ is isosceles with a right angle at $Q$, so by (2) its other angles are $45$. If the claim holds for $k$, the triangle $P Q R_k$ has the angle $90/2^k$ at $R_k$, by (2). So the isosceles triangle $P R_k R_{k+1}$ has the angle $180 - 90/2^k$ at $R_k$, and its two other angles are $90/2^{k+1}$ each, by (2) and @thm:hax-isosceles. Thus $\angle Q P R_{k+1} = 90 - 90/2^k + 90/2^{k+1} = 90 - 90/2^{k+1}$. Choose $k$ with $90 - 90/2^k > \theta$. Then the ray of $n$ lies in the interior of $\angle Q P R_k$, and by @thm:hax-crossbar it meets the segment $Q R_k$. So each line through $P$ other than $m$ meets $\ell$.

(2) and (3) are equivalent by @exr:hax-rectangle.

(1) implies (4). Let $ABC$ be a triangle, and $M$ the midpoint of $AB$. Let $k$ be the line through $M$ parallel to $BC$. By Pasch's axiom for the triangle $ABC$, $k$ meets $AC$ at a point $N$. As in the first step, Playfair's axiom makes the angles at $M$ and $N$ of the triangle $AMN$ congruent to the angles at $B$ and $C$ of $ABC$. So the two triangles are similar. They are not congruent, since $AM$ is part of $AB$ and C1 forbids $AM \cong AB$.

(4) implies (2). Let $ABC$ and $DEF$ be similar and not congruent. If $AB \cong DE$, then ASA would make them congruent; so no pair of corresponding sides is congruent. Take $B'$ on the ray from $A$ through $B$ with $AB' \cong DE$, and $C'$ on the ray from $A$ through $C$ with $AC' \cong DF$. By SAS, $AB'C' \cong DEF$, so the triangle $AB'C'$ has the angles of $ABC$. Suppose that $B'$ is between $A$ and $B$; the other case is the same with the triangles exchanged. If $C$ were between $A$ and $C'$, the segments $B'C'$ and $BC$ would meet at a point $X$, and the triangle $B B' X$ would have the angles $180 - B$ at $B'$ and $B$ at $B$, against @prop:hax-two-angles. So $C'$ is between $A$ and $C$. The quadrilateral $B'BCC'$ has the angles $180 - B$, $B$, $C$ and $180 - C$, with the sum $360$. A diagonal cuts it into two triangles, each with an angle sum at most $180$ by @thm:hax-saccheri-legendre. So both have the angle sum $180$, and every triangle does.
:::

So, in neutral geometry with a degree measure, the parallel axiom is a statement about one triangle. Saccheri and Legendre [@legendre1794] each hoped to prove it from the other axioms, and both proved true theorems of neutral geometry on the way.

::: check chk:hax-neutral
1. A triangle has the angles $40$ and $75$ at $A$ and $B$. In a Hilbert plane with a degree measure, what can you say about the angle at $C$?
2. In @lem:hax-legendre-halving, start from a triangle with the angles $60$, $60$, $60$. What are the angles of the triangle $AEC$ in $\mathbb{R}^2$?
3. Why does the proof of @thm:hax-saccheri-legendre need the angle measure to take real values?
:::
