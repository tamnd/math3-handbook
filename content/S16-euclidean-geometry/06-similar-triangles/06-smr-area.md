---
title: Ratios of lengths and of areas
---

A photo enlarged to twice the width and twice the height needs four times as much paper. This section proves the same rule for similar triangles: lengths change by the ratio $k$, and areas by $k^2$.

## Heights and perimeters

The sides of similar triangles are in the ratio $k$. Other lengths that belong to the triangles follow the sides.

::: proposition prop:smr-lengths (Matching lengths)
If $\triangle ABC \sim \triangle DEF$ with the ratio $k$ of $DEF$ to $ABC$, then:

(a) the height of $DEF$ from $D$ is $k$ times the height of $ABC$ from $A$;

(b) the perimeter of $DEF$ is $k$ times the perimeter of $ABC$.
:::

::: proof
(a) Let $H$ be the foot of the height from $A$ on the line $BC$, and $H'$ the foot of the height from $D$ on the line $EF$. If $H = B$, the angle $B$ is a right angle, so is the angle $E$, and $H' = E$; then the heights are $AB$ and $DE$, and $DE = k \cdot AB$. Otherwise the triangles $ABH$ and $DEH'$ have right angles at $H$ and $H'$. Their angles at $B$ and $E$ are equal. They are the angles $B$ and $E$ of the triangles when $H$ and $H'$ lie on the rays $BC$ and $EF$. They are the supplements of these angles when the angles $B$ and $E$ are obtuse. By @thm:smr-aa, $\triangle ABH \sim \triangle DEH'$, so $DH' / AH = DE / AB = k$.

(b) The perimeter of $DEF$ is $DE + EF + FD = k \cdot AB + k \cdot BC + k \cdot CA = k (AB + BC + CA)$.
:::

The same holds for the medians and the angle bisectors of the triangles (@exr:smr-medians): each length that the triangle fixes changes by the factor $k$.

## Areas

::: theorem thm:smr-area-ratio (The areas of similar triangles)
If $\triangle ABC \sim \triangle DEF$ with the ratio $k$ of $DEF$ to $ABC$, then
$$ \frac{\operatorname{area}(DEF)}{\operatorname{area}(ABC)} = k^2 . $$
:::

::: proof
Let $h$ be the height of $ABC$ from $A$. By @prop:smr-lengths, the height of $DEF$ from $D$ is $kh$, and $EF = k \cdot BC$. With the area formula,
$$ \operatorname{area}(DEF) = \tfrac{1}{2} \cdot EF \cdot kh = \tfrac{1}{2} \cdot k \cdot BC \cdot kh = k^2 \cdot \tfrac{1}{2} \cdot BC \cdot h = k^2 \operatorname{area}(ABC) . $$
:::

@fig:smr-area (a) shows the case $k = 2$ without a formula. The three midsegments of a triangle are half as long as the parallel sides (the midpoint theorem, @thm:pgm-midpoint). So they cut the triangle into 4 triangles, each with the sides half as long as those of the whole. These 4 triangles are congruent by SSS, so the whole triangle has 4 times the area of each.

::: figure fig:smr-area {fig=s16-smr-area width=0.75}
(a) The midsegments cut a triangle into 4 triangles, each similar to the whole with the ratio $\tfrac{1}{2}$. (b) Two similar triangles: both the base and the height grow by the factor $k$.
:::

::: example ex:smr-map
On a map at the scale $1 : 50\,000$, a triangular field is drawn with an area of $2\ \text{cm}^2$. The ratio of the real field to the drawing is $k = 50\,000$, so the real area is $50\,000^2 \cdot 2\ \text{cm}^2 = 5 \cdot 10^9\ \text{cm}^2$. One square metre is $10^4\ \text{cm}^2$, so this is $500\,000\ \text{m}^2$, or 50 hectares. A quicker way: 1 cm on the map is 500 m, so $1\ \text{cm}^2$ on the map is $500 \cdot 500 = 250\,000\ \text{m}^2$, and $2\ \text{cm}^2$ is $500\,000\ \text{m}^2$.
:::

::: example ex:smr-half-area
A line parallel to $BC$ cuts the triangle $ABC$ into a triangle $ADE$ and a trapezoid of the same area. Where is $D$? The triangle $ADE$ is similar to $ABC$ (@lem:smr-parallel-similar) and has half its area, so $k^2 = \tfrac{1}{2}$ and $k = AD / AB = 1/\sqrt{2} \approx 0.707$. If $AB = 10$ cm, then $AD \approx 7.07$ cm. Here the ratio $AD : AB$ is not a fraction, the case of @rem:smr-not-fractions, and the intercept theorem still applies.
:::

::: pitfall pit:smr-area-not-k (Areas do not change by k)
A triangle with sides twice as long does not have twice the area. Both the base and the height double, so the area becomes $2 \cdot 2 = 4$ times as large. In the other direction, a triangle with twice the area has sides $\sqrt{2} \approx 1.41$ times as long, not twice as long.
:::

::: remark rem:smr-polygons-area (Other similar figures)
Every polygon can be cut into triangles by diagonals (@rem:ara-diagonal). If two polygons are similar with the ratio $k$, the matching triangles are similar with the ratio $k$ too, so each area changes by $k^2$, and so does the sum. For solids the same idea gives $k^3$: a cube with twice the edge is made of $2^3 = 8$ cubes of the original size.
:::

::: check chk:smr-area
1. Two similar triangles have the ratio 3. The smaller has a perimeter of 12 cm and an area of $6\ \text{cm}^2$. Find the perimeter and the area of the larger.
2. Two similar triangles have the areas $8\ \text{cm}^2$ and $50\ \text{cm}^2$. What is the ratio of their sides?
3. In @fig:smr-intercept (a), $AD : DB = 1 : 2$. What fraction of the area of $ABC$ is the triangle $ADE$? And the trapezoid $DBCE$?
4. Why does @fig:smr-area (a) prove the rule only for $k = 2$?
:::
