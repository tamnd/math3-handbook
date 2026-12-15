---
title: The Euler line
---

We now have four centres of a triangle: the circumcentre $O$, the incentre $I$, the centroid $G$ and the orthocentre $H$. Draw a triangle with care and mark $O$, $G$ and $H$. They seem to lie on one line, with $G$ between the other two (@fig:ctr-euler). Leonhard Euler found this in the 1760s with a long computation [@euler1767]. With similar triangles the proof is short.

::: theorem thm:ctr-euler-line (The Euler line)
Let $ABC$ be a triangle that is not equilateral. Then its circumcentre $O$, centroid $G$ and orthocentre $H$ are different points of one line, $G$ is between $O$ and $H$, and
$$ GH = 2\,OG . $$
For an equilateral triangle, $O = G = H$.
:::

::: figure fig:ctr-euler {fig=s16-ctr-euler width=0.64}
The median $AD$ goes through $G$ with $AG = 2\,GD$. The point $H$ on the line $OG$ with $GH = 2\,OG$ lies on the altitude from $A$, because the shaded triangles $GAH$ and $GDO$ are similar and $AH \parallel DO$.
:::

::: proof
The equilateral case is @ex:ctr-isosceles-centres. Now let $ABC$ be a triangle that is not equilateral, and let $D$, $E$, $F$ be the midpoints of $BC$, $CA$, $AB$.

First, $O \ne G$. Suppose that $O = G$. The point $G$ is between $A$ and $D$, so $G \ne D$, and the line $OD$ is the line $AD$. The line $OD$ is the perpendicular bisector of $BC$, so $AD \perp BC$. Then the triangles $ADB$ and $ADC$ are congruent by SAS, with $BD = DC$, the common side $AD$ and the right angles at $D$. So $AB = AC$. In the same way $BA = BC$, and the triangle is equilateral, which is false.

By the ruler axiom there is a point $H'$ on the ray opposite to the ray $GO$ with $GH' = 2\,OG$. So $G$ is between $O$ and $H'$. We show that $H'$ lies on the altitude from $A$.

Suppose first that $O$ is not on the line $AD$. Then $O \ne D$, and $H' \ne A$, because otherwise the line $OG$ would be the line $AD$. In the triangles $GAH'$ and $GDO$, the angles at $G$ are vertically opposite angles, so they are equal. By @thm:ctr-centroid, $GA = 2\,GD$, and $GH' = 2\,GO$ by the choice of $H'$. By the test SAS for similar triangles (@thm:smr-sas), $\triangle GDO \sim \triangle GAH'$ with the ratio 2. So $\angle GAH' = \angle GDO$. The points $H'$ and $O$ are on opposite sides of the line $AD$, because the segment $OH'$ meets it at $G$. So these are equal alternate angles at the lines $AH'$ and $DO$ cut by the line $AD$, and $AH' \parallel DO$ (@thm:pll-alternate-parallel). The line $DO$ is perpendicular to $BC$, so $AH'$ is perpendicular to $BC$ too (@cor:pll-perp-to-parallel). So $H'$ lies on the altitude from $A$.

Suppose next that $O$ is on the line $AD$. If $O \ne D$, then the line $AD$ is the line $OD$, which is perpendicular to $BC$, so the line $AD$ is the altitude from $A$. The point $H'$ lies on the line $OG$, which is the line $AD$. If $O = D$, then $G$ is between $D$ and $H'$ with $GH' = 2\,GD = GA$. The point $A$ is also on the ray from $G$ opposite to $GD$, at the distance $GA$, so $H' = A$. In both cases $H'$ lies on the altitude from $A$.

The same argument with the medians from $B$ and from $C$ shows that $H'$ lies on the altitudes from $B$ and from $C$. So $H'$ lies on all three altitudes, and $H' = H$ by @thm:ctr-orthocentre. Thus $O$, $G$, $H$ lie on one line, $G$ is between $O$ and $H$, and $GH = 2\,OG$.
:::

::: definition def:ctr-euler-line (Euler line)
The line through the circumcentre, the centroid and the orthocentre of a triangle that is not equilateral is the **Euler line** of the triangle.
:::

::: example ex:ctr-euler-right (The Euler line of a right triangle)
Let $ABC$ have a right angle at $C$. Then $H = C$ (@sec:ctr-orthocentre), and $O$ is the midpoint $M$ of $AB$ (@prop:ctr-right-triangle). The Euler line is the median $CM$, and $G$ is the point of $CM$ with $CG = 2\,GM$. For the triangle with the vertices $C = (0, 0)$, $B = (6, 0)$ and $A = (0, 9)$, we get $H = (0, 0)$, $O = (3, 4.5)$ and $G = (2, 3)$. From $H$ to $G$ the coordinates grow by 2 and 3, and from $G$ to $O$ by 1 and 1.5, half as much in the same direction. So $G$ is on the segment $HO$ and $GH = 2\,OG$.
:::

The incentre is usually not on the Euler line. If $AB = AC$, it lies on it (@exr:ctr-incentre-euler). If the three sides are different, it does not; we do not prove this.

## The nine-point circle

The Euler line carries one more centre. Mark the midpoints $D$, $E$, $F$ of the three sides, the feet of the three altitudes, and the midpoints of the segments $AH$, $BH$ and $CH$. These are nine points, and they lie on one circle (@fig:ctr-nine-point).

::: figure fig:ctr-nine-point {fig=s16-ctr-nine-point width=0.64}
The midpoints of the sides, the feet of the altitudes and the midpoints of $AH$, $BH$ and $CH$ lie on one circle. Its centre $N$ is the midpoint of $OH$.
:::

::: remark rem:ctr-nine-point (The nine-point circle)
For every triangle, the nine points above lie on one circle, the **nine-point circle**. Its centre $N$ is the midpoint of $OH$, on the Euler line, and its radius is $\tfrac{1}{2} R$, half the circumradius. @exr:ctr-nine-point leads you through a proof with the midpoint theorem. In 1822 Karl Feuerbach proved a further fact: the nine-point circle touches the incircle [@oconnor2010fe].
:::

::: check chk:ctr-euler-line
1. On the Euler line of a triangle, $OG = 3$ cm. Find $GH$ and $OH$.
2. In the proof of @thm:ctr-euler-line, which test for similar triangles do we use, and which pair of sides is in the ratio 2?
3. Why does the proof treat the case that $O$ lies on the line $AD$ apart?
4. Where are $O$, $G$ and $H$ for an equilateral triangle?
:::
