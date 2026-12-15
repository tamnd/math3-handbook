---
title: The exterior angle inequality
---

In this section and the next one we use only Axioms 1 to 5. Everything that we prove here is true without any axiom about parallel lines. The geometry of Axioms 1 to 5 has a name: *neutral geometry*, because it takes no side on the question of parallels.

Let $ABC$ be a triangle. Extend the side $BC$ beyond $C$ to a point $D$, so that $C$ is between $B$ and $D$. The angle $\angle ACD$ is outside the triangle, next to its angle at $C$.

::: definition def:pll-exterior-angle (Exterior angle and remote interior angles)
Let $ABC$ be a triangle, and let $D$ be a point with $C$ between $B$ and $D$. The angle $\angle ACD$ is an exterior angle of the triangle at $C$. The angles $\angle A$ and $\angle B$ of the triangle, at the two other vertices, are the **remote interior angles** of this exterior angle.
:::

The angles $\angle ACB$ and $\angle ACD$ form a linear pair, so by @def:prf-axiom-protractor
$$ \angle ACB + \angle ACD = 180^\circ. $$ {#eq:pll-linear-pair}
Each vertex has two exterior angles, one on each side, and they are vertically opposite angles. So by @thm:prf-vertical-angles they are equal, and it does not matter which one we take.

S12 states that the exterior angle is the sum of the two remote interior angles. That statement needs the parallel axiom, and we prove it in @sec:pll-angle-sum. Without that axiom we can still prove an inequality. It goes back to Euclid, Book I, Proposition 16 [@heath1908].

::: theorem thm:pll-exterior-inequality (Exterior angle inequality)
An exterior angle of a triangle is larger than each of its remote interior angles.
:::

The idea of the proof is in @fig:pll-exterior-proof. We copy the angle at $A$ to the vertex $C$, with the help of the midpoint $M$ of $AC$, and we see that the copy fits inside the exterior angle.

::: figure fig:pll-exterior-proof {fig=s16-pll-exterior-proof width=0.6}
The proof of the exterior angle inequality. $M$ is the midpoint of $AC$, and $E$ is on the ray $BM$ with $ME = BM$. The triangles $ABM$ and $CEM$ are congruent, so the two shaded angles are equal, and the shaded angle at $C$ is a part of the exterior angle $\angle ACD$.
:::

::: proof
We prove that $\angle ACD > \angle A$. Let $M$ be the midpoint of $AC$, and let $E$ be the point on the ray $BM$ beyond $M$ with $ME = BM$. Both points exist by @def:prf-axiom-ruler.

| Statement | Reason |
| --- | --- |
| 1. $AM = CM$ | $M$ is the midpoint of $AC$ |
| 2. $BM = EM$ | the choice of $E$ |
| 3. $\angle AMB = \angle CME$ | vertically opposite angles, @thm:prf-vertical-angles |
| 4. $\triangle AMB \cong \triangle CME$ | 1, 3, 2 and SAS, @def:cgr-axiom-sas |
| 5. $\angle BAM = \angle ECM$ | matching parts of 4 |
| 6. $E$ is inside the angle $\angle ACD$ | see below |
| 7. $\angle ACD = \angle ACE + \angle ECD$ | 6 and angle addition, @def:prf-axiom-protractor |
| 8. $\angle ACD > \angle ACE = \angle A$ | 7, since $\angle ECD > 0$, and 5 |

Step 6 needs a reason, because a figure could mislead us. The segment $BE$ crosses the line $AC$ at $M$, so $B$ and $E$ are on opposite sides of the line $AC$. The segment $BD$ crosses the line $AC$ at $C$, so $B$ and $D$ are on opposite sides of it too. By @def:prf-axiom-plane, $E$ and $D$ are on the same side of the line $AC$. Next, the segment $AM$ does not meet the line $BC$, because the line $AC$ meets the line $BC$ only at $C$, and $C$ is not between $A$ and $M$. So $M$ is on the same side of the line $BC$ as $A$. The segment $ME$ does not meet the line $BC$ either, because the line $BM$ meets the line $BC$ only at $B$, and $B$ is not on the segment $ME$. So $E$ is on the same side as $M$, which is the side of $A$. A point on the side of $CA$ where $D$ is, and on the side of $CD$ where $A$ is, is inside the angle $\angle ACD$.

For the other remote angle, $\angle B$, use the exterior angle $\angle BCF$, where $F$ is on the ray opposite to $CA$. The same proof, with the midpoint of $BC$, gives $\angle BCF > \angle B$. The angles $\angle BCF$ and $\angle ACD$ are vertically opposite angles, so $\angle ACD > \angle B$ too.
:::

The inequality has two quick consequences.

::: corollary cor:pll-two-angles (Two angles of a triangle)
The sum of any two angles of a triangle is less than $180^\circ$.
:::

::: proof
Take the angles at $A$ and $C$ of a triangle $ABC$, and the exterior angle $\angle ACD$ at $C$. By @thm:pll-exterior-inequality, $\angle A < \angle ACD$. Add $\angle ACB$ to both sides and use @eq:pll-linear-pair: $\angle A + \angle ACB < \angle ACD + \angle ACB = 180^\circ$. Any two angles of the triangle are the angle at some vertex and a remote angle of the exterior angle there, so the same argument works for each pair.
:::

::: corollary cor:pll-one-obtuse (At most one angle that is not acute)
A triangle has at most one right angle or obtuse angle. In particular, the base angles of an isosceles triangle are acute.
:::

::: proof
If two angles were each $90^\circ$ or more, their sum would be at least $180^\circ$, against @cor:pll-two-angles. The base angles of an isosceles triangle are equal by @thm:cgr-base-angles. If they were not acute, the triangle would have two angles of $90^\circ$ or more.
:::

::: example ex:pll-point-on-side
Let $D$ be a point of the side $BC$ of a triangle $ABC$, between $B$ and $C$. We prove that $\angle ADC > \angle ABC$. In the triangle $ABD$, the point $C$ is on the ray $BD$ beyond $D$. So $\angle ADC$ is an exterior angle of the triangle $ABD$ at $D$, and $\angle ABD = \angle ABC$ is one of its remote interior angles. By @thm:pll-exterior-inequality, $\angle ADC > \angle ABC$.
:::

::: example ex:pll-no-two-perpendiculars
We show that from a point $P$ not on a line $\ell$ there are not two different lines perpendicular to $\ell$. Suppose that two such lines meet $\ell$ at two points $F$ and $G$. Then the triangle $PFG$ has two right angles, at $F$ and at $G$. This is impossible by @cor:pll-one-obtuse. We use this fact again in @sec:pll-alternate.
:::

::: pitfall pit:pll-inequality-not-sum (Larger is not equal to the sum)
The exterior angle inequality says that $\angle ACD$ is larger than $\angle A$ and larger than $\angle B$. It does not say that $\angle ACD = \angle A + \angle B$. That equality is true, but its proof needs Axiom 6. Before @sec:pll-angle-sum, a proof may use only the inequality.
:::

::: remark rem:pll-sphere (On a sphere the inequality fails)
On the surface of the Earth, let the "lines" be the great circles, such as the equator and the circles through the two poles. Take a triangle with one vertex at the North Pole and two vertices on the equator, a quarter of the way round from each other. Each of its three angles is $90^\circ$, so the exterior angle at a vertex on the equator is $90^\circ$, and it is not larger than the remote angle at the other vertex on the equator. The proof above breaks because two great circles meet twice, at opposite points of the sphere, and Axiom 1 is false there. The point $E$ of the proof can then land on the wrong side.
:::

::: check chk:pll-exterior
1. An exterior angle of a triangle is $70^\circ$. What can you say about the two remote interior angles? What is the interior angle at the same vertex?
2. Can a triangle have the angles $95^\circ$ and $90^\circ$? Give the theorem.
3. In @fig:pll-exterior-proof, which triangle is congruent to $\triangle ABM$? Give the matching of the vertices.
:::
