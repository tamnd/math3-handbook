---
title: Proofs with areas
---

Area is a tool for proofs, also for theorems that do not mention area. The idea of @cor:ara-heights is typical: compute one area in two ways and compare. This section gives more examples.

## Medians and common heights

::: proposition prop:ara-median (A median halves the area)
Let $M$ be the midpoint of the side $BC$ of the triangle $ABC$. Then the median $AM$ cuts the triangle into two triangles with equal areas.
:::

::: proof
The triangles $ABM$ and $AMC$ have the bases $BM$ and $MC$ on the line $BC$, and the same top $A$. So they have the same height $h$, the distance from $A$ to the line $BC$. Since $BM = MC$, @thm:ara-triangle gives $\operatorname{area}(ABM) = \tfrac12 \cdot BM \cdot h = \tfrac12 \cdot MC \cdot h = \operatorname{area}(AMC)$.
:::

The two halves are not congruent in general, as @fig:ara-median (a) shows. Equal areas do not need congruence. In the same way the three medians cut a triangle into six triangles with equal areas (@exr:ctr-six-triangles).

::: figure fig:ara-median {fig=s16-ara-median width=0.95}
(a) The median $AM$ cuts the triangle into two halves with equal areas, which are not congruent. (b) The triangles $ADE$ and $ABC$ share the angle at $A$. (c) A point $P$ inside an equilateral triangle and its distances to the three sides.
:::

The proof of @prop:ara-median is a case of @lem:smr-same-height of Chapter 6: triangles with a common top and their bases on one line have areas in the ratio of their bases. That lemma used the triangle formula, which now rests on Axiom 7. Two steps with it give a rule for triangles with a common angle.

::: proposition prop:ara-common-angle (Triangles with a common angle)
Let $D$ be a point of the ray $AB$ and $E$ a point of the ray $AC$, other than $A$. Then
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ABC)} = \frac{AD \cdot AE}{AB \cdot AC} . $$
:::

::: proof
Look at @fig:ara-median (b). The triangles $ADE$ and $ABE$ have the common top $E$ and their bases $AD$ and $AB$ on the line $AB$. The triangles $ABE$ and $ABC$ have the common top $B$ and their bases $AE$ and $AC$ on the line $AC$. By @lem:smr-same-height,
$$ \frac{\operatorname{area}(ADE)}{\operatorname{area}(ABE)} = \frac{AD}{AB} , \qquad \frac{\operatorname{area}(ABE)}{\operatorname{area}(ABC)} = \frac{AE}{AC} . $$
Multiply the two equations. The area of $ABE$ cancels.
:::

::: example ex:ara-parallelogram-four (Four equal triangles)
The diagonals of a parallelogram $ABCD$ meet at $O$, the midpoint of each (@thm:pgm-properties). In the triangle $ABC$, the segment $BO$ is a median, so $\operatorname{area}(ABO) = \operatorname{area}(CBO)$. In the same way the medians $CO$ of the triangle $BCD$ and $DO$ of the triangle $CDA$ give $\operatorname{area}(BCO) = \operatorname{area}(DCO)$ and $\operatorname{area}(CDO) = \operatorname{area}(ADO)$. So the diagonals cut the parallelogram into four triangles with equal areas, each a quarter of the whole.
:::

## A sum of distances

::: proposition prop:ara-viviani (Viviani's theorem)
For every point $P$ inside an equilateral triangle, the sum of the distances from $P$ to the three sides equals the height of the triangle.
:::

::: proof
Let the triangle $ABC$ have the side $s$ and the height $h$, and let $x$, $y$ and $z$ be the distances from $P$ to the lines $BC$, $CA$ and $AB$ (@fig:ara-median (c)). The segments $PA$, $PB$ and $PC$ cut the triangle into the triangles $PBC$, $PCA$ and $PAB$, which do not overlap. Each has a side of $ABC$ as its base, with the length $s$. By Axiom 7 (c) and @thm:ara-triangle,
$$ \tfrac12 sh = \operatorname{area}(ABC) = \tfrac12 sx + \tfrac12 sy + \tfrac12 sz = \tfrac12 s (x + y + z) . $$
Divide by $\tfrac12 s$.
:::

Vincenzo Viviani was a student of Galileo. The proof shows more than the theorem says. If the triangle is not equilateral but the point is inside, the same computation gives $a x + b y + c z = 2 \operatorname{area}(ABC)$, with the sides $a$, $b$, $c$.

## Similar triangles again

After @sec:ara-formulas, the results of Chapters 6 and 7 are back in use. With them, areas give lengths.

::: example ex:ara-half-area (A cut that halves a triangle)
A line parallel to the side $BC$ of the triangle $ABC$ meets $AB$ at $D$ and $AC$ at $E$. Where must $D$ be for the triangle $ADE$ to have half the area of $ABC$? The triangles $ADE$ and $ABC$ are similar by @lem:smr-parallel-similar, with the ratio $k = AD / AB$. By @thm:smr-area-ratio, the area ratio is $k^2$. So $k^2 = \tfrac12$, and $AD = AB / \sqrt2 \approx 0.707 \cdot AB$. Not at the midpoint: the midsegment cuts off only a quarter of the area. @prop:ara-common-angle gives the same answer with $AE / AC = AD / AB = k$.
:::

::: remark rem:ara-pythagoras (Pythagoras by areas, once more)
Put four copies of a right triangle with the legs $a$ and $b$ and the hypotenuse $c$ in a square with the side $a + b$, as in @fig:pyt-garfield (b). The two acute angles of the triangle add up to $90^\circ$ (@thm:pll-angle-sum), so the four hypotenuses make a quadrilateral with four right angles and four sides $c$: a square. Axiom 7 (c) and (d) and @thm:ara-triangle give $(a + b)^2 = 4 \cdot \tfrac12 ab + c^2$, and so $a^2 + b^2 = c^2$. In S12 this proof rested on area facts taken from pictures. Now every step rests on the axioms, and Euclid's proof of @thm:pyt-euclid rests on them in the same way.
:::

::: check chk:ara-proofs
1. A triangle has the area 30 cm². What are the areas of the two triangles that a median cuts off?
2. In the triangle $ABC$, the point $D$ is on $AB$ with $AD = \tfrac13 AB$, and $E$ is the midpoint of $AC$. What fraction of $\operatorname{area}(ABC)$ is $\operatorname{area}(ADE)$?
3. An equilateral triangle has the height 9 cm. A point inside has the distances 2 cm and 3 cm to two sides. How far is it from the third side?
:::
