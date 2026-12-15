---
title: The angle sum of a triangle
---

Now we can prove the theorem of the opening. The proof is the one of S12, Chapter 2, but each step now has a reason from the axioms, and we can see where Axiom 6 enters.

::: theorem thm:pll-angle-sum (The angle sum of a triangle)
The three angles of a triangle add up to $180^\circ$.
:::

@fig:pll-angle-sum shows the idea: a parallel to one side through the opposite vertex.

::: figure fig:pll-angle-sum {fig=s16-pll-angle-sum width=0.57}
The line $DE$ through $C$ is parallel to $AB$. The alternate angles at $C$ repeat the angles $\alpha$ and $\beta$ of the triangle, and together with $\gamma$ they fill the straight angle at $C$.
:::

::: proof
Let $ABC$ be a triangle with the angles $\alpha$, $\beta$ and $\gamma$ at $A$, $B$ and $C$. Let $DE$ be the line through $C$ parallel to $AB$, with $D$ on the other side of the line $AC$ from $B$, and $E$ on the other side of the line $BC$ from $A$ (@fig:pll-angle-sum).

| Statement | Reason |
| --- | --- |
| 1. There is a line $DE$ through $C$ parallel to $AB$ | @cor:pll-parallel-exists |
| 2. $\angle DCA = \alpha$ | alternate angles of the transversal $AC$ of the parallels $DE$ and $AB$, @thm:pll-parallel-alternate |
| 3. $\angle ECB = \beta$ | alternate angles of the transversal $BC$, @thm:pll-parallel-alternate |
| 4. $\angle DCA + \angle ACB + \angle BCE = 180^\circ$ | $D$, $C$, $E$ are on one line; angle addition and the linear pair, @def:prf-axiom-protractor |
| 5. $\alpha + \gamma + \beta = 180^\circ$ | 2, 3 and 4 |

Step 4 uses that $A$ and $B$ are on the same side of the line $DE$, because the segment $AB$ does not meet the parallel line $DE$. So the rays $CA$ and $CB$ split the straight angle $DCE$ into three parts.
:::

Axiom 6 enters only in step 2 and step 3, through @thm:pll-parallel-alternate. Step 1 needs no new axiom: the parallel exists already by @cor:pll-parallel-exists.

The first consequence is the statement of S12 about exterior angles. Compare it with the inequality of @thm:pll-exterior-inequality: now we know the exact size.

::: corollary cor:pll-exterior-angle (The exterior angle theorem)
An exterior angle of a triangle is equal to the sum of its two remote interior angles.
:::

::: proof
Let $\angle ACD$ be the exterior angle at $C$ of the triangle $ABC$. By @eq:pll-linear-pair, $\angle ACD = 180^\circ - \angle ACB$. By @thm:pll-angle-sum, $180^\circ - \angle ACB = \angle A + \angle B$.
:::

@fig:pll-exterior-angle shows a second proof, which does not use the angle sum. The parallel $CE$ to $BA$ splits the exterior angle into a copy of $\alpha$ (alternate angles) and a copy of $\beta$ (corresponding angles).

::: figure fig:pll-exterior-angle {fig=s16-pll-exterior-angle width=0.57}
The line $CE$ is parallel to $BA$. It splits the exterior angle $\angle ACD$ into $\angle ACE = \alpha$, an alternate angle, and $\angle ECD = \beta$, a corresponding angle.
:::

The angle sum gives a list of facts that we use in every later chapter.

::: corollary cor:pll-angle-facts (Facts from the angle sum)
(a) The two acute angles of a right triangle add up to $90^\circ$.

(b) Each angle of an equilateral triangle is $60^\circ$.

(c) If two angles of one triangle are equal to two angles of another triangle, then the third angles are equal too.

(d) In an isosceles triangle with the angle $\theta$ between the equal sides, each base angle is $90^\circ - \frac{\theta}{2}$.
:::

::: proof
(a) If $\angle C = 90^\circ$, then $\angle A + \angle B = 180^\circ - 90^\circ = 90^\circ$. (b) An equilateral triangle is isosceles with each side as the base, so by @thm:cgr-base-angles all three angles are equal. Each is $180^\circ \div 3 = 60^\circ$. (c) Each third angle is $180^\circ$ minus the sum of the other two, and these sums are equal. (d) The base angles are equal by @thm:cgr-base-angles, so each is $\frac{1}{2}(180^\circ - \theta)$.
:::

::: example ex:pll-algebra-angles
In a triangle the angles are $x + 10^\circ$, $2x$ and $3x - 40^\circ$. By @thm:pll-angle-sum, $6x - 30^\circ = 180^\circ$, so $x = 35^\circ$, and the angles are $45^\circ$, $70^\circ$ and $65^\circ$. Check: $45 + 70 + 65 = 180$.
:::

::: example ex:pll-exterior-use
The exterior angle at $C$ of a triangle $ABC$ is $130^\circ$, and $\angle A = 2\angle B$. By @cor:pll-exterior-angle, $\angle A + \angle B = 130^\circ$, so $3\angle B = 130^\circ$. Then $\angle B = 43\tfrac{1}{3}^\circ$, $\angle A = 86\tfrac{2}{3}^\circ$, and $\angle ACB = 180^\circ - 130^\circ = 50^\circ$.
:::

::: example ex:pll-bisector-angle
In a triangle $ABC$, $\angle A = 70^\circ$ and $\angle B = 50^\circ$. The bisector of the angle $C$ meets $AB$ at $D$. We find $\angle ADC$. First $\angle C = 180^\circ - 70^\circ - 50^\circ = 60^\circ$, so $\angle ACD = 30^\circ$. In the triangle $ADC$, $\angle ADC = 180^\circ - 70^\circ - 30^\circ = 80^\circ$. As a check, $\angle BDC$ is an exterior angle of the triangle $ADC$, so it is $70^\circ + 30^\circ = 100^\circ$, and indeed $80^\circ + 100^\circ = 180^\circ$.
:::

::: pitfall pit:pll-circular (A circle of proofs)
Here is a "proof" of the angle sum. "By the exterior angle theorem, $\angle ACD = \angle A + \angle B$. Add $\angle ACB$ to both sides: $180^\circ = \angle A + \angle B + \angle ACB$." Each step is correct, but the exterior angle theorem was proved from the angle sum in @cor:pll-exterior-angle. So the proof uses what it must prove, the error of @pit:prf-circular. It is a proof only if the exterior angle theorem has a proof of its own, such as the one in @fig:pll-exterior-angle. When you cite a theorem, check that its proof did not use the statement that you are proving.
:::

::: remark rem:pll-sum-and-axiom (The angle sum and Axiom 6)
The angle sum needs Axiom 6, and in a sense it is Axiom 6. With only Axioms 1 to 5, one can prove that the angle sum of every triangle is at most $180^\circ$. One can also prove that if one triangle has the sum exactly $180^\circ$, then every triangle has, and Axiom 6 follows. So Gauss's mountain triangle of the opening was a fair test of the axiom. @exr:pll-saccheri and @exr:pll-legendre take the first steps of this theory.
:::

::: check chk:pll-angle-sum
1. Two angles of a triangle are $38^\circ$ and $57^\circ$. Find the third angle and the three exterior angles.
2. A right triangle has an angle of $24^\circ$. Find the other acute angle.
3. Which steps in the proof of @thm:pll-angle-sum use Axiom 6?
4. Can an isosceles triangle have a base angle of $90^\circ$? Give two different reasons.
:::
