---
title: The larger side and the larger angle
---

Equal sides are opposite equal angles. What if two sides are not equal? Draw a long thin triangle, and the largest angle is opposite the longest side. This section proves it, and its converse. The proof is Euclid's (Book I, Propositions 18 and 19 [@heath1908]), and its main step is the exterior angle inequality of Chapter 3.

::: theorem thm:iso-larger-side (The larger side is opposite the larger angle)
Let $ABC$ be a triangle.

(a) If $AC > AB$, then $\angle B > \angle C$.

(b) If $\angle B > \angle C$, then $AC > AB$.
:::

In words: of two sides of a triangle, the longer one is opposite the larger angle, and of two angles, the larger one is opposite the longer side. @fig:iso-larger-side shows the idea of the proof of (a).

::: figure fig:iso-larger-side {fig=s16-iso-larger-side width=0.5}
$AC > AB$, so the point $D$ of $AC$ with $AD = AB$ is between $A$ and $C$. The triangle $ABD$ is isosceles, and $\angle ADB$ is an exterior angle of $\triangle BDC$.
:::

::: proof
(a) Given $AC > AB$. On the ray $AC$ there is a point $D$ with $AD = AB$ (Axiom 2). Since $AD = AB < AC$, the point $D$ is between $A$ and $C$, as in @fig:iso-larger-side. We compare three angles.

| Statement | Reason |
| --- | --- |
| 1. $\angle ABD = \angle ADB$ | $AB = AD$, and @thm:cgr-base-angles in $\triangle ABD$ |
| 2. $\angle ADB > \angle C$ | $\angle ADB$ is an exterior angle of $\triangle BDC$, and $C$ is a remote angle: @thm:pll-exterior-inequality |
| 3. $D$ is in the interior of $\angle ABC$ | $D$ is between $A$ and $C$ |
| 4. $\angle ABC = \angle ABD + \angle DBC > \angle ABD$ | 3, and Axiom 4 (c) |
| 5. $\angle ABC > \angle ADB > \angle C$ | 4, 1 and 2 |

So $\angle B > \angle C$.

(b) Given $\angle B > \angle C$. We prove $AC > AB$ by contradiction, so assume that $AC \le AB$. There are two cases. If $AC = AB$, then $\angle B = \angle C$ by @thm:cgr-base-angles. If $AC < AB$, then $\angle C > \angle B$ by part (a), with the roles of $B$ and $C$ exchanged. Both cases contradict $\angle B > \angle C$. So $AC > AB$.
:::

Row 3 needs a small argument. A point between $A$ and $C$ is on the same side of the line $BA$ as $C$ and on the same side of the line $BC$ as $A$, by @lem:prf-ray-one-side. We use such facts about the interior of a triangle from now on without a comment.

Part (b) shows a common way to prove a converse. There are three possibilities for two lengths: smaller, equal or larger. If two of them lead to a contradiction, the third holds. The same method proves converses in later chapters.

::: corollary cor:iso-longest-side (The longest side)
In a right triangle, the hypotenuse is longer than each leg. In a triangle with an obtuse angle, the side opposite the obtuse angle is the longest side.
:::

::: proof
By @thm:pll-angle-sum, the three angles add up to $180^\circ$. If one angle is $90^\circ$ or more, the other two add up to $90^\circ$ or less, so each of them is less than $90^\circ$ and less than the first. By @thm:iso-larger-side (b), the side opposite the first angle is longer than each of the other sides.
:::

::: example ex:iso-order (Ordering the sides and the angles)
(a) A triangle $PQR$ has $\angle P = 35^\circ$ and $\angle Q = 65^\circ$. Then $\angle R = 80^\circ$. The angles in increasing order are $P$, $Q$, $R$, so the sides in increasing order are the sides opposite them: $QR < PR < PQ$.

(b) A triangle has the sides $AB = 5$, $BC = 7$ and $CA = 9$. The longest side $CA$ is opposite $B$, and the shortest side $AB$ is opposite $C$. So $\angle C < \angle A < \angle B$.
:::

::: example ex:iso-inside-base (A segment from the apex to the base)
In $\triangle ABC$, $AB = AC$, and $D$ is a point between $B$ and $C$. We prove that $AD < AB$.

| Statement | Reason |
| --- | --- |
| 1. $\angle ADB > \angle C$ | $\angle ADB$ is an exterior angle of $\triangle ADC$: @thm:pll-exterior-inequality |
| 2. $\angle C = \angle B$ | $AB = AC$, and @thm:cgr-base-angles |
| 3. $\angle ADB > \angle B$ | 1 and 2 |
| 4. $AB > AD$ | 3, and @thm:iso-larger-side (b) in $\triangle ABD$ |

So each segment from the apex to a point inside the base is shorter than the equal sides. @exr:iso-cevian-shorter asks for the same fact in any triangle.
:::

::: pitfall pit:iso-proportional (Larger, but not in proportion)
@thm:iso-larger-side compares sizes. It does not say that the sides are in proportion to the angles. Cut an equilateral triangle in half along the line from a vertex to the midpoint of the opposite side. Each half has the angles $30^\circ$, $60^\circ$ and $90^\circ$ (@cor:iso-equilateral and @prop:iso-apex-line). Its longest side is a side of the equilateral triangle, and its shortest side is half of one, so the longest side is twice the shortest. But the largest angle is three times the smallest. The theorem gives the order, and nothing more.
:::

::: check chk:iso-larger-side
1. In $\triangle ABC$, $\angle A = 72^\circ$ and $\angle B = 54^\circ$. Which side is the longest? Which two sides are equal?
2. A triangle has the sides 4, 6 and 8. Name the largest angle by the side opposite it.
3. In $\triangle KLM$, $KL = 7$, $LM = 7$ and $KM = 9$. Which angles are equal? Which angle is the largest?
:::
